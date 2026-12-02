## This file shows the "executemany" function
## and takes data from an array 

import sqlite3
import os
import psycopg

password = "npg_bS3wQPZCE7Km"
# do git ignore pw file later :3

con = psycopg.connect(f"postgresql://neondb_owner:{password}@ep-flat-brook-begscsmu-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

#con = sqlite3.connect("nourish.db")
cur = con.cursor()

# read the nourishERD.sql DDL file 
#with open("nourishERD.sql", "r") as f:
#    ddl = f.read()

# execute the DDL 
#cur.execute(ddl)

# Distributor
distributor_data = [
    (101, 'Trader Joes'),
    (102, 'Cub'),
    (103, 'Walmart')
]
cur.executemany("INSERT INTO Distributor VALUES (%s, %s)", distributor_data)

# Dist. Dontation 
distributor_donation_data = [
    (101, 101, '2026-11-30', 70),
    (101, 102, '2026-11-29', 80),
    (102, 102, '2026-03-24', 40)
]
cur.executemany("INSERT INTO DistributorDonation VALUES (%s, %s, %s, %s)", distributor_donation_data)

# Family
family_data = [
    (1001, 'Yes'),
    (1002, 'No'),
    (1003, 'Yes'),
    (1004, 'Yes'),
    (1005, 'No')
]
cur.executemany("INSERT INTO Family VALUES (%s, %s)", family_data)

# Annual Enrollment
annual_enrollment_data = [
    (1, 1001, 2026, 'John Smith', 'Jane Smith', 2, 2, 0, 4),
    (2, 1002, 2026, 'Mary Johnson', 'None', 1, 1, 1, 3),
    (3, 1003, 2026, 'Robert Williams', 'None', 3, 2, 0, 5),
    (4, 1004, 2026, 'Sarah Brown', 'Michael Brown', 0, 2, 2, 4),
    (5, 1005, 2026, 'David Jones', 'None', 2, 1, 0, 3)
]
cur.executemany(
    "INSERT INTO AnnualEnrollment VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
    annual_enrollment_data
)

# Permanent Staff
permanent_staff_data = [
    (201, 'Director', 'Emily', 'Davis', 'emily.davis@example.com'),
    (202, 'Coordinator', 'James', 'Wilson', 'james.wilson@example.com'),
    (203, 'Food Manager', 'Olivia', 'Martinez', 'olivia.martinez@example.com'),
    (204, 'Assistant', 'Daniel', 'Anderson', 'daniel.anderson@example.com')
]
cur.executemany(
    "INSERT INTO PermanentStaff VALUES (%s, %s, %s, %s, %s)",
    permanent_staff_data
)

# System Login
system_login_data = [
    (201, 'edavis', 'hash001', 'B'),
    (202, 'jwilson', 'hash002', 'B'),
    (203, 'omartinez', 'hash003', 'B'),
    (204, 'danderson', 'hash004', 'B')
]
cur.executemany(
    "INSERT INTO SystemLogin VALUES (%s, %s, %s, %s)",
    system_login_data
)

# Inventory Item
inventory_item_data = [
    (301, 101, 'Canned Vegetables', 150.5),
    (302, 102, 'Rice', 200.0),
    (303, 103, 'Pasta', 125.0),
    (304, 101, 'Canned Beans', 175.5),
    (305, 102, 'Cereal', 90.0),
    (306, 103, 'Peanut Butter', 80.0)
]
cur.executemany(
    "INSERT INTO InventoryItem VALUES (%s, %s, %s, %s)",
    inventory_item_data
)

# Volunteer
volunteer_data = [
    (401, 'Alex', 'Taylor', 45.5),
    (402, 'Morgan', 'Lee', 32.0),
    (403, 'Jordan', 'Clark', 60.5),
    (404, 'Casey', 'Lewis', 25.0),
    (405, 'Riley', 'Walker', 18.5)
]
cur.executemany(
    "INSERT INTO Volunteer VALUES (%s, %s, %s, %s)",
    volunteer_data
)

# Volunteer Shift
volunteer_shift_data = [
    (501, 401, 4.0),
    (502, 402, 3.5),
    (503, 403, 5.0),
    (504, 404, 2.5),
    (505, 405, 4.0)
]
cur.executemany(
    "INSERT INTO VolunteerShift VALUES (%s, %s, %s)",
    volunteer_shift_data
)

# Visit
visit_data = [
    (601, 1001, '2026-11-01', 'John Smith', 2, 2, 0, 4, 40),
    (602, 1002, '2026-11-05', 'Mary Johnson', 1, 1, 1, 3, 30),
    (603, 1003, '2026-11-10', 'Robert Williams', 3, 2, 0, 5, 50),
    (604, 1004, '2026-11-15', 'Sarah Brown', 0, 2, 2, 4, 40),
    (605, 1005, '2026-11-20', 'David Jones', 2, 1, 0, 3, 30)
]
cur.executemany(
    "INSERT INTO Visit VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
    visit_data
)

# commit the changes
con.commit()


# query all distributors from the distributor table
cur.execute("SELECT * FROM Distributor")
distributor = cur.fetchall()  # fetch all rows as a list of tuples
print("Distributor:", distributor)

con.close()
