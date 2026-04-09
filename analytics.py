import sqlite3

conn = sqlite3.connect("visitors.db")
cursor = conn.cursor()

# Total visitors
cursor.execute("SELECT COUNT(*) FROM visits")
total_visits = cursor.fetchone()[0]

# Unique visitors
cursor.execute("SELECT COUNT(DISTINCT name) FROM visits")
unique_visitors = cursor.fetchone()[0]

# Repeat visitors
cursor.execute("SELECT COUNT(*) FROM visitors WHERE visit_count > 1")
repeat_visitors = cursor.fetchone()[0]

# New visitors
cursor.execute("SELECT COUNT(*) FROM visitors WHERE visit_count = 1")
new_visitors = cursor.fetchone()[0]

print("📊 Analytics Report")
print("Total Visits:", total_visits)
print("Unique Visitors:", unique_visitors)
print("Repeat Visitors:", repeat_visitors)
print("New Visitors:", new_visitors)

conn.close()