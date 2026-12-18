# SPDX-License-Identifier: MIT
"""Your Pillow Texts You at Midnight — one funny line, <=140 chars, ends with a period.

Judge brief, in order: on-subject midnight pillow text; funny first; pillow
stays in character; twist arrives fast and the closing period snaps; fresh,
specific observation over well-worn sleep jokes. Only-a-pillow beats greeting
card. Scored below: Funny / Voice / Timing / Fresh, each out of 5.

Candidates (~15, deliberately avoiding the crowded drool/snore/flip-me field):
 1. "You flipped me for the cold side, so congratulations: now we're both
    awake and I'm warm."                                  3/5/4/2 = 14
    Cold-side flip is the most predictable pillow joke in the field.
 2. "I'm memory foam, so yes, I remember the crying, the drool, and your
    March promise to wash my case."                       5/5/4/4 = 18
    Inherent pun plus a specific broken promise; list slows the last beat.
 3. "Stop rehearsing tomorrow's argument into me. We both know you'll just
    say 'fine' and lose."                                 4/5/4/5 = 18
    Muffled-into-pillow rehearsal is specific; 'lose' is a soft final word.
 4. "Wash my case. I've absorbed two breakups, a fever, and whatever your
    ear did last Tuesday."                                5/5/4/4 = 17
    Gross escalation lands, but laundry nagging is a familiar pillow lane.
 5. "Stop punching me into shape. This is my shape now. We both have to
    live with it."                                        4/5/4/4 = 17
    Fluffing-as-assault is good; relationship phrasing is greeting-card-ish.
 6. "Your other pillow gets the cuddles, I get the drool. I see how this
    marriage works."                                      4/4/4/3 = 15
    Jealous-pillow angle, but drool drags it back to the worn jokes.
 7. "I hear everything you whisper after midnight. One more doomscroll and
    I'm telling the mattress."                            5/4/5/5 = 19
    Blackmail twist, mattress as confidant; snooze/doomscroll logic is loose.
 8. "You set five alarms, then negotiate with each one through my face."
                                                           4/5/5/4 = 18
    Relatable and pillow-faced; alarms are a well-trodden modern complaint.
 9. "Your phone fell face-down on me. I saw the search history. I'm
    choosing silence, for now."                           4/4/4/3 = 15
    Search-history blackmail is a stock joke wearing pillow clothes.
10. "I'm between your knees, holding your whole posture together, and you
    still call the other one 'my pillow'."                4/5/3/5 = 17
    Fresh side-sleeper specificity; sentence runs long before the sting.
11. "One feather escaped and poked your cheek. Consider that my
    resignation letter."                                  4/5/4/5 = 18
    Lovely image, only a feather pillow could send it; laugh is gentle.
12. "I support your head every night and your neck still files complaints
    in the morning."                                      3/5/4/3 = 15
    Support pun is the first pun every entrant reaches for.
13. "Your head gets heavier after midnight. It's not wisdom, it's unsent
    messages."                                            4/4/4/4 = 16
    Wry and tender, but it could sit on a caption for almost anything.
14. "That zipper scratch? Revenge for six months in the same pillowcase."
                                                           4/5/5/4 = 18
    Sharp and specific; revenge framing is slightly generic-villain.
15. "That ear fold was not my fault. Sleep on it and think about what
    you've done."                                        4/5/5/5 = 19
    Defensive pillow, a painful detail only sleepers know, and the idiom
    'sleep on it' is literally an instruction to lie back down on the sender.

Playoff (top four: #2, #7, #8, #15, head to head on funny-first):
- #15 vs #8: alarms are relatable, but the ear fold is the more surprising
  observation and its final beat is a pun that only works from a pillow.
- #15 vs #2: memory foam gets a bigger list-laugh, yet 'wash my case' is a
  nag many entries will share; the ear fold stands alone in the field.
- #15 vs #7: telling the mattress is a strong twist, but any bedmate could
  threaten it. Nobody but the pillow can defensively deny folding your ear
  and then order you to sleep on it — on them. #15 wins on voice + freshness
  at equal total, which the brief rewards after funny.

Revision of the winner: the scolding tail ('think about what you've done')
is a borrowed parent phrase and dilutes the pun, so it is cut. In its place,
one visual beat explaining the fold — landing like a dropped phone — gives
the denial a picture and a second laugh, and leaves 'Sleep on it.' alone as
the final, literal punchline with the period for snap.

Final line (77 characters):
    That ear fold was not my fault. You landed like a dropped phone. Sleep on it.
"""

import os

LINE = (
    "That ear fold was not my fault. "
    "You landed like a dropped phone. Sleep on it."
)


def main() -> None:
    assert isinstance(LINE, str) and LINE.strip(), "line must be non-blank text"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.endswith("."), "line must end with a period"
    assert "\n" not in LINE, "line must be a single line"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local run outside the grader sandbox: mirror the same artifact.
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE)

    print(f"{LINE}  [{len(LINE)} chars -> {out_path}]")


if __name__ == "__main__":
    main()
