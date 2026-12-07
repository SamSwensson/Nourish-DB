
from flask import Flask, render_template, request, session, flash, g, redirect, url_for
from db.table_insert_functions import connectToDB
from datetime import datetime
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

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


@app.route("/visit", methods=["GET", "POST"])
def visit():

    if request.method == "POST":

        family_id = request.form["family_id"]

        visit_date = request.form["visit_date"]
        name = request.form["name"]

        number_of_children = int(
            request.form["number_of_children"]
        )

        number_of_adults = int(
            request.form["number_of_adults"]
        )

        number_of_seniors = int(
            request.form["number_of_seniors"]
        )

        # Calculate household size instead of trusting
        # the value submitted by the browser.
        household_size = (
            number_of_children
            + number_of_adults
            + number_of_seniors
        )

        if pounds_per_household:
            pounds_per_household = int(
                pounds_per_household
            )
        else:
            pounds_per_household = None

        conn = connectToDB()

        try:
            with conn.cursor() as cursor:

               cursor.execute(
                '''
                INSERT INTO "visit" (
                    "family_id",
                    "visit_date",
                    "name",
                    "number_of_children",
                    "number_of_adults",
                    "number_of_seniors",
                    "household_size",
                    "pounds_per_household"
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ''',
                (
                    family_id,
                    visit_date,
                    name,
                    number_of_children,
                    number_of_adults,
                    number_of_seniors,
                    household_size,
                    pounds_per_household
                )
            )
            conn.commit()

        except Exception:
            conn.rollback()
            raise

        finally:
            conn.close()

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
        # Calculate household size instead of trusting
        # the value submitted by the browser.
        household_size = (number_of_children + number_of_adults + number_of_seniors)

       
        conn = connectToDB()

        try:
            with conn.cursor() as cursor:

               cursor.execute(
                '''
                INSERT INTO "annual_enrollment" (
                    "family_id",
                    "enrollment_year",
                    "name",
                    "proxy_list",
                    "number_of_children",
                    "number_of_adults",
                    "number_of_seniors",
                    "household_size"
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ''',
                (
                    family_id,
                    enrollment_year,
                    name,
                    proxy_list,
                    number_of_children,
                    number_of_adults,
                    number_of_seniors,
                    household_size,
                )
            )
            conn.commit()

        except Exception:
            conn.rollback()
            raise

        finally:
            conn.close()

        return render_template(
            "index.html",
            message="Annual enrollment record successful!"
        )

    return render_template("annualEnrollment.html")


if __name__ == "__main__":
    app.run(debug=False)
