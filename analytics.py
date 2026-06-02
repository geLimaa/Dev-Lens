def analyze_profile(profile, repos):
  if profile is None:
    return None 
  
  if not repos:
    repos = []

  total_stars = 0
  total_forks = 0
  language_count = {}
  main_language = "Unknown"
  most_starred_repo = None

  for repo in repos:
    stars = repo.get("stargazers_count", 0)
    forks = repo.get("forks_count", 0)
    language = repo.get("language") or "Unkown"

    total_stars += stars
    total_forks += forks
    language_count[language] = language_count.get(language, 0) +1

    # Updating the starred repositorie
    if stars > 0:
      if most_starred_repo is None or stars > most_starred_repo.get("stargazers_count", 0):
        most_starred_repo = repo

  # Finding the main language
  max_count = 0
  for language in language_count:
    if language_count[language] > max_count:
      max_count = language_count[language]
      main_language = language

  # Calculating scores
  score = 0
  score += min(profile.get("public_repos", 0), 20)
  score += min(profile.get("followers", 0), 20)
  score += min(total_stars, 50) // 5
  if(profile.get("bio")):
    score += 5
  if(profile.get("location")):
    score += 3
  
  return {
    "total_repos": profile.get("public_repos", 0),
    "followers": profile.get("followers", 0),
    "total_stars": total_stars,
    "total_forks": total_forks,
    "main_language": main_language,
    "most_starred_repo": most_starred_repo.get("name") if most_starred_repo else "N/A",
    "most_starred_repo_data": most_starred_repo,
    "score": score,
    "language_count": language_count
  }

  
