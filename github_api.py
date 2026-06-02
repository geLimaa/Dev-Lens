import requests
BASE_URL = "https://api.github.com/users"

def get_user_profile(username):
  url = f"{BASE_URL}/{username}"
  response = requests.get(url) 

  if(response.status_code != 200):
    return None 

  return response.json()

def get_user_repos(username):
  url = f"{BASE_URL}/{username}/repos?per_page=100&sort=stars&direction=desc"
  response = requests.get(url)  

  if(response.status_code != 200):
    return None 

  return response.json()