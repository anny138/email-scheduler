import requests

response = requests.get('http://localhost:5000/api/logs')

if response.status_code == 200:
    logs = response.json()
    print(f"✅ Total Emails Sent: {len(logs)}\n")
    
    if len(logs) == 0:
        print("No emails sent yet. Wait for your scheduled time!")
    else:
        for i, log in enumerate(logs, 1):
            print(f"Email #{i}")
            print(f"  To: {log['recipient']}")
            print(f"  Subject: {log['subject']}")
            print(f"  Sent At: {log['sent_at']}")
            print(f"  Temperature: {log['weather_data']['current_weather']['temperature']}°C")
            print("-" * 60)
else:
    print("❌ Error:", response.json())