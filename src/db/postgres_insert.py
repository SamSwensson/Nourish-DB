import sqlite3
import os
import psycopg

password = "npg_bS3wQPZCE7Km"
# do git ignore pw file later :3

conn = psycopg.connect(f"postgresql://neondb_owner:{password}@ep-flat-brook-begscsmu-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

#con = sqlite3.connect("nourish.db")
cur = conn.cursor()

# make a "cursor" which is an object to 
# help us run SQL and fetch data


# add another user
#distId = int(input("famId:"))
#distName = input("storedSignIn:")


# this time we'll use parameter binding
cur.execute("INSERT INTO volunteer_shift VALUES (%s, %s, %s)", (1,1,12 ))

# commit the changes
conn.commit()

# close the connection
conn.close()
