import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

# 📊 এবার একটা নতুন কলাম: email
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


# 📶 ORDER BY: সাজানো
run("1. বয়স অনুযায়ী (ছোট থেকে বড়)", "SELECT name, age FROM users ORDER BY age")
run("2. বয়স অনুযায়ী (বড় থেকে ছোট)", "SELECT name, age FROM users ORDER BY age DESC")
run("3. নামের অক্ষর অনুযায়ী (A-Z)", "SELECT name FROM users ORDER BY name")

# 🔍 LIKE: আংশিক মিল
run("4. নাম A দিয়ে শুরু", "SELECT name FROM users WHERE name LIKE 'A%'")
run("5. নাম a দিয়ে শেষ", "SELECT name FROM users WHERE name LIKE '%a'")
run("6. Gmail ব্যবহারকারী", "SELECT name, email FROM users WHERE email LIKE '%@gmail.com'")
# 🔢 COUNT: গোনা
run("7. মোট কতজন ইউজার", "SELECT COUNT(*) FROM users")
run("8. কতজন locked", "SELECT COUNT(*) FROM users WHERE status = 'locked'")

# 🎁 বোনাস: LIMIT
run("9. সবচেয়ে বয়স্ক ১ জন", "SELECT name, age FROM users ORDER BY age DESC LIMIT 1")