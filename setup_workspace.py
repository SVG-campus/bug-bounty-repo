import os
import json

base_dirs = [
    "Bounties/Active_Targets",
    "Bounties/Completed",
    "Bounties/False_Positives",
    "Bounties/Queue",
    "Pipeline",
    "Core/ai_models",
    "Core/utils"
]

def create_structure():
    print("Initializing Bug Bounty Workspace Architecture...")
    for d in base_dirs:
        os.makedirs(d, exist_ok=True)
        print(f"Created directory: {d}")

    # Create a template for what a target directory will look like
    template_dirs = [
        "Scans",
        "Proofs",
        "Reports",
        "Metadata"
    ]
    
    template_path = "Bounties/_Template"
    os.makedirs(template_path, exist_ok=True)
    for td in template_dirs:
        os.makedirs(os.path.join(template_path, td), exist_ok=True)

    with open(os.path.join(template_path, "Metadata", "ai_scoring.json"), "w") as f:
        json.dump({"score": 0.0, "payout_prob": 0.0, "time_to_bounty": 0.0, "vuln_density": 0.0}, f, indent=4)
        
    print("Workspace initialized successfully.")

if __name__ == "__main__":
    create_structure()