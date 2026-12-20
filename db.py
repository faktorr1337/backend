import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="learn_db",
        user="Faktor",
        password="zxcv1212"
    )