# Let's look at some code to access a database.

# first, import the sqlite3 module which gives us functions to use SQL
# sqlite3 should be built-in - should not need to pip install it
import sqlite3
import os
import psycopg

password = "npg_bS3wQPZCE7Km"
# do git ignore pw file later :3

conn = psycopg.connect(f"postgresql://neondb_owner:{password}@ep-flat-brook-begscsmu-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

# create a connection to the database (again, a SQLite DB is just a file)
# you can also do this connection in a "with" statement to auto-close when done
#conn = sqlite3.connect("nourish.db")

# if the database doesn't exist, a new db will be created

# now let's read in the DDL file
with open("nourishERD.sql", "r") as f:
    ddl = f.read()

# execute the DDL on the db
# executescript can run multiple SQL statements at once
with conn.cursor() as cur:
    cur.execute(ddl)

# let's look at the database in sqlitestudio right now
# PAUSE
########

# The tables are there, great!
conn.commit()

# close the connection
conn.close()

# In other files we will insert data

