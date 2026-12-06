# cool stuff

Avi Sharma's personal site, live at https://sormazi.github.io.
A pixel lotus you scroll into. Every petal with a warm glow is a project. The seed chambers in the cross-section and the microscopic level are ready for more, and light up once they have entries.

## Adding a project

1. Record a few seconds of the project in use: gameplay for a game, the main screen for an app, an animation of the method for research.
2. Pixelate it to 192x108 frames at 12 fps and stack the frames top to bottom into one PNG in `assets/`.
3. Add an entry to `LOG` at the top of the script in `index.html`:

   ```js
   { name, repo, video: 'assets/name.png', frames, kind: 'own' or 'contribution', stop: ['petal'] }
   ```

   `stop` says where it shows up in the dive, and an entry can be in more than one place:
   - `'petal'`: one project per petal on the landing flower. Keep petal entries in order, oldest first; the oldest go on the outer petals.
   - `'seed'`: the featured shelf in the cross-section, at most five. Add `rank: 1, 2, ...` for the order, best first. The cross-section only holds the camera, and the corner seed only appears, once there is at least one seed entry.
   - `'micro'`: the microscopic level, for company projects.

   Also give each entry `desc` (one line), `facts` (a short row such as `['game', 'solo', 'in progress']`) and `links` (`[{ kind: 'github' | 'play', href }]`). Only link public repos and live sites; for a private repo leave `links` empty and put `private` in the facts. Mark one petal entry `lead: true` to put it on the middle front petal.

   `section` is optional and unused for now.

Hovering with the cursor (the torch) opens a project's card: its video plays inside a dew drop, with the name, a line about it, a few facts and its links. On phones a tap does the same. First-time visitors get a short guided hint, a ghost torch that lights the lead project, then a scroll nudge; both are remembered on the device and don't repeat.
