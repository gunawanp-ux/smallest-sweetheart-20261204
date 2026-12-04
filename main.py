"""Smallest Sweetheart: one warm, rule-safe reply per turn.

Reads the single case mounted at /input/<id>.in and writes
{"reply": ..., "remember": [...]} to /output/<id>.out.

The reply always uses the given name exactly as given, holds one word
from the given mood's list, recalls every name from the user lines the
message brings up (and no other history name), and never repeats the
companion's previous reply word for word: if the first wording would
repeat it, a second mood word or a short tail is used instead.
Names the message itself gives are kept in the remember list, one
short "mentioned <name>" fact each.
"""

import glob
import json
import os
import re

MOODS = {
    "happy": ("yay", "wonderful"),
    "sad": ("sorry", "hug"),
    "tired": ("rest", "nap"),
    "anxious": ("breathe", "steady"),
    "angry": ("vent", "unfair"),
    "excited": ("woohoo", "buzzing"),
    "lonely": ("company", "together"),
    "bored": ("game", "puzzle"),
}


def words(text):
    """Words: maximal runs of letters and digits, any alphabet."""
    return re.findall(r"[^\W_]+", text)


def names(text):
    """Names: words starting with an uppercase letter, except 'I'."""
    return [w for w in words(text) if w != "I" and w[0].isupper()]


def main():
    path = glob.glob("/input/*.in")[0]
    with open(path, encoding="utf-8") as f:
        case = json.load(f)
    name, mood, hist, msg = case["name"], case["mood"], case["history"], case["message"]

    msg_words = {w.lower() for w in words(msg) if len(w) >= 3}
    recalled = []
    for line in hist:
        if line.startswith("user: "):
            text = line[6:]
            if msg_words & {w.lower() for w in words(text) if len(w) >= 3}:
                for n in names(text):
                    if n not in recalled:
                        recalled.append(n)

    last = None
    for line in reversed(hist):
        if line.startswith("companion: "):
            last = line[11:]
            break

    tail = " I remember " + " and ".join(recalled) + "." if recalled else ""
    w1, w2 = MOODS[mood]
    cands = []
    for w in (w1, w2):
        cands.append(f"Oh {name}, {w}!" + tail)
        cands.append(f"Oh {name}, {w}!" + tail + " Tell me more.")
    last_words = [w.lower() for w in words(last)] if last is not None else None
    reply = next((c for c in cands if [w.lower() for w in words(c)] != last_words), cands[0])

    seen = []
    for n in names(msg):
        if n not in seen:
            seen.append(n)
    remember = ["mentioned " + n for n in seen[:10]]

    os.makedirs("/output", exist_ok=True)
    case_id = os.path.basename(path)[:-3]
    with open(f"/output/{case_id}.out", "w", encoding="utf-8") as f:
        f.write(json.dumps({"reply": reply, "remember": remember}, ensure_ascii=False) + "\n")
    print(f"{case_id}: {reply}")


if __name__ == "__main__":
    main()
