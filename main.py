# SPDX-License-Identifier: MIT
"""Your Pillow Texts You at Midnight -- make.fun entry (redo build).

Gate (fresh kit RULES.txt): write UTF-8 text of 1 to 140 characters,
not only white space, to /output/entry.txt. The brief adds: one short
funny line, the midnight text from the thing you sleep on, ending
with a period.

Judge brief, in order: (1) it really is a pillow's midnight text,
(2) funny decides first, (3) the pillow stays in character,
(4) twist arrives quickly and the closing period snaps, (5) fresh,
specific observation over well-worn sleep jokes. A line that would
work on a greeting card counts less than one only a pillow could
send. Length for its own sake does not count.

Design choices that follow:
- Avoid the crowded field: cold-side flips, drool, snoring, "flip
  me", memory-foam puns, counting sheep. Criterion 5 punishes them
  and most entrants will bring one.
- Only-a-pillow details do the comic work: the ear fold, the head
  dent, the case seam, being punched into shape, hearing muffled
  rehearsals. The pillow complains like a roommate with receipts.
- Deadpan texting voice: short sentences, no exclamation, the last
  short sentence is the snap the closing period lands on.
- Specificity over generality: a named mishap (ear fold, dropped
  phone) reads like a real 12 a.m. grievance; "you sleep weird"
  reads like a written joke.

Candidates drafted and scored (Funny / Pillow voice / Timing /
Freshness, each /5, total /20):

 1. "You flipped me for the cold side. Congratulations, now we are
    both warm and awake." 3/4/4/2 = 13 -- the most predictable
    pillow joke in the field; freshness sinks it.
 2. "I am memory foam. I remember the crying, the drool, and the
    March promise to wash my case." 4/5/3/3 = 15 -- inherent pun,
    but the list slows the last beat.
 3. "Stop rehearsing tomorrow's argument into me. You will say
    'fine' and lose, like always." 4/5/4/5 = 18 -- muffled-into-
    pillow rehearsal is specific; "lose" is a soft final word.
 4. "Wash my case. It has absorbed two breakups, a fever, and
    whatever your ear did Tuesday." 4/5/4/4 = 17 -- gross
    escalation lands; laundry nagging is a familiar lane.
 5. "Stop punching me into shape. This is my shape now. We both
    live with it." 4/4/4/4 = 16 -- fluffing-as-assault is good;
    the phrasing drifts greeting-card.
 6. "The other pillow gets cuddles. I get the drool side. I see
    how this marriage works." 3/4/4/3 = 14 -- jealous-pillow
    angle, but drool drags it back to worn jokes.
 7. "I hear everything you whisper after midnight. One more
    doomscroll and I tell the mattress." 5/4/5/5 = 19 -- blackmail
    twist, mattress as confidant; doomscroll logic is loose.
 8. "Your head dent is permanent now. I have a you-shaped crater
    and zero complaints department." 3/5/3/4 = 15 -- vivid image,
    second clause explains instead of snapping.
 9. "You drooled through the case again. I am not a sponge with
    feelings, but here we are." 3/4/4/3 = 14 -- self-aware, but
    drool again; "here we are" is a borrowed shrug.
10. "The seam tag has been in your ear for an hour. I tried to
    warn you. I am a pillow." 4/5/4/5 = 18 -- tag-in-ear is a
    fresh specific; the helpless shrug is charming, not sharp.
11. "You turned me sideways at 2 a.m. like a steering wheel. We
    are not driving anywhere." 4/4/5/4 = 17 -- strong visual,
    clean snap; sideways-pillow premise needs a beat to picture.
12. "Snore into the other pillow tonight. I have heard the remix
    and it has no chorus." 3/4/4/3 = 14 -- snoring is worn ground
    and the music metaphor wanders off-pillow.
13. "You stole me from your own side of the bed. Bold. The
    mattress saw everything." 4/4/5/4 = 17 -- theft framing plus
    witness tag; works for a blanket too, so voice is thinner.
14. "I held your head through the breakup playlist. Four hours.
    The least you can do is fluff me." 4/5/3/4 = 16 -- warm and
    specific; tenderness outruns the laugh.
15. "That ear fold was not my fault. You landed like a dropped
    phone. Sleep on it." 5/5/5/5 = 20 -- denial, simile, then a
    literal idiom as the final beat. Every word is pillow-only.

Playoff (top four, judged in the brief's order):
- 15 vs 7 (mattress blackmail): both fresh and in character; 15's
  grievance is physical and instant, while 7 asks how a pillow
  watches a doomscroll. 15 wins on criteria 1 and 4.
- 15 vs 3 (argument rehearsal): 3 is the most human line, 15 the
  funniest; funny decides first, and "dropped phone" is a bigger
  laugh than the soft "lose". 15 wins on 2 and 4.
- 15 vs 10 (seam tag): 10 is fresher in premise, 15 sharper in
  execution, and its last three words do double duty. 15 wins on
  2 and 4, holds on 3 and 5.
- Runner-up kept in reserve: 7, if 15 ever read as scolding. It
  does not: the pillow is defensive, not angry, and "Sleep on it"
  is advice only a pillow can give literally.

Revision pass on 15:
- "Sorry about your ear" -> "That ear fold was not my fault":
  denial is funnier than apology and puts the pillow in character
  from word one -- a defendant, not a comfort object.
- "You fell on me hard" -> "You landed like a dropped phone": the
  simile is specific, visual, and modern; everyone has heard that
  thud, and it explains the ear fold without stating it.
- Dropped a trailing "Goodnight" tag: it softened the snap.
  "Sleep on it." alone is the idiom made literal, and the closing
  period is the punchline's full stop in both senses.
- Kept it at 77 characters: well inside the 140 gate, three short
  sentences a pillow could actually text at midnight.

Final line (77 characters, ends with a period, no trailing newline):
That ear fold was not my fault. You landed like a dropped phone. Sleep on it.
"""

import os

LINE = (
    "That ear fold was not my fault. "
    "You landed like a dropped phone. "
    "Sleep on it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be only white space"
    assert LINE == LINE.strip(), "no leading/trailing white space"
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 140, f"gate: 1-140 chars, got {len(LINE)}"
    assert LINE.endswith("."), "brief: line ends with a period"
    LINE.encode("utf-8")  # gate: must be UTF-8 text
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
