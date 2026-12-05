#!/usr/bin/env python3
# roast-your-wifi: one line, no mercy.
# Bounty u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6 on make.fun.
# The entry is one line, at most 180 characters, roasting the entrant's own
# Wi-Fi and the way it keeps betraying them. A pairwise judge
# (z-ai/glm-5.3-flash) weighs, in order: the roast lands on the entrant's
# Wi-Fi and its betrayals; the burn is precise, recognisable, earned, and
# makes you wince before you laugh; the angle surprises, with a fresh
# comparison or a turn; the line is sharp said aloud, fitting one breath;
# and it is worth repeating at dinner the next night.
# Twelve hand-written drafts follow, each marked 0-10 on those five
# measures, in the judge's order, and the marks are totalled. The draft
# with the highest total wins; when totals tie, the shorter draft wins, so
# the choice is fully deterministic and the output never varies.
# Second pass, on draft 1: the first version read "shows full bars the way
# a résumé claims". "Shows" sat weakly beside the résumé's "claims", so
# the parallel was only half built. The revision swaps in "claims" so the
# Wi-Fi and the résumé commit the same offence in the same word — both
# assert a credential nobody checked. Nothing else moved: the three-beat
# pile-up ("confident, unverified, and collapsing...") already carries the
# punch, and the comparison itself — full bars as a padded résumé — is
# untouched. Say-aloud sharpness goes 8 to 9; the revised draft totals 46.
# Only the standard library is used here. No network, no shelling out,
# no eval, no exec, no reading anything from the environment.
from pathlib import Path
GATE_MAX = 180
OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"
DRAFTS = [
    # Marks 10/9/9/9/9. Full bars is the brief's own image; the résumé
    # comparison pins the lie down, and the repeated "claims" is the turn.
    {"text": "My Wi-Fi claims full bars the way a résumé claims "
             "'fluent in Excel' — confident, unverified, and collapsing "
             "the second anyone checks.", "marks": (10, 9, 9, 9, 9)},
    # Marks 9/9/9/8/9. Paying to be cheated on by a router you do not own
    # is a strong sting, but the sentence runs a beat long.
    {"text": "My neighbour's Wi-Fi reaches my bedroom better than mine "
             "does — I'm paying monthly to be cheated on by a router I don't even own.",
     "marks": (9, 9, 9, 8, 9)},
    # Marks 9/9/8/8/9. A frozen face read as deep emotion is precise, and
    # the kicker ("I'm buffering") is the part people repeat aloud.
    {"text": "My Wi-Fi freezes my face mid-sentence on every call, "
             "so my colleagues think I'm always deeply moved. I'm not. I'm buffering.",
     "marks": (9, 9, 8, 8, 9)},
    # Marks 10/8/7/9/8. "Connected, no internet" is the most quoted Wi-Fi
    # sentence there is; the twist on the first word is neat, but familiar.
    {"text": "My phone says 'Connected, no internet' — the most honest "
             "sentence my Wi-Fi ever produced, and it's still lying about the first word.",
     "marks": (10, 8, 7, 9, 8)},
    # Marks 9/8/8/9/8. The landlord frame is sharp and sayable; the sting
    # is real, though "takes the money, fixes nothing" is a familiar shape.
    {"text": "My router is a landlord: takes the rent every month, "
             "fixes nothing, and blames the walls when the signal dies.",
     "marks": (9, 8, 8, 9, 8)},
    # Marks 9/8/8/8/8. The microwave custody arrangement is a fresh
    # domestic image, but the burn itself is gentle — no real wince.
    {"text": "My Wi-Fi dies every time the microwave runs, so dinner "
             "and Netflix now have a custody arrangement and I'm the kid in the middle.",
     "marks": (9, 8, 8, 8, 8)},
    # Marks 10/8/7/8/8. The one-corner router is straight from the brief;
    # the toilet pairing is funny, but the line states the joke.
    {"text": "My Wi-Fi only works in the bathroom now, so my best ideas "
             "and my worst connection both live next to the toilet.",
     "marks": (10, 8, 7, 8, 8)},
    # Marks 8/7/8/9/7. Short and sayable, and the Morse-code image is
    # fresh; but blinking lights are a weak betrayal — no dropout, no lie.
    {"text": "My router blinks all night like it's sending Morse code "
             "for help, and honestly, same.",
     "marks": (8, 7, 8, 9, 7)},
    # Marks 9/8/6/9/7. Punchy and true, but "scam with good branding" is
    # a line that could roast anything; the surprise is spent early.
    {"text": "I pay for gigabit and get dial-up with confidence — "
             "my Wi-Fi is a scam with good branding.",
     "marks": (9, 8, 6, 9, 7)},
    # Marks 9/8/6/8/7. The ex metaphor is the most worn router joke there
    # is; a seasoned booker has heard this one twice already.
    {"text": "My Wi-Fi is my worst ex: shows up strong, vanishes "
             "mid-sentence, and comes crawling back at 3 a.m. like nothing happened.",
     "marks": (9, 8, 6, 8, 7)},
    # Marks 8/7/7/8/7. "Forget this network" as abandonment issues is a
    # decent turn, but the complaint is about the user, not the betrayal.
    {"text": "I've clicked 'forget this network' so many times my Wi-Fi "
             "should have abandonment issues by now.",
     "marks": (8, 7, 7, 8, 7)},
    # Marks 8/7/7/8/7. Restarting the router is universal, and the therapy
    # punch is fine; but the line roasts the ritual, not the network.
    {"text": "I restart my router more often than I restart my life, "
             "and frankly the router is the one that needs therapy.",
     "marks": (8, 7, 7, 8, 7)}]
def total_of(draft):
    return sum(draft["marks"])
def choose(drafts):
    winner = drafts[0]
    for draft in drafts[1:]:
        if (total_of(draft), -len(draft["text"])) > (total_of(winner), -len(winner["text"])):
            winner = draft
    return winner["text"]
def check_line(line):
    problems = []
    if not line.strip():
        problems.append("the line is blank")
    if "\n" in line or "\r" in line:
        problems.append("the line must stay on one line")
    if len(line) > GATE_MAX:
        problems.append(f"the line runs {len(line)} characters, over the {GATE_MAX} gate")
    if problems:
        raise ValueError("; ".join(problems))
def run():
    for draft in DRAFTS:
        check_line(draft["text"])
    picked = choose(DRAFTS)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(picked, encoding="utf-8")
    raw = OUT_FILE.read_bytes()
    if raw != picked.encode("utf-8"):
        raise SystemExit("entry.txt bytes differ from the chosen line")
    if raw.endswith(b"\n"):
        raise SystemExit("entry.txt must not end with a newline")
    back = raw.decode("utf-8")
    check_line(back)
    print(picked)
    return 0
if __name__ == "__main__":  # run as a script
    raise SystemExit(run())
