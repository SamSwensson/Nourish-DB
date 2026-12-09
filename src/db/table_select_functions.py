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


def getVisitRecords():
    conn = connectToDB()
    cursor = conn.cursor()

    # system_login
    cursor.execute('SELECT * FROM "visit"')

    columns = [column[0] for column in cursor.description]
    visits = cursor.fetchall()

    cursor.close()
    conn.close()

    return columns, visits

def getVolunteerShiftRecords():

    conn = connectToDB()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM "volunteer_shift"')

    volunteer_shift_columns = [column[0] for column in cursor.description]
    volunteer_shifts = cursor.fetchall()

    cursor.close()
    conn.close()

    return volunteer_shift_columns, volunteer_shifts

def getVolunteerRecords():

    conn = connectToDB()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM "volunteer"')

    volunteer_columns = [column[0] for column in cursor.description]
    volunteers = cursor.fetchall()

    cursor.close()
    conn.close()

    return volunteer_columns, volunteers


def getEnrollmentRecords():

    conn = connectToDB()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM "annual_enrollment"')

    enrollment_columns = [column[0] for column in cursor.description]
    enrollments = cursor.fetchall()

    cursor.close()
    conn.close()

    return enrollment_columns, enrollments

def getStaffId(email):
    conn = connectToDB()

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                '''SELECT staff_id
                   FROM permanent_staff
                   WHERE email = %s''',
                (email,)
            )

            result = cursor.fetchone()

            if result:
                return result[0]

            return None

    finally:
        conn.close()
    
def getStaffPasswordHash(staff_id):
    conn = connectToDB()

    try:
        with conn.cursor() as cursor:
            cursor.execute('''SELECT password_hash FROM system_login WHERE staff_id = %s''',(staff_id,))

            result = cursor.fetchone()

            if result:
                return result[0]

            return None

    finally:
        conn.close()