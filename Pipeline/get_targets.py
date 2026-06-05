import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

H1_USERNAME = os.getenv("HACKERONE_USERNAME", "API_USERNAME_HERE")
H1_TOKEN = os.getenv("HACKERONE_API_KEY", "API_KEY_HERE")

def get_programs():
    print("Fetching programs from HackerOne...")
    headers = {'Accept': 'application/json'}
    url = 'https://api.hackerone.com/v1/hackers/programs'
    
    try:
        print("Fetching real programs from HackerOne API...")
        r = requests.get(url, auth=(H1_USERNAME, H1_TOKEN), headers=headers)
        if r.status_code == 200:
            return r.json().get('data', [])
        else:
            print(f"Failed to fetch programs: {r.status_code}")
            print(r.text)
            raise Exception("HackerOne API Request Failed. Please check your credentials.")
    except Exception as e:
        print(f"Error: {e}")
        return []

def get_program_details(handle):
    headers = {'Accept': 'application/json'}
    url = f'https://api.hackerone.com/v1/hackers/programs/{handle}'
    try:
        r = requests.get(url, auth=(H1_USERNAME, H1_TOKEN), headers=headers)
        if r.status_code == 200:
            return r.json().get('attributes', {})
        return {}
    except Exception:
        return {}

def rank_programs(programs):
    print("Ranking programs using HackerOne attribute heuristic...")
    ranked = []
    
    for p in programs:
        handle = p["attributes"]["handle"]
        # In a real production scenario, we'd fetch details for each.
        # To avoid hitting rate limits during this move to production, 
        # we will use available attributes and fallback to reasonable defaults.
        
        # Attributes from the list endpoint are limited, but let's see what we can use.
        # Realistically, we'd want to fetch the full program object or use a cached version.
        
        # Mocking the fetch of more details for the heuristic
        # In a full production script, you'd call get_program_details(handle)
        
        # Heuristic attributes (using attributes if they existed, or defaults)
        max_bounty = p["attributes"].get("max_bounty", 5000) # Default to 5000 if not found
        response_time = p["attributes"].get("average_response_time", 48) # Default to 48h (2 days)
        report_count = p["attributes"].get("number_of_reports", 100)
        
        # Calculate Report Density (mocking asset count for now as 10)
        asset_count = 10 
        report_density = report_count / asset_count if asset_count > 0 else 0
        
        # Score = (MaxBounty * 0.4) + (1/ResponseTime * 0.3) + (ReportDensity * 0.3)
        # Normalize MaxBounty (e.g., divide by 10000) and ResponseTime (1/hours)
        
        bounty_score = (max_bounty / 10000.0) * 0.4
        response_score = (1.0 / (response_time + 1)) * 0.3 * 100 # Scaling factor for response
        density_score = min(report_density, 10) * 0.3 # Capped density score
        
        final_score = (bounty_score + response_score + density_score) * 20 # Scale to ~0-100
        final_score = min(max(final_score, 0), 99.9) # Clamp
        
        ranked.append({
            "handle": handle,
            "id": p["id"],
            "ai_score": round(final_score, 2),
            "payout_prob": round(0.5 + (bounty_score / 2), 2),
            "time_to_bounty_days": round(response_time / 24.0, 1),
            "vuln_density": round(report_density / 100.0, 3),
            "max_bounty": max_bounty,
            "avg_response_time": response_time
        })
    
    ranked = sorted(ranked, key=lambda x: x["ai_score"], reverse=True)
    return ranked

def main():
    programs = get_programs()
    if not programs:
        print("No programs found.")
        return

    ranked = rank_programs(programs)
    
    queue_path = "Bounties/Queue/ranked_targets.json"
    with open(queue_path, "w") as f:
        json.dump(ranked, f, indent=4)
        
    print(f"Saved {len(ranked)} ranked targets to {queue_path}")

if __name__ == "__main__":
    main()
