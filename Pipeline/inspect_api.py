import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

H1_USERNAME = os.getenv("HACKERONE_USERNAME")
H1_TOKEN = os.getenv("HACKERONE_API_KEY")

headers = {'Accept': 'application/json'}
url = 'https://api.hackerone.com/v1/hackers/programs'

r = requests.get(url, auth=(H1_USERNAME, H1_TOKEN), headers=headers)
if r.status_code == 200:
    data = r.json().get('data', [])
    url = f'https://api.hackerone.com/v1/hackers/programs/{data[0]["attributes"]["handle"]}'
    # Try different includes
    params = {'include': 'bounty_ranges,structured_scopes'}
    r = requests.get(url, auth=(H1_USERNAME, H1_TOKEN), headers=headers, params=params)
    if r.status_code == 200:
        print("\nSingle Program details with includes:")
        res = r.json()
        print(f"Top level keys: {res.get('data', {}).get('relationships', {}).keys()}")
        if 'bounty_ranges' in res.get('data', {}).get('relationships', {}):
             print("Bounty ranges found!")
             print(json.dumps(res['data']['relationships']['bounty_ranges'], indent=4))
        else:
             print("Bounty ranges NOT found in relationships.")
    else:
        print(f"Error: {r.status_code}")


else:
    print(f"Error: {r.status_code}")
    print(r.text)
