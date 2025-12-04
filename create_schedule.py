import requests
from datetime import datetime, timedelta

# Calculate time 5 minutes from now
future_time = (datetime.now() + timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%M:%S")

# Create schedule
schedule_data = {
    "recipient": "sthitapragnya@thoughtnudge.com",  # Change to a real email to test
    "subject": "Test Weather Report",
    "scheduled_time": future_time,
    "timezone": "Asia/Kolkata",
    "latitude": "12.9716",  # Bangalore coordinates
    "longitude": "77.5946"
}

response = requests.post('http://localhost:5000/api/schedules', json=schedule_data)
print("Response:", response.json())
print(f"\nScheduled for: {future_time}")
print("Wait 5 minutes and check your Flask app console for the email!")