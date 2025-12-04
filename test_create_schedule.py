import requests
from datetime import datetime, timedelta

# Schedule email for 2 minutes from now
future_time = (datetime.now() + timedelta(minutes=2)).strftime("%Y-%m-%dT%H:%M:%S")

schedule_data = {
    "recipient": "geethveer27@gmail.com",  # Change to your email for testing
    "subject": "Weather Update - Test Email",
    "scheduled_time": future_time,
    "timezone": "Asia/Kolkata",
    "latitude": "12.9716",   # Bangalore
    "longitude": "77.5946"
}

print(f"Creating schedule for: {future_time}")
print(f"Current time: {datetime.now().strftime('%Y-%m-%dT%H:%M:%S')}\n")

response = requests.post('http://localhost:5000/api/schedules', json=schedule_data)

if response.status_code == 201:
    result = response.json()
    print("✅ Schedule created successfully!")
    print(f"Schedule ID: {result['schedule_id']}")
    print(f"\nThis email will be sent in 2 minutes.")
    print("Watch your Flask app console for the email output!")
else:
    print("❌ Error:", response.json())