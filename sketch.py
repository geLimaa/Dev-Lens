from github_api import get_user_profile, get_user_repos
from analytics import analyze_profile

username = "sindresorhus"
profile = get_user_profile(username)
repos = get_user_repos(username)

if profile is None:
  print("User not found :(")
else:
  analysis = analyze_profile(profile, repos)

  print("Name:", profile.get("name"))
  print("Login:", profile.get("login"))
  print("Bio:", profile.get("bio"))
  print("Followers:", profile.get("followers"))
  print("Public Repositories:", profile.get("public_repos"))
  print()

  print("Analysis:")
  print("Total Stars:", analysis["total_stars"])
  print("Total Forks:", analysis["total_forks"])
  print("Main Language:", analysis["main_language"])
  print("Most Starred Repositorie:", analysis["most_starred_repo"])
  print("Profile Score:", analysis["score"])

