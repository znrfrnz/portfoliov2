import os
import httpx
import asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods={"GET"}, allow_headers=["*"])

USERNAME = os.getenv("GITHUB_USERNAME")
HEADERS = {"Authorization": f"Bearer {os.getenv('GITHUB_TOKEN')}"}

async def gh(url):
    async with httpx.AsyncClient() as c:
        return (await c.get(f"https://api.github.com{url}", headers=HEADERS)).json()
    
# commit tracker
@app.get("/commits")
async def commits():
    repos = await gh(f"/users/{USERNAME}/repos?sort=pushed&per_page=10")
    
    async def get_commits(r):
        data = await gh(f"/repos/{USERNAME}/{r['name']}/commits?author={USERNAME}&per_page=3")
        return [{"repo": r["name"], "message": c["commit"]["message"].split("\n")[0],
                 "date": c["commit"]["author"]["date"], "url": c["html_url"],
                 "sha": c["sha"][:7]} for c in data if isinstance(c, dict)]
    
    results = await asyncio.gather(*[get_commits(r) for r in repos])
    flat = [c for repo_commits in results for c in repo_commits]
    return sorted(flat, key=lambda x: x["date"], reverse=True)[:10]

#contribution calendar
@app.get("/contributions")
async def contributions():
    async with httpx.AsyncClient() as c:
        data = (await c.get(f"https://github-contributions-api.deno.dev/{USERNAME}.json")).json()

    days = [day for week in data.get("contributions", []) for day in week]

    streak = 0
    for day in reversed(days):
        if day["contributionCount"] > 0:
            streak += 1
        else:
            break

    return {
        "total": data.get("totalContributions", 0),
        "current_streak": streak,
        "contributions": days
    }