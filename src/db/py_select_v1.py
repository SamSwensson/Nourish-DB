import sqlite3

# connect to the database
con = sqlite3.connect("nourish.db")
cur = con.cursor()

# query all visits from the Visit table
cur.execute("SELECT * FROM Visit")
visit = cur.fetchall()  # fetch all rows as a list of tuples
print("Visit:", visit)

# query a specific flight by flight_no and create a dictionary from it
visit_id = '601'
cur.execute("SELECT * FROM Visit WHERE visit_id = ?", [visit_id])
specific_visit = cur.fetchone()  # fetch one row
if specific_visit:
    visit_dict = {
        "visit_id": specific_visit[0],
        "family_id": specific_visit[1],
        "visit_date": specific_visit[2],
        "name": specific_visit[3],
        "number_of_children": specific_visit[4],
        "number_of_adults": specific_visit[5],
        "number_of_seniors": specific_visit[6],
        "household_size": specific_visit[7],
        "pounds_per_household": specific_visit[8]

    }
    print("Specific Visit:", visit_dict)

# also look into row_factory to automatically convert rows to dictionaries
# https://docs.python.org/3/library/sqlite3.html#sqlite3-howto-row-factory

# close the connection
con.close()
