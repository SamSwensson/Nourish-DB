
from flask import Flask, render_template, request, session, flash, g, redirect, url_for
from werkzeug.security import check_password_hash, generate_password_hash 
from db.table_insert_functions import connectToDB
from datetime import datetime, date
from db.table_select_functions import * 
from db.table_insert_functions import *
import os

app = Flask(__name__)

# Set a unique, secret key
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "dev-secret-key-change-this"
)

@app.route("/")
@app.route("/home")
def index():
    return render_template("index.html")


@app.before_request
def load_logged_in_volunteer():
    volunteer_id = session.get("volunteer_id")

    if volunteer_id is None:
        g.volunteer = None
        return

    conn = connectToDB()

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                '''
                SELECT "volunteer_id"
                FROM "volunteer"
                WHERE "volunteer_id" = %s
                ''',
                (volunteer_id,)
            )

            volunteer = cursor.fetchone()

            if volunteer is None:
                g.volunteer = None
                session.clear()
            else:
                g.volunteer = volunteer[0]

    finally:
        conn.close()


@app.route("/volunteerLogin", methods=["GET", "POST"])
def volunteerLogin():

    if request.method == "POST":

        volunteer_id = request.form.get("volunteer_id")

        if not volunteer_id:
            flash("Please enter your volunteer ID.")
            return render_template("volunteerLogin.html")

        try:
            volunteer_id = int(volunteer_id)
        except ValueError:
            flash("Volunteer ID must be a number.")
            return render_template("volunteerLogin.html")

        conn = connectToDB()

        try:
            with conn.cursor() as cursor:

                cursor.execute(
                    '''
                    SELECT "volunteer_id"
                    FROM "volunteer"
                    WHERE "volunteer_id" = %s
                    ''',
                    (volunteer_id,)
                )

                volunteer = cursor.fetchone()

        finally:
            conn.close()

        if volunteer is None:
            flash("Incorrect volunteer ID.")
            return render_template("volunteerLogin.html")

        # Login successful.
        session.clear()
        session["volunteer_id"] = volunteer[0]

        return redirect(url_for("shift"))

    return render_template("volunteerLogin.html")

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/registerAdmin', methods=('GET', 'POST'))
def registerAdmin():

    if request.method == 'POST':

        position = request.form["position"]
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        password = request.form["password"]

        insert_permanent_staff(position, first_name, last_name, email)
        staff_id = getStaffId(email)

        if staff_id is None:
            flash("Could not retrieve staff ID.")
            return render_template('adminRegister.html')

        password_hash = generate_password_hash(str(staff_id) + password)
        insert_system_login(staff_id, password_hash)

        return redirect(url_for("index"))

    return render_template('adminRegister.html')

@app.route("/adminLogin", methods=["GET", "POST"])
def adminLogin():

    if request.method == "POST":
        
        print("LOGIN FORM SUBMITTED")

        staff_id = request.form.get("staff_id")
        entered_password = request.form.get("entered_password")

        if not staff_id or not entered_password:
            flash("Please enter your staff ID and password.")
            return render_template("adminLogin.html")

        try:
            staff_id = int(staff_id)
        except ValueError:
            flash("Staff ID must be a number.")
            return render_template("adminLogin.html")

        system_hash = getStaffPasswordHash(staff_id)

        print("Staff ID:", staff_id)
        print("Retrieved hash:", system_hash)
        print("Password entered:", bool(entered_password))

        
        if system_hash is None:
            flash("Incorrect staff ID.")
            return render_template("adminLogin.html")

        if not check_password_hash(system_hash, str(staff_id) + entered_password):
            flash("Wrong password.")
            return render_template("adminLogin.html")


        # Login successful.
        session.clear()
        session["staff_id"] = staff_id

        return redirect(url_for("adminDashboard"))

    return render_template("adminLogin.html")

@app.route("/adminDashboard")
def adminDashboard():

    if "staff_id" not in session:
        return redirect(url_for("adminLogin"))
    conn = connectToDB()
    try:

        visit_columns, visit_rows = getVisitRecords()
        volunteer_shift_columns, volunteer_shift_rows = getVolunteerShiftRecords()
        volunteer_columns, volunteer_rows = getVolunteerRecords()
        enrollment_columns, enrollment_rows = getEnrollmentRecords()

        print(" columns:", enrollment_columns)
        print("records:", enrollment_rows)

    finally:
        conn.close()

    return render_template(
        "adminDashboard.html",
        visit_rows = visit_rows,
        visit_columns = visit_columns, 
        volunteer_shift_rows = volunteer_shift_rows, 
        volunteer_shift_columns = volunteer_shift_columns,
        volunteer_rows = volunteer_rows, 
        volunteer_columns = volunteer_columns,
        enrollment_columns = enrollment_columns, 
        enrollment_rows = enrollment_rows
    )

@app.route("/shift", methods=["GET", "POST"])
def shift():

    today = date.today().isoformat()

    if request.method == "POST":

        volunteer_id = g.volunteer
        hours_worked = request.form["hours_worked"]
        entry_date = request.form["date"]
        shift_date = date.fromisoformat(entry_date)

        try:
            if shift_date > date.today():
                return render_template(
                    "shift.html",
                    today=today,
                    message="Shift date can't be in the future."
                )

        except ValueError:
            return render_template(
                "shift.html",
                today=today,
                message="Please enter a valid date."
            )

        insert_volunteer_shift(volunteer_id, hours_worked, shift_date)

        return render_template(
            "index.html",
            message="Shift record successful!"
        )

    return render_template("shift.html")


@app.route("/visit", methods=["GET", "POST"])
def visit():

    if request.method == "POST":

        family_id = request.form["family_id"]
        visit_date = request.form["visit_date"]
        name = request.form["name"]
        number_of_children = int(request.form["number_of_children"])
        number_of_adults = int(request.form["number_of_adults"])
        number_of_seniors = int(request.form["number_of_seniors"])

        # Calculate household size 
        household_size = (number_of_children + number_of_adults + number_of_seniors)

        #if pounds_per_household:
        #    pounds_per_household = int(
        #        pounds_per_household
        #    )
        #else:
        pounds_per_household = None

        insert_visit(family_id, visit_date, name, number_of_children, number_of_adults, number_of_seniors, household_size, pounds_per_household)
    
        return render_template(
            "index.html",
            message="Visit record successful!"
        )

    return render_template("visit.html")

@app.route("/annualEnrollment", methods=["GET", "POST"])
def annualEnrollment():

    if request.method == "POST":

        family_id = request.form["family_id"]
        enrollment_year = datetime.now().year
        name = request.form["name"]
        proxy_list = request.form.get("proxy_list", "").strip()
        if not proxy_list:
            proxy_list = None

        number_of_children = int( request.form["number_of_children"])
        number_of_adults = int(request.form["number_of_adults"])
        number_of_seniors = int(request.form["number_of_seniors"])
        total_household_size = (number_of_children + number_of_adults + number_of_seniors)

        insert_annual_enrollment(family_id, enrollment_year, name, proxy_list, number_of_children, number_of_adults, number_of_seniors, total_household_size)
        return render_template(
            "index.html",
            message="Annual enrollment record successful!"
        )

    return render_template("annualEnrollment.html")


if __name__ == "__main__":
    app.run(debug=False)
