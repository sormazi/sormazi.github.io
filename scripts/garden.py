"""Builds garden.json for the pond on sormazi.github.io.

Runs once a day in GitHub Actions. Uses only public data, plus contribution counts (numbers only)
when GARDEN_TOKEN is set. Never writes the name of a private repo.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

USER = os.environ.get("GARDEN_USER", "sormazi")
TOKEN = os.environ.get("GARDEN_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
API = "https://api.github.com"
NOW = dt.datetime.now(dt.timezone.utc)
CALLS = 0


def call(path, accept="application/vnd.github+json", data=None, token=None):
    """GET (or POST with data) a GitHub API path; returns (json, headers)."""
    global CALLS
    CALLS += 1
    url = path if path.startswith("http") else API + path
    headers = {"Accept": accept, "User-Agent": "sormazi-garden", "X-GitHub-Api-Version": "2022-11-28"}
    tok = token if token is not None else TOKEN
    if tok:
        headers["Authorization"] = "Bearer " + tok
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return (json.loads(raw) if raw else None), dict(r.headers)


def safe(path, default=None, **kw):
    try:
        return call(path, **kw)
    except urllib.error.HTTPError as e:
        print(f"  {e.code} on {path}", file=sys.stderr)
        return default, {}
    except Exception as e:  # network hiccup: keep going with what we have
        print(f"  error on {path}: {e}", file=sys.stderr)
        return default, {}


def paged(path, limit=1000):
    out, url = [], path
    while url and len(out) < limit:
        data, headers = safe(url, [])
        if not data:
            break
        out.extend(data if isinstance(data, list) else data.get("items", []))
        m = re.search(r'<([^>]+)>;\s*rel="next"', headers.get("Link", "") or headers.get("link", ""))
        url = m.group(1) if m else None
    return out


def count(path):
    """Number of items behind a list endpoint, using one request with per_page=1."""
    sep = "&" if "?" in path else "?"
    data, headers = safe(path + sep + "per_page=1", None)
    if data is None:
        return 0
    m = re.search(r'[?&]page=(\d+)>;\s*rel="last"', headers.get("Link", "") or headers.get("link", ""))
    return int(m.group(1)) if m else len(data)


def kind_of(r):
    text = " ".join([r.get("name") or "", r.get("description") or "", " ".join(r.get("topics") or [])]).lower()
    if re.search(r"\bgame|arcade|mmorpg|unity\b", text):
        return "game"
    if re.search(r"research|paper|experiment|replication|lab\b|study|benchmark|evaluat", text):
        return "research"
    return "tool"


PEOPLE = set()


def is_person(c):
    login = (c.get("login") or "").lower()
    return login and login != USER.lower() and c.get("type", "User") == "User" and not login.endswith("[bot]")


def repo_entry(r, contribution=False):
    full = r["full_name"]
    fork = bool(r.get("fork"))
    mine = count(f"/repos/{full}/commits?author={USER}")
    total = mine if not contribution else count(f"/repos/{full}/commits")
    collab = 0
    if not contribution and not fork:
        # people I've shared my own repos with; only a count leaves this script
        contributors, _ = safe(f"/repos/{full}/contributors?per_page=100", [])
        people = {c["login"].lower() for c in (contributors or []) if is_person(c)}
        PEOPLE.update(people)
        collab = len(people)
    has_release = (not fork) and count(f"/repos/{full}/releases") > 0
    return {
        "name": r["name"] if not contribution else full,
        "url": r["html_url"],
        "created": (r.get("created_at") or "")[:10],
        "pushed": (r.get("pushed_at") or "")[:10],
        "language": r.get("language") or "",
        "kind": kind_of(r),
        "stars": 0 if (contribution or fork) else r.get("stargazers_count", 0),
        "commits": mine,
        "commitsTotal": total,
        "collaborators": collab,
        "live": (not fork) and bool(r.get("has_pages") or r.get("homepage")),
        "release": has_release,
        "fork": bool(r.get("fork")),
        "contribution": contribution,
    }


def calendar(created_year):
    """Weekly contribution totals since the account was made. Needs a token for GraphQL."""
    q = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){contributionsCollection(from:$from,to:$to){
      contributionCalendar{weeks{firstDay contributionDays{contributionCount}}}}}}"""
    weeks = {}
    for year in range(created_year, NOW.year + 1):
        start = dt.datetime(year, 1, 1, tzinfo=dt.timezone.utc)
        end = min(dt.datetime(year, 12, 31, 23, 59, 59, tzinfo=dt.timezone.utc), NOW)
        data, _ = safe("/graphql", None, data={"query": q, "variables": {"login": USER, "from": start.isoformat(), "to": end.isoformat()}})
        try:
            for w in data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
                weeks[w["firstDay"]] = weeks.get(w["firstDay"], 0) + sum(d["contributionCount"] for d in w["contributionDays"])
        except Exception:
            return None
    return sorted(weeks.items())


