import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, ".database", "gtg.db")


def GetDB():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db


def GetAllGuesses():
    db = GetDB()

    # New code: join Users + Guesses, newest first
    guesses = db.execute("""
        SELECT
            Guesses.date,
            Guesses.game,
            Guesses.score,
            Users.username
        FROM Guesses
        JOIN Users ON Guesses.user_id = Users.id
        ORDER BY Guesses.date DESC
    """).fetchall()

    db.close()
    return guesses


def CheckLogin(username, password):
    db = GetDB()

    user = db.execute(
        "SELECT * FROM Users WHERE username = ? COLLATE NOCASE",
        (username,)
    ).fetchone()

    db.close()

    if user is not None and check_password_hash(user[2], password):
        return user

    return None


# ==============================
# Register-related code
# ==============================

def RegisterUser(username, password):
    if username is None or password is None:
        return False

    db = GetDB()
    hashed_password = generate_password_hash(password)

    try:
        db.execute(
            "INSERT INTO Users (username, password) VALUES (?, ?)",
            (username, hashed_password)
        )
        db.commit()
    except sqlite3.IntegrityError:
        db.close()
        return False

    db.close()
    return True


# ==============================
# Add Guess
# ==============================

def AddGuess(user_id, date, game, score):
    if date is None or game is None:
        return False

    db = GetDB()
    db.execute(
        "INSERT INTO Guesses (user_id, date, game, score) VALUES (?, ?, ?, ?)",
        (user_id, date, game, score)
    )
    db.commit()
    db.close()

    return True