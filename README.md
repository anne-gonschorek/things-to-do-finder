# Things-to-do finder

A weekly Claude Code routine that scans events listings and small Instagram accounts and turns the best finds into one phone page of things to do.

<img src="screenshots/phone.png" width="360" alt="The example page at phone width">

## Who it's for
Anyone who keeps missing small local events because they only get posted on Instagram, or advertised somewhere they don't look. I built it for my own weekends. This copy is set up for you to fill in your own city, taste and sources; the example week shows what a page looks like.

## How it works
1. Once a week a scheduled task in Claude Code runs `ROUTINE.md`, which reads `taste.md` (what you like and what never to suggest), `sources.md` (venues, listings and Instagram accounts to check) and last week's list.
2. It reads the web listings and, read only, the latest posts of each Instagram account in a signed-in browser.
3. It picks 10 to 15 items from Friday to the next week, inside your budget, distances and free times: at least 3 free (or as many as you asked for), at least 2 surprises, one trip idea and at least one thing at home. Every item needs a source it opened, a checked date and the price as the source gives it. Doubts go in a yellow "check" note.
4. It writes the week as JSON (`weeks/example-week.json` shows the shape) and runs `build.py`, which fills `page-template.html` and writes `this-week.html`.
5. The page is published as a Claude artifact. Each item has a "We went" tick saved in the page's own store, and next week's run reads the ticks and leans towards more of what you went to. This works on my weekly runs; Claude's public docs don't describe the page store yet. Outside Claude the ticks stay hidden.

## How I built it with Claude Code
- I started by talking through the problem with Claude, then did a short taste interview that became `taste.md`.
- Claude showed three layouts; I picked one, a timeline by day with a small drawing beside each find. I kept the drawings over real photos.
- Nothing invented: every find carries the link Claude opened and a checked date, and anything in doubt shows as a yellow note.
- The routine runs on a schedule in Claude Code and reads Instagram through Claude in Chrome, read only.

## Set it up
You need Python 3 and the Claude desktop app with Claude Code on a paid Claude plan, signed in, on a computer that's awake when the task runs. Reading Instagram needs [Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome), signed in to your Instagram account.

1. Try the page with the example week:

   ```
   python3 build.py weeks/example-week.json
   ```

   This writes `this-week.html` next to the script. Open it in a browser.
2. Open Claude Code in this folder and say "Follow SETUP.md". Claude interviews you one question at a time: who you go with, where you live and how far you'll travel, when you're free, your budget, what you love and what to never suggest, and whether to read Instagram. It then writes `taste.md`, finds and checks sources for `sources.md`, fills in `ROUTINE.md`, and walks you through scheduling it.
3. The schedule is a weekly local scheduled task in the Claude desktop app, so it only runs while your computer is awake and the app is open ([how-to](https://code.claude.com/docs/en/desktop-scheduled-tasks)). A cloud scheduled task won't work: it can't see this folder or your signed-in browser.
4. After the first run, Claude publishes `this-week.html` as an artifact on claude.ai. Put that page's link into `<your page URL>` in `ROUTINE.md`, so each week updates the same page and keeps its ticks.

The "We went" ticks only show when the page is published as a Claude artifact, because they're saved in the artifact's own store. Opened as a plain file, the page works without them.

## Files
- `ROUTINE.md`: the routine prompt, with personal details replaced by placeholders
- `build.py`: builds the page from a week's JSON
- `page-template.html`: the page layout and drawings
- `SETUP.md`: the set-up interview Claude runs with you
- `taste.md`, `sources.md`: blank templates the interview fills in
- `weeks/example-week.json`: an invented example week
- `this-week.html`: the page built from the example
