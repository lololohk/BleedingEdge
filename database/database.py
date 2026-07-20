import sqlite3

db = sqlite3.connect("database/database.db")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS marriages (
    guild_id INTEGER,
    user_id INTEGER PRIMARY KEY,
    partner_id INTEGER,
    married_at TEXT,
    love INTEGER DEFAULT 0
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS children (
    child_id INTEGER PRIMARY KEY,
    parent1_id INTEGER NOT NULL,
    parent2_id INTEGER NOT NULL,
    adopted_at TEXT NOT NULL
)
""")

db.commit()