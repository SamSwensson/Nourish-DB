import psycopg

password = "npg_bS3wQPZCE7Km"
# do git ignore pw file later :3

conn = psycopg.connect(f"postgresql://neondb_owner:{password}@ep-flat-brook-begscsmu-pooler.c-9.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

cur = conn.cursor()

# query all volunteers from the volunteer table
cur.execute("SELECT * FROM volunteer")
volunteer = cur.fetchall()  # fetch all rows as a list of tuples
print("Volunteer:", volunteer)

# query a specific Volunteer by volunteer_id and create a dictionary from it
volunteer_id = '1'
cur.execute('SELECT * FROM volunteer WHERE "volunteer_ID" = %s', (volunteer_id,))
specific_vol = cur.fetchone()  # fetch one row
if specific_vol:
    vol_dict = {
        "volunteer_ID": specific_vol[0],
        "first name": specific_vol[1],
        "last name": specific_vol[2],
    }
    print("Specific Volunteer:", vol_dict)

# also look into row_factory to automatically convert rows to dictionaries
# https://docs.python.org/3/library/sqlite3.html#sqlite3-howto-row-factory

# close the connection
conn.close()
