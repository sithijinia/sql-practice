import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

cur.execute("""
CREATE TABLE users (
    id INTEGER,
    name TEXT,
    city TEXT,
    age INTEGER,
    status TEXT,
    email TEXT
)
""")

cur.executemany("INSERT INTO users VALUES (?, ?, ?, ?, ?, ?)", [
    (1, "Rina", "Dhaka", 28, "active", "rina@gmail.com"),
    (2, "Karim", "Chattogram", 35, "locked", "karim@yahoo.com"),
    (3, "Nadia", "Dhaka", 22, "locked", "nadia@gmail.com"),
    (4, "Tanvir", "Sylhet", 41, "active", "tanvir@outlook.com"),
    (5, "Mitu", "Khulna", 19, "locked", "mitu@gmail.com"),
    (6, "Arif", "Dhaka", 33, "active", "arif@yahoo.com"),
])


def run(title, sql):
    print("\n" + "=" * 50)
    print("📌", title)
    print("SQL:", sql)
    print("-" * 50)
    for row in cur.execute(sql):
        print(row)


# ✍️ নিচের প্রতিটা "" -এর ভেতরে নিজের SQL লিখুন

run("1. সবার নাম আর শহর, শহরের অক্ষর অনুযায়ী (A-Z)", "SELECT name, city FROM users ORDER BY city, name")

run("2. যাদের নাম T দিয়ে শুরু, তাদের নাম", "SELECT name FROM users WHERE name LIKE 'T%'")

run("3. Yahoo ব্যবহারকারীদের নাম", "SELECT name FROM users WHERE email LIKE '%@yahoo.com'")

run("4. ঢাকায় কতজন থাকে", "SELECT COUNT(*) FROM users WHERE city = 'Dhaka'")
run("5. সবচেয়ে কম বয়সী ১ জনের নাম আর বয়স", "SELECT name, age FROM users ORDER BY age LIMIT 1")

run("6. 🌟 বোনাস: active ইউজারদের নাম আর বয়স, বড় থেকে ছোট", "SELECT name, age FROM users WHERE status = 'active' ORDER BY age DESC")