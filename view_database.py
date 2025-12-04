from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['email_scheduler_db']

print("\n" + "=" * 80)
print("DATABASE: email_scheduler_db")
print("=" * 80)

print("\n📋 SCHEDULES COLLECTION")
print("-" * 80)
schedules = list(db.schedules.find())
print(f"Total schedules: {len(schedules)}\n")

status_counts = {}
for schedule in schedules:
    status = schedule['status']
    status_counts[status] = status_counts.get(status, 0) + 1
    
    print(f"• {schedule['recipient']}")
    print(f"  Subject: {schedule['subject']}")
    print(f"  Status: {schedule['status']}")
    print(f"  Scheduled: {schedule['scheduled_time']}")
    print()

print(f"Status Summary: {status_counts}")

print("\n" + "=" * 80)
print("📧 SENT LOGS COLLECTION")
print("-" * 80)
logs = list(db.sent_logs.find())
print(f"Total emails sent: {len(logs)}\n")

for log in logs:
    print(f"• To: {log['recipient']}")
    print(f"  Subject: {log['subject']}")
    print(f"  Sent: {log['sent_at']}")
    print(f"  Temp: {log['weather_data']['current_weather']['temperature']}°C")
    print()

print("=" * 80)