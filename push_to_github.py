"""
GitHub Push Automation Script
-----------------------------
Usage:
python push_to_github.py --repo "https://github.com/Prajwal-171/DeepForensic.git" --token "YOUR_GITHUB_PERSONAL_ACCESS_TOKEN"
"""

import os
import sys
import argparse

def push_to_github(repo_url, token=None):
    print("==================================================")
    print("        DEEPFORENSIC AI GITHUB PUBLISHER          ")
    print("==================================================")

    if token:
        # Format token URL
        clean_url = repo_url.replace("https://", "").replace("http://", "")
        authenticated_url = f"https://{token}@{clean_url}"
    else:
        authenticated_url = repo_url

    print(f"[*] Setting remote origin URL: {repo_url}")

    os.system("git remote remove origin >nul 2>&1")
    os.system(f"git remote add origin {authenticated_url}")
    os.system("git branch -M main")

    print("[*] Pushing commits to GitHub (main branch)...")
    res = os.system("git push -u origin main")

    if res == 0:
        print("\n[✔] SUCCESS: DeepForensic AI project published to GitHub!")
        print(f"[✔] Repository Link: {repo_url}")
    else:
        print("\n[!] Push incomplete.")
        print("🔑 How to generate your GitHub Personal Access Token (PAT):")
        print("1. Go to GitHub ➔ Settings ➔ Developer Settings ➔ Personal Access Tokens ➔ Tokens (classic)")
        print("2. Click 'Generate new token' and check 'repo' permission.")
        print("3. Run this script with your token:")
        print(f'   python push_to_github.py --repo "{repo_url}" --token "YOUR_PAT_TOKEN"')
    print("==================================================")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Push DeepForensic AI to GitHub")
    parser.add_argument("--repo", type=str, required=True, help="Your GitHub repository HTTPS URL")
    parser.add_argument("--token", type=str, default=None, help="GitHub Personal Access Token (PAT)")
    args = parser.parse_args()
    push_to_github(args.repo, args.token)
