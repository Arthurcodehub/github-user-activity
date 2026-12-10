import sys

import requests

if len(sys.argv) < 2:
    print(f"Usage: uv run {sys.argv[0]} <username>")
    sys.exit(1)

username = sys.argv[1]

url = f"https://api.github.com/users/{username}/events"

response = requests.get(url)

if response.status_code == 200:
    events = response.json()
    if not events:
        print(f"No recent events for {username}")
        sys.exit(0)

    print(f"{len(events)} events found for {username}")

elif response.status_code == 404:
    print("User not found")
    sys.exit(1)
else:
    print(f"Error: status {response.status_code}")
    sys.exit(1)
