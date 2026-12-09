# note: none of this is fact checked. im literally writing this in a notepad++ file.

import psycopg
from pathlib import Path 

# connect to db, this should be called at start of each function, and closed once queries n shit are committed.
# or not. we can figure out if this a good way to do this later.
def connectToDB():
     # password SHOULD be in git ignore bc neon was yelling at me fixxxeddd
     password_path = Path(__file__).parent / "password.txt"

     with open(password_path, "r") as f:
          password = f.read().strip()
    
     conn = psycopg.connect(f"postgresql://neondb_owner:{password}@ep-flat-brook-begscsmu-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require")
     return conn

def executeQuery(query, values):
    conn = connectToDB()
    with conn.cursor() as cur:
          cur.execute(query, values)
    commitAndCloseConnection(conn)

# commit changes and close connection
def commitAndCloseConnection(conn):
    conn.commit()
    conn.close()

#
# Scripts for inserting into specific tables
#

#
# client/family
#

# annual_enrollment
# input: encrollment_id, family_id, enrollment_year, name, proxy_list, number_of_children, number_of_adults, number_of_seniors, total_household_size
def insert_annual_enrollment(encrollment_id, family_id, enrollment_year, name, proxy_list, number_of_children, number_of_adults, number_of_seniors, total_household_size):
     executeQuery("INSERT INTO annual_enrollment VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)", (encrollment_id, family_id, enrollment_year, name, proxy_list, number_of_children, number_of_children, number_of_adults, number_of_seniors, total_household_size))
    
# family
# input: family_id, stored_sign_in
def insert_family(family_id, stored_sign_in):
     executeQuery("INSERT INTO family VALUES (%s, %s)", (family_id, stored_sign_in))
    

# visit
# input: family_id, visit_date, name, number_of_children, number_of_children, number_of_adults, number_of_seniors, household_size, pounds_per_household
def insert_visit(family_id, visit_date, name, number_of_children, number_of_adults, number_of_seniors,household_size, pounds_per_household):
    executeQuery("""INSERT INTO visit (family_id, visit_date, name, number_of_children, number_of_adults, number_of_seniors, household_size, pounds_per_household)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
        (family_id, visit_date, name, number_of_children, number_of_adults, number_of_seniors,household_size, pounds_per_household)
    )
    
#
# donators/distributors
#

# distributor
# input: distributor_id, distributor_name
def insert_distributor(distributor_id, distributor_name):
     executeQuery("INSERT INTO distributor VALUES (%s, %s)", (distributor_id, distributor_name))

# distributor_donation
# input: distributor_id, donation_id, date_received, pounds_recieved
def insert_distributor_donation(distributor_id, donation_id, date_received, pounds_recieved):
     executeQuery("INSERT INTO distributor_donation VALUES (%s, %s, %s, %s)", (distributor_id, donation_id, date_received, pounds_recieved))

# inventory_item
# input: item_id, distributor_id, item_name, pounds
def insert_inventory_item(item_id, distributor_id, item_name, pounds):
     executeQuery("INSERT INTO inventory_item VALUES (%s, %s, %s, %s)", (item_id, distributor_id, item_name, pounds))
     

#
# staff/volunteers
#

# permanent_staff
# input: staff_id, position, first_name, last_name, email
def insert_permanent_staff(position, first_name, last_name, email):
     executeQuery("INSERT INTO permanent_staff (position, first_name, last_name, email) VALUES (%s, %s, %s, %s)", (position, first_name, last_name, email))
     

# system_login
# input: staff_id, username, password_hash, hash_method
def insert_system_login(staff_id, password_hash):
     executeQuery("""INSERT INTO system_login(staff_id, password_hash) VALUES (%s, %s)""", (staff_id, password_hash))

# volunteer
# input: volunteer_id, first_name, last_name
def insert_volunteer(volunteer_id, first_name, last_name):
     executeQuery("INSERT INTO volunteer VALUES (%s, %s, %s)", (volunteer_id, first_name, last_name))

# volunteer_shift
# input: shift_id, volunteer_id, hours_worked
def insert_volunteer_shift(volunteer_id, hours_worked, date):
     executeQuery(
     """INSERT INTO volunteer_shift(volunteer_id, hours_worked, date) VALUES (%s, %s, %s)""", (volunteer_id, hours_worked, date))
