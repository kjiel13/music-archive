import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from database import connessione

def registra_utente(username, password):
    """ Registra un nuovo utente con password cifrata """

    conn = connessione()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM utenti WHERE username = ?", (username,))
    esiste = cursor.fetchone()

    if esiste:
        conn.close()
        return False # username già in uso
    
    hash_password = generate_password_hash(password)

    cursor.execute("""
        INSERT INTO utenti (username, password_hash)
        VALUES (?, ?)
    """, (username, hash_password))

    conn.commit()
    conn.close()
    return True  # utente registrato

def verifica_login(username, password):
    """ Controlla se username e password sono corretti """

    conn = connessione()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM utenti WHERE username = ?", (username,))
    utente = cursor.fetchone()

    conn.close()

    if utente is None:
        return False
    
    return check_password_hash(utente["password_hash"], password)