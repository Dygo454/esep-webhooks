import json
import urllib.request
import os

def lambda_handler(event, context):
    headers = {'Content-Type': 'application/json'}
    payload = {"text": f"Issue Created: {event['issue']['html_url']}"}
    req = urllib.request.Request(os.environ["SLACK_URL"], data=json.dumps(payload).encode('utf-8'), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req) as response:
            response = response.read().decode('utf-8')
    except urllib.error.URLError as e:
        response = e.reason
    return response
