import requests

# 1. Your API Identifier is just your HackerOne username/handle
USERNAME = "prefrontalcorporate" 

# 2. The token you copied from your Personal API Settings
API_TOKEN = "V3ekBbLZ6FvbIVxawAIkAW9ACEAk9HGHp/TuxfEAc1s="

# 3. The Hacker API endpoint for fetching programs
url = "https://api.hackerone.com/v1/hackers/programs"

print(f"Testing HackerOne API Authentication for user: {USERNAME}...")

# Use your username and the API token for Basic Auth
response = requests.get(url, auth=(USERNAME, API_TOKEN))

print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    print("✅ Success! Your API credentials are valid.")
    data = response.json()
    if 'data' in data and len(data['data']) > 0:
        first_program = data['data'][0]['attributes']['handle']
        print(f"Successfully retrieved program data. First program: {first_program}")
        
elif response.status_code == 401:
    print("❌ Error 401: Unauthorized.")
    print("Make sure you are using your EXACT HackerOne handle (no spaces, no '@' symbol).")
    print("Also ensure the token wasn't revoked and has no extra spaces copied.")
    
elif response.status_code == 403:
    print("❌ Error 403: Forbidden. Check your IP allowlist settings in HackerOne.")
else:
    print(f"Unexpected Error: {response.text}")
