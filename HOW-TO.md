# Adding a lecture to the maps

The site reads `public/data/<subject>.json` from the main branch, so a push is enough. It needs no Netlify deploy and uses no credits.
On main change ONLY `public/data/*.json`. Any other file on main starts a Netlify build, which costs credits. These helper files live on the branch `tools`:
`git worktree add ../tools-branch origin/tools -B tools` puts them beside the main clone. Below, `T` is that folder.

## Content
- Only what is in the lecturer's file. Nothing from memory or from other books. Read every page as a picture, because many files are handwritten.
- English first, with the Arabic under it: simple Iraqi Arabic, full, never shortened. Key terms stay in English.
- Work every number again. When the file has a mistake, show the right solution and say in the Arabic line what the file wrote.
- Solved problems go step by step. Homework goes under `hw` without a solution.
- Every point needs a drawing: `on` in a figure lists the names of the points it explains. Simple drawings of our own, never a copy of a book's picture.
- Arabic lectures, syllabuses, textbooks and lab sheets get no map. Lab experiments wait for the owner's word.

## How
1. Copy `T/lectures-2027-01-02.mjs` to a new file with today's date and keep its helpers. It shows every shape of data: `L` (lecture), `it` (point; kinds: law, when, steps, tip), `law`, `st` (step), `f` (figure), `G` (graph), `V` (three dimensions), and `put`, which checks the names, steps, words and drawings before it writes.
2. In equations: `\gv{}` what is given, `\ou{}` what comes out, `\an{}` an angle. Long equations are split with `aligned` so that they fit a phone.
3. A new lecture gets the next id in its subject. Put the lecturer's own file in `files`.
4. Try it on a copy: `cp -r public /tmp/maps-check && node T/<file>.mjs /tmp/maps-check/data`, then `python3 T/check.py maths:8`. In `/tmp/maps-check/config.js` the data must come from the local folder. No errors, nothing wider than the phone, no text outside a drawing. Look at the screenshots `/tmp/check-390-*.png` and `/tmp/check-1366-*.png`.
5. Run it on `public/data`, add the file ids to `T/done.json`, commit and push main, then commit and push the branch `tools`.
