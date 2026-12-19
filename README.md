# cool stuff

Avi Sharma's personal site, live at https://sormazi.github.io.
A pixel lotus that turns slowly on its own, showing one project at a time, and that you can scroll into, all the way down to the microscopic level. Every petal with a warm glow is a project. The light and weather around the lotus follow New York. The seed chambers in the cross-section and the microscopic level are ready for more, and light up once they have entries.

## Adding a project

1. Record a few seconds of the project in use: gameplay for a game, the main screen for an app, an animation of the method for research.
2. Pixelate it to 192x108 frames at 12 fps and stack the frames top to bottom into one PNG in `assets/`. Leave out anything private, such as saved addresses.
3. Add an entry to `LOG` at the top of the script in `index.html`:

   ```js
   { name, repo, video: 'assets/name.png', frames, kind: 'own' or 'contribution', stop: ['petal'], slug: 'name' }
   ```

   `stop` says where it shows up in the dive, and an entry can be in more than one place:
   - `'petal'`: one project per petal, spread evenly around the outer ring of the flower so turning it brings each one to the front. Mark one entry `lead: true`; it faces front when the flower is at rest.
   - `'seed'`: the featured shelf in the cross-section, at most five. Add `rank: 1, 2, ...` for the order, best first. The cross-section only holds the camera, and the corner seed only appears, once there is at least one seed entry.
   - `'micro'`: the microscopic level, for company projects.

   Also give each entry `desc` (one line), `facts` (a short row such as `['game', 'solo', 'in progress']`) and `links` (`[{ kind: 'github' | 'play', href }]`). Only link public repos and live sites; for a private repo leave `links` empty and put `private` in the facts.

   `slug` is the project's address on the page. The current ones are `commencement`, `crisis-bargaining-lab`, `agent-harnesses`, `grocery` and `raga-clock`.

   `section` is optional and unused for now.

The project videos are only downloaded when their petal comes near the front, or when their card opens.

## The carousel

On arrival the lotus turns through every project once, pausing about 4 seconds on each with its card open and its video playing, then comes back to the first project and stops. It doesn't keep looping. Each time the visitor comes back up to the top from the dive, it plays one round again. The address is not changed while it turns on its own.

- A click or tap on the flower catches it, like a hand would, and the visitor is in control. Moving the cursor (the torch) over the flower also holds it still; a cursor left resting on the page for a couple of seconds does not, so the turning carries on. While the mouse is over the open card, or a finger is held on it on a phone, the card stays up for as long as that lasts; the turning carries on about a second after it leaves. If the round was stopped partway, it carries on after about 25 seconds without any interaction, from wherever it is, and still ends back on the first project. Once the round has ended it stays still.
- Drag sideways with the mouse (after a few pixels, so a plain click stays a click), or swipe sideways on a phone, to turn it. A vertical swipe still scrolls the dive.
- The physics:
  - a throw keeps it spinning; a hard flick spins it a few times round, up to a top speed
  - air drag and a little friction slow it down gradually
  - once it is slow, a soft magnetic pull settles the nearest project in front and opens its card, and the address changes to that project's link without adding history entries
  - while it spins, the petals trail slightly behind and spread open a little
  - when it stops, the head wobbles back on its stem like a damped spring