def calendar_from_commits(repos):
    """Fallback without a token: weekly totals from my public commits."""
    weeks = {}
    for r in repos:
        for c in paged(f"/repos/{r['_full']}/commits?author={USER}&per_page=100", limit=1500):
            d = ((c.get("commit") or {}).get("author") or {}).get("date", "")[:10]
            if not d:
                continue
            day = dt.date.fromisoformat(d)
            monday = (day - dt.timedelta(days=day.weekday())).isoformat()
            weeks[monday] = weeks.get(monday, 0) + 1
    return sorted(weeks.items())


def main():
    user, _ = safe(f"/users/{USER}", {})
    created = (user or {}).get("created_at", NOW.isoformat())[:10]
    owned = [r for r in paged(f"/users/{USER}/repos?type=owner&per_page=100") if not r.get("private")]
    owned = [r for r in owned if r["name"].lower() != f"{USER}.github.io".lower()]
    print(f"{len(owned)} public repos", file=sys.stderr)
    repos = []
    for r in owned:
        e = repo_entry(r)
        e["_full"] = r["full_name"]
        repos.append(e)

    # public repos of others I've contributed to: merged pull requests and commits
    others = {}
    for it in paged(f"/search/issues?q=author:{USER}+type:pr+is:merged+-user:{USER}&per_page=100", limit=300):
        full = "/".join(it["repository_url"].split("/")[-2:])
        others[full] = True
    # (commit search is left out on purpose: it also finds copies of my commits in strangers' forks)
    contributions = []
    for full in sorted(others):
        r, _ = safe(f"/repos/{full}", None)
        if not r or r.get("private"):
            continue
        e = repo_entry(r, contribution=True)
        e["_full"] = full
        contributions.append(e)

    weeks = calendar(int(created[:4])) if os.environ.get("GARDEN_TOKEN") else None
    source = "calendar"
    if weeks is None:
        weeks = calendar_from_commits([r for r in repos + contributions if not r["fork"] or r["commits"]])
        source = "public commits"

    # most-pushed public repo in the last 7 days
    pushes = {}
    for ev in paged(f"/users/{USER}/events/public?per_page=100", limit=300):
        if ev.get("type") != "PushEvent":
            continue
        when = dt.datetime.fromisoformat(ev["created_at"].replace("Z", "+00:00"))
        if (NOW - when).days < 7:
            name = ev["repo"]["name"]
            pushes[name] = pushes.get(name, 0) + max(1, (ev.get("payload") or {}).get("size", 1))
    top = max(pushes, key=pushes.get) if pushes else ""
    top = top.split("/")[-1] if top.startswith(USER + "/") else top

    years = {}
    for day, n in weeks:
        years[day[:4]] = years.get(day[:4], 0) + n
    for e in repos + contributions:
        e.pop("_full", None)
    out = {
        "user": USER,
        "since": created,
        "generated": NOW.date().isoformat(),
        "calendarSource": source,
        "repos": repos,
        "contributions": contributions,
        "weeks": weeks,
        "years": years,
        "topThisWeek": top,
        "collaborators": len(PEOPLE),
    }
    path = os.path.join(os.path.dirname(__file__), "..", "garden.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(f"wrote garden.json: {len(repos)} repos, {len(contributions)} contributions, {len(weeks)} weeks ({source}), {CALLS} API calls", file=sys.stderr)


if __name__ == "__main__":
    main()
