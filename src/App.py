from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route('/')
@app.route('/home')
def index():
    return render_template('index.html')

connect = sqlite3.connect('nourish.db')
connect.execute('''
    CREATE TABLE IF NOT EXISTS VISIT (
    visit_ID INT NOT NULL,
    family_id INT NOT NULL,
    visit_date DATE NOT NULL,
    name TEXT NOT NULL,
    number_of_children INT NOT NULL,
    number_of_adults INT NOT NULL,
    number_of_seniors INT NOT NULL,
    household_size INT NOT NULL, 
    pounds_per_household INT NOT NULL
    )
    ''')

@app.route('/join', methods=['GET', 'POST'])
def join():
    if request.method == 'POST':
        visit_id = request.form['visit_id']
        family_id = request.form['family_id']
        visit_date = request.form['visit_date']
        name = request.form['name']
        number_of_children = request.form['number_of_children']
        number_of_adults = request.form['number_of_adults']
        number_of_seniors = request.form['number_of_seniors']
        household_size = request.form['household_size']
        pounds_per_household = request.form['pounds_per_household']
        with sqlite3.connect("nourish.db") as visitors:
            cursor = visitors.cursor()
            cursor.execute("INSERT INTO VISITS \
            () VALUES (?,?,?,?,?,?,?,?,?)",
                           (visit_id, family_id, visit_date, name, number_of_children, number_of_adults, number_of_seniors, household_size, pounds_per_household))
            visitors.commit()
        return render_template(
             "index.html",
             message="Visit record successful!"
        )
    else:
        return render_template('join.html')

if __name__ == '__main__':
    app.run(debug=False)