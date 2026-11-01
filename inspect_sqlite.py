import sqlite3

DB_PATH = "DATABASE_MESSENGER/messenger.db"

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

tables = cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
""").fetchall()

for (table,) in tables:
    print(f"\n{'=' * 50}")
    print(f"TABLE: {table}")
    print("=" * 50)

    print("\nCOLUMNS:")
    for column in cursor.execute(
        f'PRAGMA table_info("{table}")'
    ).fetchall():
        print(column)

    print("\nFOREIGN KEYS:")
    for fk in cursor.execute(
        f'PRAGMA foreign_key_list("{table}")'
    ).fetchall():
        print(fk)

    print("\nINDEXES:")
    for index in cursor.execute(
        f'PRAGMA index_list("{table}")'
    ).fetchall():
        print(index)

    count = cursor.execute(
        f'SELECT COUNT(*) FROM "{table}"'
    ).fetchone()[0]

    print(f"\nROWS: {count}")

connection.close()