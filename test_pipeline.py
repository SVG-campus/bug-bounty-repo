import os
import sys
import json
import subprocess
from Pipeline.get_targets import main as fetch_targets
from Pipeline.orchestrator import process_batch

def test_full_pipeline():
    print("Starting Full Pipeline Dry-Run Test...")
    
    # 1. Fetch and Rank Targets
    print("\n--- Phase 1: Fetching and Ranking Targets ---")
    try:
        fetch_targets()
    except Exception as e:
        print(f"Error during target fetching: {e}")
        return

    # 2. Check if Queue was created
    queue_path = "Bounties/Queue/ranked_targets.json"
    if not os.path.exists(queue_path):
        print("Error: Target queue was not created.")
        return
    
    with open(queue_path, "r") as f:
        queue = json.load(f)
    
    if not queue:
        print("Error: Target queue is empty.")
        return
    
    print(f"Successfully ranked {len(queue)} targets.")

    # 3. Run Orchestrator in Dry-Run Mode
    print("\n--- Phase 2: Running Orchestrator (Dry-Run) ---")
    # We'll process 1 target for the test
    try:
        process_batch(batch_size=1, dry_run=True)
    except Exception as e:
        print(f"Error during orchestrator execution: {e}")
        return

    print("\n--- Test Complete ---")
    print("Review 'Bounties/Completed' or 'Bounties/False_Positives' for results.")
    print("Check 'pipeline.log' for execution details.")

if __name__ == "__main__":
    test_full_pipeline()
