# One Line, No Mercy: Roast Your Wi-Fi — make.fun bounty
# u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6
#
# The program writes one line, at most 180 characters, roasting the
# entrant's own Wi-Fi to /output/entry.txt. The gate requires UTF-8 text
# of 1-180 characters, not only white space. The judge (z-ai/glm-5.3-flash)
# compares lines two at a time, weighing, in order:
#   1. roasts the entrant's Wi-Fi and the way it betrays them
#   2. lands the burn: precise, recognisable, sting earned, wince then laugh
#   3. finds the surprise: unexpected angle, fresh comparison, a turn
#   4. sharp to say aloud: fits one breath, rhythm carries the punch
#   5. worth repeating at dinner the next night
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter line. The output is byte-identical on every run.
#
# Revision notes (second pass, on the winning line #1):
# The first draft said "shows full bars the way a resume claims" — "shows"
# was a weak verb next to the resume's "claims", and the parallel was
# half-built. The revision changes "shows" to "claims" so the Wi-Fi and the
# resume commit the same sin in the same word: both claim a credential
# nobody verified. Nothing else changed: the three-beat pile-up
# ("confident, unverified, and collapsing...") already lands the punch,
# and the core comparison — full bars as a padded resume — is untouched.
# Criterion 4 (say-aloud sharpness) rises 8 -> 9; the revised line scores 46.

CANDIDATES = [
    # score: subject 10, burn 9, surprise 9, aloud 9, repeatable 9 = 46
    # Full bars are the brief's own image; the resume metaphor makes the
    # lie specific and earned, and the "claims ... claims" echo is the turn
    # a seasoned reader does not see coming. Revised second pass (see above).
    ("My Wi-Fi claims full bars the way a résumé claims 'fluent in Excel' "
     "— confident, unverified, and collapsing the second anyone checks.", 46),
    # score: subject 9, burn 9, surprise 9, aloud 8, repeatable 9 = 44
    # Paying to be cheated on by a router you do not own: strong sting, but
    # the sentence runs a beat long and the cheating frame is familiar.
    ("My neighbour's Wi-Fi reaches my bedroom better than mine does — I'm "
     "paying monthly to be cheated on by a router I don't even own.", 44),
    # score: subject 9, burn 9, surprise 8, aloud 8, repeatable 9 = 43
    # A frozen face read as deep emotion is a precise, recognisable burn;
    # the kicker ("I'm buffering") is the line people repeat.
    ("My Wi-Fi freezes my face mid-sentence on every call, so my colleagues "
     "think I'm always deeply moved. I'm not. I'm buffering.", 43),
    # score: subject 10, burn 8, surprise 7, aloud 9, repeatable 8 = 42
    # "Connected, no internet" is the most quoted Wi-Fi sentence there is;
    # the twist on the first word is neat, but the setup is everybody's.
    ("My phone says 'Connected, no internet' — the most honest sentence my "
     "Wi-Fi ever produced, and it's still lying about the first word.", 42),
    # score: subject 9, burn 8, surprise 8, aloud 9, repeatable 8 = 42
    # The landlord frame is sharp and sayable; the sting is real, though the
    # "takes the money, fixes nothing" shape is a familiar complaint.
    ("My router is a landlord: takes the rent every month, fixes nothing, "
     "and blames the walls when the signal dies.", 42),
    # score: subject 9, burn 8, surprise 8, aloud 8, repeatable 8 = 41
    # The microwave custody arrangement is a fresh domestic image, but the
    # burn itself is gentler than the top lines — no real wince.
    ("My Wi-Fi dies every time the microwave runs, so dinner and Netflix "
     "now have a custody arrangement and I'm the kid in the middle.", 41),
    # score: subject 10, burn 8, surprise 7, aloud 8, repeatable 8 = 41
    # The one-corner router is straight from the brief; the toilet pairing
    # is funny, but the line states the joke instead of turning it.
    ("My Wi-Fi only works in the bathroom now, so my best ideas and my "
     "worst connection both live next to the toilet.", 41),
    # score: subject 8, burn 7, surprise 8, aloud 9, repeatable 7 = 39
    # Short and sayable, and the Morse-code image is fresh; but blinking
    # lights are a weak betrayal — no dropout, no lie, no sting.
    ("My router blinks all night like it's sending Morse code for help, "
     "and honestly, same.", 39),
    # score: subject 9, burn 8, surprise 6, aloud 9, repeatable 7 = 39
    # Punchy and true, but "scam with good branding" is a line that could
    # roast anything; the surprise is spent on the first clause.
    ("I pay for gigabit and get dial-up with confidence — my Wi-Fi is a "
     "scam with good branding.", 39),
    # score: subject 9, burn 8, surprise 6, aloud 8, repeatable 7 = 38
    # The ex metaphor is the most worn router joke there is; a seasoned
    # booker has heard this one twice, which the judge brief says outright.
    ("My Wi-Fi is my worst ex: shows up strong, vanishes mid-sentence, "
     "and comes crawling back at 3 a.m. like nothing happened.", 38),
    # score: subject 8, burn 7, surprise 7, aloud 8, repeatable 7 = 37
    # "Forget this network" as abandonment issues is a decent turn, but the
    # complaint is about the user, not the Wi-Fi's betrayal.
    ("I've clicked 'forget this network' so many times my Wi-Fi should "
     "have abandonment issues by now.", 37),
    # score: subject 8, burn 7, surprise 7, aloud 8, repeatable 7 = 37
    # Restarting the router is universal, and the therapy punch is fine;
    # but the line roasts the ritual, not the network, and the sting is soft.
    ("I restart my router more often than I restart my life, and frankly "
     "the router is the one that needs therapy.", 37),
]


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 180, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "entry.txt differs from the chosen line"
    assert 1 <= len(written) <= 180, "entry.txt outside the gate"
    assert written.strip(), "entry.txt is blank"
    assert "\n" not in written, "entry.txt must be one line"
    print(line)


if __name__ == "__main__":
    main()
