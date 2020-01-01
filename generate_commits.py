import os
import random
import subprocess
from datetime import datetime, timedelta

REPO_DIR = "/home/nikki/contribution-2020-23"
os.makedirs(REPO_DIR, exist_ok=True)
os.chdir(REPO_DIR)

# Initialize git repository
subprocess.run(["git", "init", "-b", "main"], check=True)

# Define date range: 1st Jan 2020 to 1st Jan 2023
start_date = datetime(2020, 1, 1)
end_date = datetime(2023, 1, 1)

# Text categories & messages for random text generation
categories = ["notes", "logs", "docs", "updates", "data"]
for cat in categories:
    os.makedirs(os.path.join(REPO_DIR, cat), exist_ok=True)

sample_messages = [
    "Update log records",
    "Add daily notes",
    "Refactor text data",
    "Documentation update",
    "Add check-in log",
    "Update project status",
    "Append analytical notes",
    "Sync entries",
    "Minor cosmetic fix in text",
    "Routine automated commit"
]

words = ["alpha", "beta", "gamma", "delta", "epsilon", "omega", "matrix", "vector", "signal", "node", "nexus", "stream", "flow", "core"]

current_date = start_date
total_commits = 0

print("Generating commits from 2020-01-01 to 2023-01-01...")

while current_date <= end_date:
    # 75% chance to commit on any given day
    if random.random() < 0.75:
        # 1 to 4 commits per active day
        num_commits = random.randint(1, 4)
        for _ in range(num_commits):
            # Pick a random folder and file name
            cat = random.choice(categories)
            file_num = random.randint(1, 5)
            filename = os.path.join(cat, f"entry_{file_num}.txt")
            
            # Generate random text content
            timestamp_str = current_date.strftime("%Y-%m-%d %H:%M:%S")
            random_word = random.choice(words)
            content = f"[{timestamp_str}] Entry token: {random_word}-{random.randint(1000, 9999)}\n"
            
            with open(filename, "a") as f:
                f.write(content)
            
            # Form commit timestamp with slight random time variation within the day
            hour = random.randint(8, 22)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            commit_dt = current_date.replace(hour=hour, minute=minute, second=second)
            date_str = commit_dt.strftime("%Y-%m-%dT%H:%M:%S")
            
            msg = random.choice(sample_messages)
            
            # Set environment variables for backdating
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = date_str
            env["GIT_COMMITTER_DATE"] = date_str
            
            subprocess.run(["git", "add", "."], check=True)
            subprocess.run(["git", "commit", "-m", msg], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            total_commits += 1

    current_date += timedelta(days=1)

print(f"Successfully created {total_commits} commits.")
