import sys
from datetime import datetime

import requests

if len(sys.argv) < 2:
    print(f"Usage: uv run {sys.argv[0]} <username>")
    sys.exit(1)

username = sys.argv[1]

url = f"https://api.github.com/users/{username}/events"

try:
    response = requests.get(url, timeout=10)
except  requests.exceptions.RequestException:
    print(f"Network error: could not reach GitHub. Check your connection and try again.")
    sys.exit(1) # Error sys.exit(1)

EVENT_DESCRIPTIONS = {
    "PushEvent": "Pushed commits to",
    "CreateEvent": "Created in",
    "DeleteEvent": "Deleted in",
    "ForkEvent": "Forked",
    "WatchEvent": "Starred",
    "IssueCommentEvent": "Commented on an issue in",
    "PullRequestEvent": "Pull request activity in",
}

def format_event(event):
    date = event["created_at"][:10]
    description = EVENT_DESCRIPTIONS.get(event["type"], "Other activity in")
    repo = event["repo"]["name"]

    return f"{date}  {description} {repo}"

if response.status_code == 200:
    events = response.json()
    if not events:
        print(f"No recent events for {username}")
        sys.exit(0)

    for event in events:
        print(format_event(event))

elif response.status_code == 404:
    print("User not found")
    sys.exit(1)
elif response.status_code == 403:
    remaining = response.headers.get("x-ratelimit-remaining")

    if remaining == "0":
        reset_timestamp = int(response.headers.get("x-ratelimit-reset"))
        reset_time = datetime.fromtimestamp(reset_timestamp).strftime("%H:%M")
        print(f"GitHub API rate limit reached. Try again after {reset_time}.")
        sys.exit(1)

    print("Access denied by GitHub API (403).")
    sys.exit(1)
else:
    print(f"Error: status {response.status_code}")
    sys.exit(1)
