import sqlite3

# 🗄️ ডেটাবেস বানানো (memory-তে, প্রোগ্রাম শেষে মুছে যায়)
conn = sqlite3.connect(":memory:")
cur = conn.cursor()

# 📊 টেবিল বানানো: users
cur.execute("""
CREATE TABLE users (
    id INTEGER,
    name TEXT,
    city TEXT,
    age INTEGER,
    status TEXT
)
""")

# ✍️ ৬ জন ইউজার যোগ করা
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


run("1. সব কিছু দেখাও", "SELECT * FROM users")
run("2. শুধু নাম আর শহর", "SELECT name, city FROM users")
run("3. ঢাকার ইউজার", "SELECT * FROM users WHERE city = 'Dhaka'")
run("4. বয়স ৩০-এর বেশি", "SELECT name, age FROM users WHERE age > 30")
run("5. locked ইউজার", "SELECT name FROM users WHERE status = 'locked'")
run("6. ঢাকার AND active", "SELECT name FROM users WHERE city = 'Dhaka' AND status = 'active'")
run("7. Sylhet OR Khulna", "SELECT name, city FROM users WHERE city = 'Sylhet' OR city = 'Khulna'")