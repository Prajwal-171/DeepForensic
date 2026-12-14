"""
GitHub Push Automation Script
-----------------------------
Usage:
python push_to_github.py --repo "https://github.com/YOUR_USERNAME/YOUR_REPO.git"
"""

import os
import sys
import argparse

def push_to_github(repo_url):
    print("==================================================")
    print("        DEEPFORENSIC AI GITHUB PUBLISHER          ")
    print("==================================================")
    print(f"[*] Setting remote origin URL: {repo_url}")

    os.system("git remote remove origin")
    os.system(f"git remote add origin {repo_url}")
    os.system("git branch -M main")

    print("[*] Pushing commits to GitHub (main branch)...")
    res = os.system("git push -u origin main")

    if res == 0:
        print("\n[✔] SUCCESS: DeepForensic AI project published to GitHub!")
        print(f"[✔] Repository Link: {repo_url}")
    else:
        print("\n[!] Push incomplete. Please ensure you are logged into GitHub CLI or have set your Personal Access Token (PAT).")
    print("==================================================")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Push DeepForensic AI to GitHub")
    parser.add_argument("--repo", type=str, required=True, help="Your GitHub repository HTTPS URL")
    args = parser.parse_args()
    push_to_github(args.repo)
