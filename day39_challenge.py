import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
CREATE TABLE users (
    id INTEGER,
    name TEXT,
    city TEXT,
    age INTEGER,
    status TEXT
)
""")

cur.executemany("INSERT INTO users VALUES (?, ?, ?, ?, ?)", [
    (1, "Rina", "Dhaka", 28, "active"),
    (2, "Karim", "Chattogram", 35, "locked"),
    (3, "Nadia", "Dhaka", 22, "locked"),
    (4, "Tanvir", "Sylhet", 41, "active"),
    (5, "Mitu", "Khulna", 19, "locked"),
    (6, "Arif", "Dhaka", 33, "active"),
])


def run(title, sql):
    print("\n" + "=" * 45)
    print("📌", title)
    print("SQL:", sql)
    print("-" * 45)
    for row in cur.execute(sql):
        print(row)


# ✍️ নিচের প্রতিটা "" -এর ভেতরে নিজের SQL লিখুন

run("1. Chattogram-এর সব ইউজার (সব কলাম)", "SELECT * FROM users WHERE city = 'Chattogram'")

run("2. যাদের বয়স ২৫-এর কম, তাদের শুধু নাম", "SELECT name FROM users WHERE age < 25")

run("3. active ইউজারদের নাম আর বয়স", "SELECT name, age FROM users WHERE status = 'active'")

run("4. ঢাকার locked ইউজারের নাম", "SELECT name FROM users WHERE city = 'Dhaka' AND status = 'locked'")

run("5. ঢাকার বাইরের সবার নাম আর শহর", "SELECT name , city FROM users WHERE city != 'Dhaka'")