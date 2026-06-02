import webbrowser
import os
from github_api import get_user_profile, get_user_repos
from analytics import analyze_profile


def format_number(n):
  if n >= 1000:
    return f"{n/1000:.1f}k"
  return str(n)


def get_dev_level(score):
  if score >= 80:
    return "Open Source Legend"
  elif score >= 60:
    return "Senior Developer"
  elif score >= 40:
    return "Rising Star"
  elif score >= 20:
    return "Weekend Hacker"
  else:
    return "Just Getting Started"


def build_language_bars(language_count):
  if not language_count:
    return "<p>No language data</p>"

  total = sum(language_count.values())
  sorted_langs = sorted(language_count.items(), key=lambda x: x[1], reverse=True)[:5]
  colors = ["#7c6aff", "#3de0c0", "#ff6b6b", "#ffb347", "#a8e063"]

  bars = ""
  for i, (lang, count) in enumerate(sorted_langs):
    percent = round((count / total) * 100)
    bars += f"""
    <div class="lang-item">
      <div class="lang-name">{lang}</div>
      <div class="lang-bar-wrap">
        <div class="lang-bar" style="width:{percent}%; background:{colors[i]};"></div>
      </div>
      <div class="lang-pct">{percent}%</div>
    </div>"""

  return bars


def generate_html(profile, repos, analysis):
  script_dir = os.path.dirname(os.path.abspath(__file__))

  with open(os.path.join(script_dir, "template.html"), "r", encoding="utf-8") as f:
    html = f.read()

  score = analysis["score"]
  score_offset = round(314 - (score / 100) * 314)

  most_starred = analysis.get("most_starred_repo_data")
  if most_starred:
    repo_name = most_starred.get("name", "N/A")
    repo_stars = format_number(most_starred.get("stargazers_count", 0))
    repo_forks = format_number(most_starred.get("forks_count", 0))
    repo_lang = most_starred.get("language") or "Unknown"
  else:
    repo_name = "N/A"
    repo_stars = "0"
    repo_forks = "0"
    repo_lang = "Unknown"

  replacements = {
    "{{name}}":                       profile.get("name") or profile.get("login"),
    "{{login}}":                      profile.get("login"),
    "{{bio}}":                        profile.get("bio") or "No bio provided.",
    "{{avatar_url}}":                 profile.get("avatar_url", ""),
    "{{dev_level}}":                  get_dev_level(score),
    "{{total_stars}}":                format_number(analysis["total_stars"]),
    "{{total_forks}}":                format_number(analysis["total_forks"]),
    "{{public_repos}}":               format_number(analysis["total_repos"]),
    "{{followers}}":                  format_number(analysis["followers"]),
    "{{score}}":                      str(score),
    "{{score_offset}}":               str(score_offset),
    "{{most_starred_repo}}":          repo_name,
    "{{most_starred_repo_stars}}":    repo_stars,
    "{{most_starred_repo_forks}}":    repo_forks,
    "{{most_starred_repo_language}}": repo_lang,
    "{{language_bars}}":              build_language_bars(analysis["language_count"]),
  }

  for placeholder, value in replacements.items():
    html = html.replace(placeholder, str(value))

  output_path = os.path.join(script_dir, "perfil.html")
  with open(output_path, "w", encoding="utf-8") as f:
    f.write(html)

  return output_path


# ── MAIN ──

username = input("Enter a GitHub username: ").strip()
profile = get_user_profile(username)
repos = get_user_repos(username)

if profile is None:
  print("User not found :(")
else:
  analysis = analyze_profile(profile, repos)
  output_path = generate_html(profile, repos, analysis)
  print(f"Profile generated: {output_path}")
  webbrowser.open(f"file://{output_path}")