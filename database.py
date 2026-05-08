import sqlite3

conn = sqlite3.connect("content.db")
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS scripts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    niche TEXT,
    topic TEXT,
    hook TEXT,
    script TEXT,
    caption TEXT
)
''')

conn.commit()


def save_script(niche, topic, hook, script, caption):
    cursor.execute(
        """
        INSERT INTO scripts (niche, topic, hook, script, caption)
        VALUES (?, ?, ?, ?, ?)
        """,
        (niche, topic, hook, script, caption)
    )

    conn.commit()