import psycopg2

def get_connection():

    return psycopg2.connect(
        host="localhost",
        port="5433",
        database="traffic",
        user="postgres",
        password="Aman.das2020"
    )