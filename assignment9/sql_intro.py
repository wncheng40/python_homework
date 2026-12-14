import sqlite3
#------ Task1------
conn = None
try:
    conn = sqlite3.connect("../db/magazines.db")
    print("Connected to ../db/magazines.db successfully.")
except sqlite3.Error as e:
    print(f"Database error: {e}")
finally:
    if conn is not None:
        conn.close()
        print("Database connection closed.")


#------ Task2------
conn = None
try:
    conn = sqlite3.connect("../db/magazines.db")
    cursor = conn.cursor()

    #This line tells SQLite to make sure the foreign keys are valid.
    cursor.execute("PRAGMA foreign_keys = 1;")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS publishers (
        publisher_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscribers (
        subscriber_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT NOT NULL
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS magazines (
        magazine_id INTEGER PRIMARY KEY,
        title TEXT NOT NULL UNIQUE,
        publisher_id INTEGER NOT NULL,
        FOREIGN KEY (publisher_id) REFERENCES publishers (publisher_id)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subscriptions (
        subscription_id INTEGER PRIMARY KEY,
        subscriber_id INTEGER NOT NULL,
        magazine_id INTEGER NOT NULL,
        expiration_date TEXT NOT NULL,
        FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
        FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id)
    );
    """)

    conn.commit()
    print("Tables created successfully.")
except sqlite3.Error as e:
    print(f"Database error: {e}")
finally:
    if conn is not None:
        conn.close()
        print("Database connection closed.")





# ------ Task 3 ------

'''
Create functions, one for each of the tables, to add entries. 
Include code to handle exceptions as needed, and to ensure that there is no duplication
 of information. The subscribers name and address columns don't have unique values -- 
 you might have several subscribers with the same name. But when creating a subscriber, 
check that you don't already have an entry where both the name and the address are the same 
as for the one you are trying to create.'''

def add_publisher(cursor, name):
    cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?;", (name,))
    if cursor.fetchone() is not None:
        print(f"Publisher '{name}' already exists. Skipping.")
        return
    cursor.execute("INSERT INTO publishers (name) VALUES (?);", (name,))
    print(f"Inserted publisher: {name}")


def add_magazine(cursor, title, publisher_id):
    cursor.execute("SELECT magazine_id FROM magazines WHERE title = ?;", (title,))
    if cursor.fetchone() is not None:
        print(f"Magazine '{title}' already exists. Skipping.")
        return
    cursor.execute(
        "INSERT INTO magazines (title, publisher_id) VALUES (?, ?);",
        (title, publisher_id),
    )
    print(f"Inserted magazine: {title}")


def add_subscriber(cursor, name, address):
    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?;",
        (name, address),
    )
    if cursor.fetchone() is not None:
        print(f"Subscriber '{name}' at '{address}' already exists. Skipping.")
        return
    cursor.execute(
        "INSERT INTO subscribers (name, address) VALUES (?, ?);",
        (name, address),
    )
    print(f"Inserted subscriber: {name}")


def add_subscription(cursor, subscriber_id, magazine_id, expiration_date):
    cursor.execute(
        """
        SELECT subscription_id
        FROM subscriptions
        WHERE subscriber_id = ? AND magazine_id = ?;
        """,
        (subscriber_id, magazine_id),
    )
    if cursor.fetchone() is not None:
        print(
            f"Subscription for subscriber_id={subscriber_id}, magazine_id={magazine_id} already exists. Skipping."
        )
        return
    cursor.execute(
        """
        INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date)
        VALUES (?, ?, ?);
        """,
        (subscriber_id, magazine_id, expiration_date),
    )
    print(
        f"Inserted subscription: subscriber_id={subscriber_id}, magazine_id={magazine_id}"
    )



conn = None
try:
    conn = sqlite3.connect("../db/magazines.db")
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    # 1. add 3 publishers
    add_publisher(cursor, "TechPress")
    add_publisher(cursor, "WorldScience")
    add_publisher(cursor, "DesignDaily")
    add_publisher(cursor, "TechPress")  # test duplicate

    # 2. add 3 magazines (first find the corresponding publisher_id)
    cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?;", ("TechPress",))
    tech_id = cursor.fetchone()[0]

    cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?;", ("WorldScience",))
    sci_id = cursor.fetchone()[0]

    cursor.execute("SELECT publisher_id FROM publishers WHERE name = ?;", ("DesignDaily",))
    design_id = cursor.fetchone()[0]

    add_magazine(cursor, "Python Weekly", tech_id)
    add_magazine(cursor, "Cosmos Today", sci_id)
    add_magazine(cursor, "Minimal Living", design_id)

    # 3. add 3 subscribers
    add_subscriber(cursor, "Alice Chen", "100 Main St, Oklahoma City, OK")
    add_subscriber(cursor, "Bob Lin", "200 Oak Ave, Edmond, OK")
    add_subscriber(cursor, "Carol Wu", "300 Pine Rd, Norman, OK")

    # 4. add 3 subscriptions
    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?;",
        ("Alice Chen", "100 Main St, Oklahoma City, OK"),
    )
    alice_id = cursor.fetchone()[0]

    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?;",
        ("Bob Lin", "200 Oak Ave, Edmond, OK"),
    )
    bob_id = cursor.fetchone()[0]

    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?;",
        ("Carol Wu", "300 Pine Rd, Norman, OK"),
    )
    carol_id = cursor.fetchone()[0]

    cursor.execute("SELECT magazine_id FROM magazines WHERE title = ?;", ("Python Weekly",))
    py_mag_id = cursor.fetchone()[0]

    cursor.execute("SELECT magazine_id FROM magazines WHERE title = ?;", ("Cosmos Today",))
    cos_mag_id = cursor.fetchone()[0]

    cursor.execute("SELECT magazine_id FROM magazines WHERE title = ?;", ("Minimal Living",))
    min_mag_id = cursor.fetchone()[0]

    add_subscription(cursor, alice_id, py_mag_id, "2027-06-30")
    add_subscription(cursor, bob_id, cos_mag_id, "2027-09-15")
    add_subscription(cursor, carol_id, min_mag_id, "2027-12-31")

    conn.commit()
    print("Task 3 data populated successfully.")
except sqlite3.Error as e:
    print(f"Database error: {e}")
finally:
    if conn is not None:
        conn.close()
        print("Database connection closed.")


# ------ Task 4 ------
conn = None
try:
    conn = sqlite3.connect("../db/magazines.db")
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()

    # 1. get all subscribers' information
    print("\n--- All Subscribers ---")
    cursor.execute("SELECT * FROM subscribers;")
    for row in cursor.fetchall():
        print(row)

    # 2. get all magazines ordered by title
    print("\n--- All Magazines (Ordered by Title) ---")
    cursor.execute("SELECT * FROM magazines ORDER BY title;")
    for row in cursor.fetchall():
        print(row)

    # 3. use JOIN to query magazines from a specific publisher (example: 'TechPress')
    target_publisher = "TechPress"
    print(f"\n--- Magazines by Publisher: {target_publisher} ---")
    cursor.execute(
        """
        SELECT m.magazine_id, m.title, p.name AS publisher_name
        FROM magazines AS m
        JOIN publishers AS p
          ON m.publisher_id = p.publisher_id
        WHERE p.name = ?;
        """,
        (target_publisher,),
    )
    for row in cursor.fetchall():
        print(row)

except sqlite3.Error as e:
    print(f"Database error: {e}")
finally:
    if conn is not None:
        conn.close()
        print("Database connection closed.")