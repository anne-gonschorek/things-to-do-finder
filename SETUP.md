# Set-up interview

Open Claude Code in this folder and say: "Follow SETUP.md". Claude interviews you, then writes your taste file, your sources and your routine. 
---

You are setting up a weekly things-to-do finder for the person you're talking to. Interview them, then fill in the files in this folder so the weekly routine (`ROUTINE.md`) can run on its own.

## How to interview
- One question per message, in plain words. Wait for the answer before the next one.
- Ask follow-ups when an answer is vague ("anything outdoors" → "hikes, markets, sitting in a park, or all of those?"). Specifics make the list good.
- Don't suggest answers or fill gaps with guesses. If they don't know, write "not sure yet" and move on.
- Write their answers in their own words. Keep their phrases in quotes where they matter.

## The questions
1. **The problem.** What do you keep missing, or wish you did more of? Why do you think you miss it?
2. **Who goes.** Who do you usually go with: on your own, a partner, friends, kids? What does each of them love, and what would they never go to?
3. **Where.** Which city or area are you in? How far will you go for a weeknight, a weekend day, and a day trip? Do you drive, walk or use public transport?
4. **When.** Which days and times are you usually free? Anything that's always off limits (for example weeknights after 20:00)?
5. **Budget.** What's a normal spend for one outing, per person? What's the most you'd pay for something special? How many free things do you want each week?
6. **What you love.** Name places, makers, artists, markets, venues or Instagram accounts you already love. What do they have in common?
7. **Interests.** What kinds of things do you enjoy, and what would you like to try for the first time?
8. **Never suggest.** What should never appear on the list (for example chain places, big crowds, networking events, anything with alcohol at its centre)?
9. **Other needs.** Anything else to plan around: food needs, access, pets, kids' ages, the weather?
10. **Instagram.** Many small events only post on Instagram. Do you want the routine to read Instagram, read only, in a browser where you're signed in? If yes, which account, and may it read your saved posts for taste clues?
11. **The list.** Which day should the list arrive (Monday to Thursday works best, as it covers Friday to the next week), and in the morning or evening? How many items feel right (10 to 15 is the default)?

Then read back a short summary and ask: "Is anything here wrong or missing?" Fix it until they say no.

## Then write the files
1. **taste.md.** Fill in every section from their answers, in their words. Put today's date beside the answers.
2. **sources.md.** Search the web for event listings, ticketing sites, venues, galleries and markets in their area that match their taste. Open each one to check it exists and lists events. Add the Instagram accounts they named, and only check public pages; never follow or like anything. Aim for 10 to 20 sources and show them the list before saving.
3. **ROUTINE.md.** Replace every `<placeholder>` with their answers: `<weekday>`, `<morning or evening>`, `<you>` (their first name), `<whoever you go with>` (or delete " and <whoever you go with>" if they go alone), `<this folder>` (the full path), `<your city>` and `<your Instagram account>`. Leave `<your page URL>` until the first run has published the page. Rewrite the "Why" line from their answer to question 1. Then:
   - If they said no to reading saved posts, delete the "Your own saved posts" line in ROUTINE.md and the "From your saved posts" section in taste.md.
   - If they said no to Instagram, also delete the Instagram line in "Find", drop "and as many Instagram-only finds as are real" and "and at least one Instagram-only" from "Choose the items", and change the headline to "N things you might love".
4. **Try it.** Run `python3 build.py weeks/example-week.json` and open `this-week.html`, so they see what the page looks like.
5. **Schedule it.** Walk them through making a weekly local scheduled task in the Claude desktop app (Code tab, Scheduled, New task, with "Only on this computer" on; if the sidebar says Routines, click that, then New routine, and choose Local), on the day and time from question 11, in this folder, with the prompt "Follow ROUTINE.md". Explain that it only runs while the computer is awake and the app is open. How-to: https://code.claude.com/docs/en/desktop-scheduled-tasks
6. **First run.** Ask them to open the task's page and click Run now, and to choose "always allow" for each permission prompt, so later runs don't stall. After it publishes the page, put the page's link into `<your page URL>` in `ROUTINE.md`.

Finish with one line: when the first list will arrive, and where.