- The left and right arrow keys step from project to project.
- On Android a very short vibration marks a project settling in front (iPhones don't let websites do this).
- On phones, a small tilt button turns on tilt to turn: tilting the phone sideways sets the flower rolling. It is off until the visitor taps it (iPhones ask for permission), and it never affects scrolling.
- A row of small dots under the flower shows one dot per project, with the front one lit. The flower turns back to its home angle before the dive goes in.
- On desktop the cursor turns into a small pixel open hand with arrows either side while it is over the flower, and a closed hand while dragging.
- With reduced motion turned on, nothing turns on its own, there is no momentum, and the arrow keys and swipes step straight from project to project.

Hovering with the torch still opens any project's card: its video plays inside a dew drop, with the name, a line about it, a few facts and its links. On phones a tap does the same.

## The greeting

Every visit opens with a short pixel-game moment. The line "Hi, I'm Avi! This is my log of cool stuff." appears at a small size, "Avi" hops up and bumps a small clay block with a lotus mark, a lotus seed pops out and drops onto "Avi", "Avi" flickers big and small like a power-up, and then the whole line grows to its full size (28px on computers; on phones it splits into "Hi, I'm Avi!" at 24px over the rest at 17px). It takes about two and a half seconds. The block stays above "Avi", empty, and clicking it (or Tab and Enter) plays the moment again (counted as `greeting-replay`). It blinks out in a few pixel steps as soon as the dive starts, and once the visitor is back at the top it drops back in from above, bounces and flashes, like a block appearing in a game. With reduced motion the line is shown at full size straight away and there is no block. The first-visit ghost waits until the greeting has finished.

Once grown, the greeting has a hard one-pixel outline in the sky's opposite colour, like text in a game. The footer is larger too and has the same outline, so both read cleanly over any sky. On computers the flower sits a little lower so the bigger line has clear air above it.

## The project dots

The dots under the flower, one per project, are small pixel gems: a highlight pixel, a shade pixel and a dark outline, so they read over petals, leaf or sky. Their tint follows New York's sky (moonlit blue-white at night, peach in the golden hours, cream by day). The current project's dot is a bigger gold gem that glows only at night, and dots on the far side of the flower are smaller and dimmer.

## Nudges

- **First visit.** A ghost torch drifts to the lead project and opens its card, then takes hold of the flower and flicks it sideways. The flower really spins with the throw physics and settles on the next project. On phones the project petals pulse once and a pixel finger swipes under the flower instead. This is remembered on the device and shown once. It is skipped on deep links, with reduced motion, and as soon as the visitor touches, drags or scrolls.
- **Going inside.** When the round ends, a hint comes up under the flower: "scroll to go inside" on desktop, "swipe up to go inside" on phones. It shows every time a round finishes, on every visit, in every browser. With reduced motion it appears after a few seconds. If the visitor has been at the top for 40 seconds with the flower still, it shows anyway.
- **Coming back up.** At the microscopic level a hint at the top says "scroll back up" (or "swipe down to go back up").
- **Depth markers.** Five small marks near the right edge, one per layer: flower, pod, cross-section, petal surface, microscopic. The current layer is lit, layers already passed this visit are half lit, the rest are dim. Hovering or focusing a mark shows its name, and clicking or tapping it goes straight to that layer. They are buttons, so Tab and Enter work. Their colour follows the sky like the other text.

## New York time and weather

- **Time of day.** The page works out the sun's height over New York from the visitor's clock (America/New_York), so everyone sees New York's sky whatever their own time zone. The whole background, edge to edge, is that sky: a pixel-banded gradient that moves through night, blue hour, dawn, sunrise, golden morning, daylight blue, afternoon, golden hour, sunset and dusk, with a soft glow low on the sun's side.
  - Stars come out every night and twinkle in pixel steps; behind cloud they are dimmer. When it is mostly clear the moon shows in its real phase.
  - Clouds turn the sky grey and muted, fog makes it hazy and pale.
  - The sky fades back to the dark background as you scroll into the dive, so the pod, cross-section, petal surface and microscopic level look the same as before.
  - The flower keeps its colours. The sky only lights it: an edge light in the sky's colour, light that comes from the east (screen right) in the morning, the west in the evening and from above at noon, shadows tinted by the sky, and slightly closed petals at night. At clear noon it looks as it always has.
  - The stems and the leaf stalk always run off the bottom of the screen, on phones too, so the plant never looks cut off.
  - Text switches between light and dark with the sky: the greeting, footer, dot arc, hint, icons and tilt button. Each strip of text (the greeting at the top, the bottom strip with the hint, icons and footer) picks its own colour, and the sky right behind it is kept on the readable side of that colour, so text stays at 4.5:1 contrast or more at every hour and in every weather. The dots of the arc keep at least 3:1. Cards keep their dark backing, and `?plain` stays dark.
- **Weather.** Current New York conditions come from Open-Meteo (free, no key) when the page opens, and are cached on the device for 15 minutes. If the request fails, the flower looks as it always does; nothing waits on it. Each visitor's browser contacts Open-Meteo directly.
- **What the flower does:**
  - harsh sun: a crisp bright edge on the petals
  - scorching heat (feels like 32°C / 90°F or more): faint heat shimmer, and the petals open a little wider
  - wind: real speed and direction set how much and which way it sways and leans; gusts make the petals flutter
  - clouds: flatter, dimmer light, and a grey sky
  - fog: hazier depth and a pale sky
  - rain and drizzle: pixel streaks falling through the depth layers, drops gathering on the petals and the leaf and now and then rolling off, the petals bowing slightly and springing back
  - thunderstorms: rain plus a rare, soft flash
  - snow: slow flakes; heavy snow or deep snow on the ground adds denser flakes, snow settling on the outer petals and the leaf, and the flower half-closing, while it keeps turning
- Rain and snow never cover the greeting, the cards, the dot arc or the footer. With reduced motion they are still textures and there are no flashes. Phones draw fewer particles.
- **Testing a state.** Add `?prof&wx=STATE&t=HOUR` to the address, for example `?prof&wx=snow-heavy&t=19.25` (7:15 pm in New York). States: `clear`, `cloud`, `fog`, `sun`, `heat`, `wind`, `drizzle`, `rain`, `rain-heavy`, `storm`, `snow`, `snow-heavy`. The override only works together with `?prof`.

## Performance

The flower is drawn point by point into small buffers (220 pixels wide on computers, 176 on phones) and scaled up with hard edges. A few things keep that smooth in every browser:

- **Blur.** The layers in front of and behind the focus are blurred during the dive. A small blur is a CSS blur, which keeps the crisp pixel edges. Once it is wider than about one buffer pixel, the page blurs the small buffer itself (shrunk first, then three quick box passes) and the browser scales it up smoothly. It looks the same, but Safari no longer has to blur full-screen layers at full resolution every frame, which was the lag just before the flower opens into the core.
- **Frame-time guard.** The page keeps a running average of how long drawing the flower takes. If it goes over 11 ms on a device, the flower is redrawn every other frame, and in between the browser stretches the last drawing to the camera's zoom so the dive still moves every frame. It switches back once drawing is under 7 ms again. Fast machines never notice it.
- **Warm-up.** A second or so after the page settles at the top, while the flower is still, it quietly draws one practice frame per frame at the depths where new code paths start (petals falling, the pod ripening, the cut). The browser has then compiled them before anyone scrolls there, so there's no stutter the first time.
- **Less work per point.** Points already hidden behind nearer ones skip their lighting, each point works out its two dithered colours once, the stamens' tremble and the pod's shine are worked out once per frame, and the seed pod reshapes in small steps instead of every frame.

## Deep links and the plain page

- `https://sormazi.github.io/#commencement` (or `#crisis-bargaining-lab`, `#agent-harnesses`, `#grocery`) opens the flower turned to that project with its card playing, and skips the first-visit guide.
- `https://sormazi.github.io/?plain` is a plain, readable text page in the same dark style: every project in `LOG` with its line, facts and links, and the contacts from the footer. It is built from `LOG`, so it never needs editing by hand.

## Link preview

`share-pixel.png` (1200x630) is the lotus drawn about 60 pixels tall and scaled up with hard edges, so it still reads as pixel art in a small WhatsApp or iMessage card. It has a new file name so old cached previews refresh.

## GitHub activity and garden.json

The pond from the last version is gone. GitHub activity now shows inside the cards and petals instead:

- each project card with a public repo shows when it was last updated, such as "updated 3 days ago"
- if a project's repo was pushed to in the last 7 days, its petal carries a small dew drop
- private repos never show activity

A GitHub Action (`.github/workflows/garden.yml`) runs `scripts/garden.py` every day at 09:17 UTC and can be run by hand from the Actions tab (Run workflow). It writes `garden.json` and commits it only when something changed. Visitors' browsers never call the GitHub API; the page reads `garden.json` once. If the file is missing or more than two weeks old, the "updated" facts and dew drops simply don't show.

`garden.json` still holds the same data as before (public repos with their dates, commits, stars, collaborator counts; contributions to other people's repos; weekly and yearly totals; this week's most-pushed public repo), in case it is useful again later. Private repos never appear by name.

### The GARDEN_TOKEN secret (optional, for the contribution calendar)

Without it, the weekly totals are counted from public commits. With it, they come from the real contribution calendar. Private contributions are included there as plain numbers only if Include private contributions on my profile is turned on in your GitHub profile settings; repo names are never included either way.

1. On GitHub, open Settings, then Developer settings, then Personal access tokens, then Fine-grained tokens, and choose Generate new token.
2. Name it `garden`, set an expiration (a year is fine; you'll get an email before it runs out), and set Resource owner to your own account.
3. Repository access: Public repositories (read-only). This is enough for the contribution calendar; don't grant any repository write access and don't add account permissions.
4. Generate the token and copy it. It is shown only once.
5. In this repository open Settings, then Secrets and variables, then Actions, choose New repository secret, name it `GARDEN_TOKEN` and paste the token as the value.
6. Run the workflow once by hand from the Actions tab to check it. The `calendarSource` field in `garden.json` will say `calendar` instead of `public commits`.

Never paste the token into a file in the repo, an issue or a commit message. If it ever leaks, delete it on the token page and make a new one.

## Visitor stats

The page loads GoatCounter (https://sormazi.goatcounter.com), which doesn't use cookies. It counts:

- page views of the landing page, and of `?plain` as `/plain`
- `card-SLUG` events: a project card opened by a visitor's own hover, tap or turn, once per project per visit; cards the carousel opens on its own don't count
- `deep-SLUG` events: a visit that arrives on a deep link
- `dive-micro`: the dive reaching the microscopic level, once per visit
- `depth-pod`, `depth-cross-section`, `depth-petal-surface`, `depth-microscopic`: how deep a visit got, each at most once per visit
- `spin-drag`: the first time in a visit that the visitor drags or throws the flower
- `round-complete`: the flower finishing its round through every project
- `depth-marker-click`: a depth marker used to jump to a layer
- `greeting-replay`: the greeting's block clicked to play it again

Nothing else is sent: no weather, no tilt data, no names or text. If the script is blocked, the page works the same.
