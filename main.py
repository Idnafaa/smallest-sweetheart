import json, os, re

# A word is a run of letters and digits; a name is a word opening with an
# uppercase letter, other than I. One word per mood: each list's first word.
W = re.compile(r"[^\W_]+")
MOOD = dict(zip("happy sad tired anxious angry excited lonely bored".split(),
                "yay sorry rest breathe vent thrilling company game".split()))


def words(s):
    return W.findall(s)


def names(s):
    out = []
    for w in words(s):
        if w != "I" and w[0].isupper() and w not in out:
            out.append(w)
    return out


def solve(c):
    said = {w.lower() for w in words(c["message"]) if len(w) > 2}
    recall, prev = [], None
    for line in c["history"]:
        if line[:5] == "user:":
            text = line[6:]
            if any(len(w) > 2 and w.lower() in said for w in words(text)):
                for n in names(text):
                    if n not in recall:
                        recall.append(n)
        else:
            prev = line[11:]
    reply = c["name"] + ", " + MOOD[c["mood"]]
    if recall:
        reply += " " + " ".join(recall)
    if prev is not None and \
            " ".join(w.lower() for w in words(reply)) == \
            " ".join(w.lower() for w in words(prev)):
        reply += " truly"
    remember = []
    for n in names(c["message"]):
        if remember and len(remember[-1]) + 1 + len(n) < 101:
            remember[-1] += " " + n
        else:
            remember.append(n)
    return {"reply": reply, "remember": remember}


for f in os.listdir("/input"):
    if f.endswith(".in"):
        case = json.load(open("/input/" + f, "rb"))
        open("/output/" + f[:-3] + ".out", "w").write(
            json.dumps(solve(case)) + "\n")
