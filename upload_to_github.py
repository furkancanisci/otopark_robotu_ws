#!/usr/bin/env python3

import os
import sys
import subprocess
import requests
import getpass
import base64
import json

def create_github_repo(username, token, repo_name, description="", private=False):
    """
    Create a new GitHub repository using the GitHub API
    """
    url = "https://api.github.com/user/repos"
    
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    data = {
        "name": repo_name,
        "description": description,
        "private": private,
        "auto_init": False
    }
    
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code == 201:
        print(f"Successfully created repository: {repo_name}")
        return response.json()
    else:
        print(f"Failed to create repository. Status code: {response.status_code}")
        print(f"Response: {response.text}")
        return None

def setup_git_and_push(username, token, repo_name):
    """
    Initialize git repository and push to GitHub
    """
    try:
        # Change to project directory
        os.chdir("/Users/furkancanisci/Desktop/otopark_robotu_ws")
        
        # Set git config
        subprocess.run(["git", "config", "--global", "user.name", username], check=True)
        subprocess.run(["git", "config", "--global", "user.email", f"{username}@users.noreply.github.com"], check=True)
        
        # Rename branch to main if it's master
        result = subprocess.run(["git", "branch", "--show-current"], capture_output=True, text=True)
        if result.stdout.strip() == "master":
            subprocess.run(["git", "branch", "-m", "main"], check=True)
        
        # Add remote origin
        remote_url = f"https://{username}:{token}@github.com/{username}/{repo_name}.git"
        subprocess.run(["git", "remote", "add", "origin", remote_url], check=True)
        
        # Push to GitHub
        subprocess.run(["git", "push", "-u", "origin", "main"], check=True)
        
        print("Successfully pushed code to GitHub!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"Error during git operations: {e}")
        return False

def main():
    print("GitHub Repository Creation and Upload Script")
    print("==========================================")
    
    # Get user credentials
    username = input("Enter your GitHub username: ")
    token = getpass.getpass("Enter your GitHub personal access token: ")
    repo_name = input("Enter repository name (default: otopark-robotu): ") or "otopark-robotu"
    description = input("Enter repository description (optional): ") or "Otopark Robotu - A parking assistance robot with navigation and autonomous parking capabilities"
    
    # Create repository
    print("\nCreating GitHub repository...")
    repo_data = create_github_repo(username, token, repo_name, description)
    
    if repo_data:
        print("\nPushing code to GitHub...")
        success = setup_git_and_push(username, token, repo_name)
        
        if success:
            repo_url = repo_data.get("html_url", f"https://github.com/{username}/{repo_name}")
            print(f"\nSUCCESS! Your repository is now available at: {repo_url}")
        else:
            print("\nFailed to push code to GitHub. You may need to push manually.")
    else:
        print("\nFailed to create GitHub repository. Please check your credentials and try again.")

if __name__ == "__main__":
    main()