import os
import random
import subprocess
from datetime import datetime, timedelta

# Repository path
REPO_PATH = r"D:\projects\ayne"

os.chdir(REPO_PATH)

# File to modify
FILE = "history.txt"

# Number of days back
DAYS = 40

for i in range(DAYS):
    day = datetime.now() - timedelta(days=i)

    # Random number of commits for that day
    commits = random.randint(2, 8)

    for j in range(commits):
        hour = random.randint(9, 18)
        minute = random.randint(0, 59)
        second = random.randint(0, 59)

        commit_date = day.replace(
            hour=hour,
            minute=minute,
            second=second,
            microsecond=0
        )

        with open(FILE, "a") as f:
            f.write(f"{commit_date}\n")

        subprocess.run(["git", "add", FILE])

        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = commit_date.isoformat()
        env["GIT_COMMITTER_DATE"] = commit_date.isoformat()

        subprocess.run(
            ["git", "commit", "-m", f"Update {commit_date.date()}"],
            env=env
        )

print("Done!")