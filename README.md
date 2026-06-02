# DevLens 🔍

A Python application that analyzes any GitHub developer's public profile and generates a visual HTML report automatically.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python)
![GitHub API](https://img.shields.io/badge/API-GitHub%20REST-black?style=flat&logo=github)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

---

## What it does

You type a GitHub username, DevLens fetches the public data, processes it and opens a styled report in your browser with:

- Avatar, name and bio
- Developer level badge *(Just Getting Started → Open Source Legend)*
- Stats grid — total stars, forks, repos and followers
- Language distribution bars
- Score ring *(calculated from repos, followers, stars, bio and location)*
- Top repository card

---

## Project Structure

```
devlens/
├── app.py           # Main orchestrator — connects all modules and generates the HTML
├── github_api.py    # GitHub REST API communication
├── analytics.py     # Data processing and score calculation
└── template.html    # HTML/CSS visual template
```

Each file has a single responsibility. If the API changes, only `github_api.py` needs to be updated. If the UI changes, only `template.html` needs to be updated.

---

## Requirements

- Python 3.8+
- `requests` library

Install dependencies:

```bash
pip install requests
```

---

## How to run

```bash
python3 app.py
```

Then type any GitHub username when prompted:

```
Enter a GitHub username: torvalds
Profile generated: /path/to/perfil.html
```

The report opens automatically in your default browser.

---

## How the score is calculated

| Criteria | Max points |
|---|---|
| Public repositories | 20 pts |
| Followers | 20 pts |
| Total stars | 10 pts |
| Has bio | 5 pts |
| Has location | 3 pts |
| **Total** | **58 pts** |

### Developer levels

| Score | Level |
|---|---|
| 0–19 | Just Getting Started |
| 20–39 | Weekend Hacker |
| 40–59 | Rising Star |
| 60–79 | Senior Developer |
| 80+ | Open Source Legend |

---

## API used

**GitHub REST API** — public, free, no authentication required for basic profile and repository queries.

- Profile endpoint: `https://api.github.com/users/{username}`
- Repos endpoint: `https://api.github.com/users/{username}/repos?per_page=100&sort=stars`

---

## Author

**Gean Lima** — 2026
