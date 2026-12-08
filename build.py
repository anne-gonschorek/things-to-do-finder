"""Builds the weekly things-to-do page (a timeline by day) from weeks/<date>.json.

Usage: python3 build.py weeks/YYYY-MM-DD.json  ->  writes this-week.html (the published page)
The JSON: {"week_of": "<date>", "covers": "Fri <date> to Thu <date>", "intro": "...", "notes": ["..."],
           "groups": [{"day": "Fri <date>", "items": [ITEM, ...]}, ...]}
"picks": [3 item ids, marked "start here" in the timeline],
ITEM: {"id", "title", "when" (short: "Sun 16:00"), "where" (short), "price" (short: "$20", "free", "price tbc"), "free": bool, "who": "both"|"just you",
       "why" (one sentence with the detail and why it suits you), "source": "the gallery's Instagram", "url", "instagram_only": bool, "check": "" or a warning,
       "pic": one of PICS, true to the item}
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICS = {"walk", "art", "film", "clay", "trip", "home", "music", "sea", "food", "market", "stage", "book", "records", "games", "umbrella", "camera", "bar", "lawn", "sauna", "lights", "street", "reader", "mic"}


def esc(s):
    return html.escape(str(s or ""), quote=True)


def item(i, pick=False):
    chips = []
    chips.append('<span class="chip free">%s</span>' % esc(i.get("price") or "free") if i.get("free") else '<span class="chip">%s</span>' % esc(i["price"]))
    if pick:
        chips.insert(0, '<span class="chip start">start here</span>')
    if i.get("who") == "just you":
        chips.append('<span class="chip solo">just you</span>')
    if i.get("instagram_only"):
        chips.append('<span class="chip ig"><svg aria-hidden="true"><use href="#sprite"/></svg>only on Instagram</span>')
    pic = i.get("pic") if i.get("pic") in PICS else "walk"
    check = '<span class="check">%s</span>' % esc(i["check"]) if i.get("check") else ""
    cls = "item"
    return f'''<article class="{cls}" id="{esc(i["id"])}">
  <span class="pic" aria-hidden="true"><svg viewBox="0 0 160 100" preserveAspectRatio="xMidYMid slice"><use href="#s-{pic}"/></svg></span>
  <div class="txt">
    <h3 class="t">{esc(i["title"])}</h3>
    <span class="m">{esc(i["when"])} · {esc(i["where"])}</span>
    <div class="chips">{"".join(chips)}</div>
    <span class="why">{esc(i["why"])}</span>
    {check}
    <span class="src">Found via <a href="{esc(i["url"])}" target="_blank" rel="noopener">{esc(i["source"].replace(" on Instagram", ""))}&nbsp;↗</a></span>
    <label class="went"><input type="checkbox" id="went-{esc(i["id"])}" data-id="{esc(i["id"])}" data-title="{esc(i["title"])}" disabled> We went</label>
  </div>
</article>'''


def main(path):
    week = json.load(open(path, encoding="utf-8"))
    count = sum(len(g["items"]) for g in week["groups"])
    by_id = {i["id"]: i for g in week["groups"] for i in g["items"]}
    picks = set(week.get("picks", []))
    groups = "\n".join(
        '<section class="day"><h2 class="d">%s</h2>%s</section>' % (esc(g["day"]), "\n".join(item(i, i["id"] in picks) for i in g["items"]))
        for g in week["groups"])
    notes = "".join("<li>%s</li>" % esc(n) for n in week.get("notes", []))
    page = open(os.path.join(HERE, "page-template.html"), encoding="utf-8").read()
    page = (page.replace("{{WEEK_OF}}", esc(week["week_of"])).replace("{{COVERS}}", esc(week["covers"]))
            .replace("{{COUNT}}", str(count)).replace("{{HEADLINE}}", esc(week.get("headline") or "%d things you might love" % count)).replace("{{INTRO}}", re.sub(r"\[([^\]]+)\]\(#([\w-]+)\)", r'<a href="#\2">\1</a>', esc(week["intro"])))
            .replace("{{GROUPS}}", groups).replace("{{NOTES}}", notes)
            .replace("{{WEEK_KEY}}", esc(os.path.basename(path)[:10])))
    open(os.path.join(HERE, "this-week.html"), "w", encoding="utf-8").write(page)
    print("this-week.html: %d items" % count)


if __name__ == "__main__":
    main(sys.argv[1])
