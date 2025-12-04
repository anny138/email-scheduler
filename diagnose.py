import sys

print("Checking requirements...\n")

# Check MongoDB connection
print("1. Testing MongoDB connection...")
try:
    from pymongo import MongoClient
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
    client.admin.command('ping')
    print("   ✅ MongoDB is accessible")
except Exception as e:
    print(f"   ❌ MongoDB connection failed: {e}")
    print("   → Run: Start-Service -Name MongoDB (as Administrator)")
    sys.exit(1)

# Check if port 5000 is available
print("\n2. Checking if port 5000 is available...")
import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
result = sock.connect_ex(('localhost', 5000))
if result == 0:
    print("   ⚠️  Port 5000 is already in use!")
    print("   → Check if app.py is already running")
    print("   → Or change port in app.py to 5001")
else:
    print("   ✅ Port 5000 is available")
sock.close()

# Check all required packages
print("\n3. Checking required packages...")
required = ['flask', 'flask_cors', 'pymongo', 'apscheduler', 'requests', 'pandas', 'pytz']
missing = []
for package in required:
    try:
        __import__(package)
        print(f"   ✅ {package}")
    except ImportError:
        print(f"   ❌ {package} - MISSING")
        missing.append(package)

if missing:
    print(f"\n❌ Missing packages: {', '.join(missing)}")
    print(f"   → Run: pip install {' '.join(missing)}")
    sys.exit(1)

print("\n✅ All checks passed! You can run: python app.py")