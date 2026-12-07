# cool stuff

Avi Sharma's personal site, live at https://sormazi.github.io.
A pixel lotus standing in a dark pond, which you can turn like a carousel and scroll into. Every petal with a warm glow is a project. The pond around it grows from my GitHub activity. The seed chambers in the cross-section and the microscopic level are ready for more, and light up once they have entries.

## Adding a project

1. Record a few seconds of the project in use: gameplay for a game, the main screen for an app, an animation of the method for research.
2. Pixelate it to 192x108 frames at 12 fps and stack the frames top to bottom into one PNG in `assets/`.
3. Add an entry to `LOG` at the top of the script in `index.html`:

   ```js
   { name, repo, video: 'assets/name.png', frames, kind: 'own' or 'contribution', stop: ['petal'], slug: 'name' }
   ```

   `stop` says where it shows up in the dive, and an entry can be in more than one place:
   - `'petal'`: one project per petal, spread evenly around the outer ring of the flower so turning it brings each one to the front. Mark one entry `lead: true`; it faces front when the flower is at rest.
   - `'seed'`: the featured shelf in the cross-section, at most five. Add `rank: 1, 2, ...` for the order, best first. The cross-section only holds the camera, and the corner seed only appears, once there is at least one seed entry.
   - `'micro'`: the microscopic level, for company projects.

   Also give each entry `desc` (one line), `facts` (a short row such as `['game', 'solo', 'in progress']`) and `links` (`[{ kind: 'github' | 'play', href }]`). Only link public repos and live sites; for a private repo leave `links` empty and put `private` in the facts. The first fact (`game`, `research` or `tool`) also decides how that repo grows in the pond.

   `slug` is the project's address on the page. The current ones are `commencement`, `crisis-bargaining-lab` and `agent-harnesses`.

   `section` is optional and unused for now.

## Turning the flower

Drag sideways with the mouse (after a few pixels, so a plain click stays a click), or swipe sideways on a phone, and the whole plant turns around its stem, pond and roots included. It coasts, then settles with the nearest project in front and opens that project's card. The left and right arrow keys step from project to project. On phones a vertical swipe still scrolls the dive. A row of small dots under the flower shows one dot per project, with the front one lit. The flower turns back to its home angle before the dive goes in.

Hovering with the cursor (the torch) still opens any project's card: its video plays inside a dew drop, with the name, a line about it, a few facts and its links. On phones a tap does the same.

## Deep links and the plain page

- `https://sormazi.github.io/#commencement` (or `#crisis-bargaining-lab`, `#agent-harnesses`) opens the flower turned to that project with its card playing, and skips the first-visit guide. Turning the flower updates the address without adding history entries.
- `https://sormazi.github.io/?plain` is a plain, readable text page in the same dark style: every project in `LOG` with its line, facts and links, and the contacts from the footer. It is built from `LOG`, so it never needs editing by hand.

## The pond and garden.json

A GitHub Action (`.github/workflows/garden.yml`) runs `scripts/garden.py` every day at 09:17 UTC and can be run by hand from the Actions tab (Run workflow). It writes `garden.json` and commits it only when something changed. Visitors' browsers never call the GitHub API; the page reads `garden.json` once. If the file is missing or more than two weeks old, the page still works and the pond is simply sparse.

What `garden.json` holds:

- every public repo I own: name, created date, my commit count, last push, primary language, stars, whether it has a live site or a release, and, for my own repos, how many people other than me have committed to them (a count, never names)
- every public repo of someone else where I've had a pull request merged, with the same fields, marked as a contribution
- my contributions per week, and per year
- the public repo I pushed to most in the last 7 days
- private repos never appear by name; with the token below, private contributions only show up inside the weekly and yearly totals

How the pond reads it:

- each repo is a plant; older repos sit further out, near the edges; games grow as reeds, research as lily buds, tools and apps as pads, and anything with a live site or release as a small lotus that never rivals the main one
- size follows commits; a repo pushed in the last month blooms, a quiet one closes, and one untouched for over a year becomes a seed pod
- contributions to other people's repos drift in at the pond's edge
- weekly activity becomes duckweed and moss on the water, denser in busy weeks
- stars become a few dragonflies near that repo's plant, and the people I've built with become koi, one each, unnamed
- this week's most-pushed public repo is a bud near the stem, opening slowly
- under the waterline the mud holds a lotus root with one node per repo and a thin stem rising to each plant, one layer per year of activity (thicker in busier years), and dark seeds for dormant repos and untouched forks; the torch lights the mud, and on phones a long press does
- the light follows the real time in New York (dawn mist, cooler midday, deep night, when the lotus closes very slightly), and the moon in the sky and in the water is in its real phase
- on a first visit the pond fast-forwards from the first commit to today in about two seconds, then the lotus opens; this is remembered on the device and skipped for anyone who prefers reduced motion

### The GARDEN_TOKEN secret (optional, for the contribution calendar)

Without it, the weekly totals are counted from public commits. With it, they come from the real contribution calendar. Private contributions are included there as plain numbers only if Include private contributions on my profile is turned on in your GitHub profile settings; repo names are never included either way.

1. On GitHub, open Settings, then Developer settings, then Personal access tokens, then Fine-grained tokens, and choose Generate new token.
2. Name it `garden`, set an expiration (a year is fine; you'll get an email before it runs out), and set Resource owner to your own account.
3. Repository access: Public repositories (read-only). This is enough for the contribution calendar; don't grant any repository write access and don't add account permissions.
4. Generate the token and copy it. It is shown only once.
5. In this repository open Settings, then Secrets and variables, then Actions, choose New repository secret, name it `GARDEN_TOKEN` and paste the token as the value.
6. Run the workflow once by hand from the Actions tab to check it. The `calendarSource` field in `garden.json` will say `calendar` instead of `public commits`.

Never paste the token into a file in the repo, an issue or a commit message. If it ever leaks, delete it on the token page and make a new one.
