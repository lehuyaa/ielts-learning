"""Build the B1 vocabulary import file and seed structure (Task D26).

Same source format and pipeline as content/a2-vocabulary/build_a2.py. Words
that are already in the A1 or A2 list are rejected, so every B1 word is new.

Usage: python3 -I build_b1.py <src_dir> <cmudict> <a1_import.xlsx> <a2_import.xlsx> <out_dir>
"""
import glob
import json
import os
import re
import sys

src_dir, cmu_path, a1_path, a2_path, out_dir = sys.argv[1:6]
MAX_PER_LESSON = 16
MAX_EXAMPLE_WORDS = 20  # B1 sentence limit (foundation-spec §2.6)
PREFIX = "b1-"

ARPA = {
    "AA": "ɑː", "AE": "æ", "AW": "aʊ", "AY": "aɪ", "EH": "e", "EY": "eɪ",
    "IH": "ɪ", "IY": "iː", "OW": "oʊ", "OY": "ɔɪ", "UH": "ʊ", "UW": "uː", "AO": "ɔː",
    "B": "b", "CH": "tʃ", "D": "d", "DH": "ð", "F": "f", "G": "ɡ", "HH": "h",
    "JH": "dʒ", "K": "k", "L": "l", "M": "m", "N": "n", "NG": "ŋ", "P": "p",
    "R": "r", "S": "s", "SH": "ʃ", "T": "t", "TH": "θ", "V": "v", "W": "w",
    "Y": "j", "Z": "z", "ZH": "ʒ",
}
VOWELS = {"AA", "AE", "AH", "AO", "AW", "AY", "EH", "ER", "EY", "IH", "IY", "OW", "OY", "UH", "UW"}

# Manual pronunciations (CMU keys) for heteronyms, abbreviations and missing words.
OVERRIDE_ARPA = {
    "live": "L IH1 V", "read": "R IY1 D", "close": "K L OW1 Z", "wind": "W IH1 N D",
    "use": "Y UW1 Z", "mr.": "M IH1 S T ER0", "mrs.": "M IH1 S IH0 Z", "a.m.": "EY1 EH1 M",
    "p.m.": "P IY1 EH1 M", "tv": "T IY1 V IY1", "t-shirt": "T IY1 SH ER2 T",
    "a": "AH0", "the": "DH AH0", "an": "AE1 N", "lead": "L IY1 D",
    "salesperson": "S EY1 L Z P ER2 S AH0 N", "motorbike": "M OW1 T ER0 B AY2 K",
    "chopsticks": "CH AA1 P S T IH0 K S", "badminton": "B AE1 D M IH2 N T AH0 N",
    "website": "W EH1 B S AY2 T", "online": "AA1 N L AY2 N", "email": "IY1 M EY2 L",
    "internet": "IH1 N T ER0 N EH2 T", "laptop": "L AE1 P T AA2 P",
    "hometown": "HH OW1 M T AW1 N", "yogurt": "Y OW1 G ER0 T", "o'clock": "AH0 K L AA1 K",
    "password": "P AE1 S W ER2 D", "volleyball": "V AA1 L IY0 B AO2 L",
    "colleague": "K AA1 L IY0 G", "developer": "D IH0 V EH1 L AH0 P ER0",
    # B1 additions
    "fiancé": "F IY2 AA0 N S EY1", "duvet": "D UW0 V EY1", "hairdryer": "HH EH1 R D R AY2 ER0",
    "shopaholic": "SH AA2 P AH0 HH AA1 L IH0 K", "cashpoint": "K AE1 SH P OY2 N T",
    "stomachache": "S T AH1 M AH0 K EY2 K", "gp": "JH IY1 P IY1", "smoothie": "S M UW1 DH IY0",
    "postgraduate": "P OW2 S T G R AE1 JH UW0 AH0 T", "phrasal": "F R EY1 Z AH0 L",
    "uncountable": "AH0 N K AW1 N T AH0 B AH0 L", "living?": "L IH1 V IH0 NG",
    "résumé": "R EH1 Z AH0 M EY2", "on?": "AA1 N", "homestay": "HH OW1 M S T EY2",
    "touristy": "T UH1 R IH0 S T IY0", "b&b": "B IY1 AH0 N B IY1",
    "influencer": "IH1 N F L UW0 AH0 N S ER0", "answerphone": "AE1 N S ER0 F OW2 N",
    "calling?": "K AO1 L IH0 NG", "webcam": "W EH1 B K AE2 M", "emoji": "IH0 M OW1 JH IY0",
    "qr": "K Y UW1 AA1 R", "cyberbullying": "S AY1 B ER0 B UH2 L IY0 IH0 NG",
    "faqs": "EH1 F EY1 K Y UW1 Z", "heatwave": "HH IY1 T W EY2 V",
    # A2 additions
    "toothache": "T UW1 TH EY2 K", "hard-working": "HH AA1 R D W ER1 K IH0 NG", "one-way": "W AH1 N W EY1", "flatmate": "F L AE1 T M EY2 T", "headteacher": "HH EH1 D T IY2 CH ER0",
    "lead": "L IY1 D", "tear": "T EH1 R", "wound": "W UW1 N D", "present": "P R EH1 Z AH0 N T",
    "record": "R EH1 K ER0 D", "minute": "M IH1 N AH0 T", "object": "AA1 B JH EH0 K T",
}

cmu = {}
with open(cmu_path, encoding="utf-8") as fh:
    for line in fh:
        parts = line.split("#")[0].strip().split()
        if not parts:
            continue
        key = parts[0].lower()
        if "(" in key:
            continue
        cmu.setdefault(key, " ".join(parts[1:]))


def to_ipa(arpa: str) -> str:
    phones = arpa.split()
    out = []
    n_vowels = sum(1 for p in phones if re.sub(r"\d", "", p) in VOWELS)
    primary = [k for k, p in enumerate(phones) if p.endswith("1")]
    last_primary = primary[-1] if primary else -1
    for i, ph in enumerate(phones):
        base = re.sub(r"\d", "", ph)
        stress = ph[-1] if ph[-1].isdigit() else ""
        if base in VOWELS:
            if base == "ER":
                sym = "ɜːr" if stress in "12" else "ər"
            elif base == "AH":
                sym = "ʌ" if stress in "12" else "ə"
            elif base == "IY" and stress == "0":
                sym = "i"
            else:
                sym = ARPA[base]
            # only primary stress is marked; secondary stress is noise for beginners
            if n_vowels > 1 and i == last_primary:
                mark = "ˈ"
                # place the mark before the consonant that starts this syllable
                j = len(out)
                if i > 0 and re.sub(r"\d", "", phones[i - 1]) not in VOWELS:
                    j -= 1
                    # keep common two-consonant onsets together (st, pl, tr, ...)
                    if i > 1 and re.sub(r"\d", "", phones[i - 2]) not in VOWELS and \
                            (phones[i - 2] in ("S",) or phones[i - 1] in ("L", "R", "W", "Y")):
                        j -= 1
                out.insert(j, mark)
            out.append(sym)
        else:
            out.append(ARPA[base])
    return "".join(out)


def ipa_for(word: str):
    tokens = word.lower().split()
    parts = []
    for tok in tokens:
        arpa = OVERRIDE_ARPA.get(tok) or cmu.get(tok) or cmu.get(tok.strip(".'"))
        if not arpa and "-" in tok:
            # hyphenated compounds: transcribe each part, keep the hyphen out
            pieces = [OVERRIDE_ARPA.get(p) or cmu.get(p) for p in tok.split("-")]
            if all(pieces):
                parts.append("".join(to_ipa(p) for p in pieces))
                continue
        if not arpa:
            return None
        parts.append(to_ipa(arpa))
    return "/" + " ".join(parts) + "/"


def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


IRREGULAR = {
    "oversleep": "overslept", "expenses": "expense",
    "break": "broke broken", "build": "built", "catch": "caught", "choose": "chose chosen",
    "fall": "fell fallen", "feel": "felt", "fight": "fought", "forget": "forgot forgotten",
    "grow": "grew grown", "hide": "hid hidden", "hurt": "hurt", "keep": "kept", "lend": "lent",
    "mean": "meant", "leave": "left", "ring": "rang rung", "send": "sent", "shake": "shook shaken",
    "shine": "shone", "shoot": "shot", "spend": "spent", "steal": "stole stolen",
    "throw": "threw thrown", "understand": "understood", "wake": "woke woken", "win": "won",
    "grow up": "grew up grown up", "get married": "got married", "bring": "brought",
    "lose": "lost", "pay": "paid", "sell": "sold", "teach": "taught", "hold": "held",
    "lie": "lay lain lying", "lay": "laid", "bite": "bit bitten", "blow": "blew blown",
    "dig": "dug", "feed": "fed", "hang": "hung", "light": "lit", "burn": "burnt burned",
    "set": "set", "spread": "spread", "stick": "stuck", "swing": "swung", "tear": "tore torn",
    "freeze": "froze frozen", "bend": "bent", "deal": "dealt", "lead": "led", "seek": "sought",
    "beat": "beat beaten", "forgive": "forgave forgiven", "hang out": "hung out",
    "find out": "found out", "take off": "took off", "pick up": "picked up",
    "give up": "gave up given up", "get on": "got on", "get off": "got off",
    "set off": "set off", "come back": "came back", "run out of": "ran out of",
    "make up": "made up", "go out": "went out", "get up": "got up", "put on": "put on",
    "take part": "took part", "fall over": "fell over", "break down": "broke down",
    "sink": "sank sunk", "sweep": "swept", "rise": "rose risen", "leave school": "left school",
    "fall in love": "fell in love", "withdraw": "withdrew withdrawn", "throw up": "threw up", "break up": "broke up broken up",
}


def example_has(word: str, example: str) -> bool:
    """Whether the example uses the word (allowing simple inflections)."""
    text = " " + re.sub(r"[^a-z' ]+", " ", example.lower()) + " "
    head = word.lower()
    forms = {head} | set(IRREGULAR.get(head, "").split())
    first = head.split()[0]
    stems = {first, first.rstrip("e"), re.sub(r"y$", "i", first)}
    if re.sub(r"[^a-z' ]+", " ", head).strip() in text:
        return True
    for form in forms:
        if form and f" {form} " in text:
            return True
    words = re.sub(r"[^a-z' ]+", " ", head).split()
    if len(words) > 1:
        # a phrase with an inflected first verb (took part in, had a chat):
        # the rest of the phrase must be there
        tail = [w for w in words[1:] if w not in ("someone", "your", "a", "an", "the")]
        if tail and all(f" {w} " in text for w in tail):
            return True
    for stem in stems:
        if len(stem) >= 3 and re.search(rf"\b{re.escape(stem)}[a-z]{{0,4}}\b", text):
            return True
    return False


def a1_words(path):
    from openpyxl import load_workbook
    sheet = load_workbook(path, read_only=True).active
    rows = sheet.iter_rows(values_only=True)
    header = [str(h) for h in next(rows)]
    column = header.index("word")
    return {str(row[column]).strip().lower() for row in rows if row[column]}


A1 = a1_words(a1_path) | a1_words(a2_path)  # earlier levels

topics, rows, problems = [], [], []
seen = {}
for path in sorted(glob.glob(os.path.join(src_dir, "*.txt"))):
    topic = lesson = None
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("## "):
            slug, title, desc, icon, color = [x.strip() for x in line[3:].split("|")]
            topic = {"slug": slug, "title": title, "description": desc, "icon": icon,
                     "color": color, "lessons": []}
            topics.append(topic)
            continue
        if line.startswith("### "):
            lesson = {"title": line[4:].strip(), "words": []}
            topic["lessons"].append(lesson)
            continue
        cols = line.split("|")
        if len(cols) != 6:
            problems.append(f"bad columns: {line}")
            continue
        word, pos, vi, en, ex, ex_vi = [c.strip() for c in cols]
        if word.lower() in A1:
            problems.append(f"already in A1/A2: {word} ({os.path.basename(path)})")
            continue
        key = (word.lower(), pos)
        if key in seen:
            problems.append(f"duplicate: {word} ({pos})")
            continue
        same_word = [k for k in seen if k[0] == word.lower()]
        slug = PREFIX + slugify(word) + (f"-{slugify(pos)}" if same_word else "")
        if slug in seen.values():  # "follow up" and "follow-up" share a slug
            slug += f"-{slugify(pos)}"
        seen[key] = slug
        ipa = ipa_for(word)
        if not ipa:
            problems.append(f"no IPA: {word}")
        if not example_has(word, ex):
            problems.append(f"example may not contain word: {word} -> {ex}")
        if len(ex.split()) > MAX_EXAMPLE_WORDS:
            problems.append(f"example longer than {MAX_EXAMPLE_WORDS} words: {ex}")
        lesson["words"].append({"word": word, "slug": slug, "pos": pos, "vi": vi, "en": en,
                                "ex": ex, "exVi": ex_vi, "ipa": ipa or ""})

EMOJI = {
    "b1-people-and-relationships": "🤝", "b1-daily-life-and-home": "🏡", "b1-money-and-shopping": "💳",
    "b1-health-and-the-body": "🩺", "b1-food-and-eating-out": "🍽️", "b1-city-country-and-transport": "🚦",
    "b1-education-and-learning": "🎓", "b1-work-and-business": "💼", "b1-sport-entertainment-and-events": "🎭",
    "b1-travel-and-tourism": "✈️", "b1-media-and-communication": "📰", "b1-technology-and-the-internet": "💻",
    "b1-society-crime-and-politics": "⚖️", "b1-environment-and-nature": "🌍",
    "b1-opinions-and-linking-language": "💬", "b1-phrasal-verbs-and-collocations": "🔗",
}

structure = []
for t_index, topic in enumerate(topics, start=1):
    t_out = {k: topic[k] for k in ("slug", "title", "description", "icon", "color")}
    t_out["orderIndex"] = t_index
    t_out["emoji"] = EMOJI.get(topic["slug"], "📚")
    t_out["lessons"] = []
    order = 0
    for lesson in topic["lessons"]:
        words = lesson["words"]
        if not words:
            continue
        chunks = max(1, -(-len(words) // MAX_PER_LESSON))
        size = -(-len(words) // chunks)
        for c in range(chunks):
            part = words[c * size:(c + 1) * size]
            order += 1
            title = lesson["title"] + (f" ({c + 1})" if chunks > 1 else "")
            l_slug = PREFIX + slugify(title)
            t_out["lessons"].append({"slug": l_slug, "title": title, "orderIndex": order,
                                     "wordCount": len(part)})
            for w_index, w in enumerate(part, start=1):
                rows.append({
                    "word": w["word"], "slug": w["slug"], "meaningVi": w["vi"],
                    "topicSlug": topic["slug"], "lessonSlug": l_slug, "ipa": w["ipa"],
                    "audioUrl": f"/audio/vocab/{w['slug']}.m4a", "partOfSpeech": w["pos"],
                    "meaningEn": w["en"], "shortDefinition": w["en"], "exampleSentence": w["ex"],
                    "exampleMeaningVi": w["exVi"], "exampleSource": "B1 Foundation",
                    "difficulty": "INTERMEDIATE", "orderIndex": w_index, "isRequired": "true",
                })
    structure.append(t_out)

lesson_slugs = [l["slug"] for t in structure for l in t["lessons"]]
assert len(lesson_slugs) == len(set(lesson_slugs)), "duplicate lesson slug"

os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "foundation_b1.json"), "w", encoding="utf-8") as fh:
    json.dump({"bandLevel": {"bandScore": 3.0, "cefrLevel": "B1", "title": "B1 Intermediate"}, "topics": structure},
              fh, ensure_ascii=False, indent=2)
with open(os.path.join(out_dir, "b1_rows.json"), "w", encoding="utf-8") as fh:
    json.dump(rows, fh, ensure_ascii=False, indent=1)

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

wb = Workbook()
ws = wb.active
ws.title = "B1 Vocabulary"
headers = list(rows[0].keys())
ws.append(headers)
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="4F46E5")
for r in rows:
    ws.append([r[h] for h in headers])
widths = {"word": 16, "meaningVi": 28, "topicSlug": 26, "lessonSlug": 30, "ipa": 18,
          "meaningEn": 40, "shortDefinition": 40, "exampleSentence": 40, "exampleMeaningVi": 40}
for i, h in enumerate(headers, start=1):
    ws.column_dimensions[ws.cell(1, i).column_letter].width = widths.get(h, 14)
ws.freeze_panes = "A2"
wb.save(os.path.join(out_dir, "b1_vocabulary_import.xlsx"))

with open(os.path.join(out_dir, "audio_manifest.tsv"), "w", encoding="utf-8") as fh:
    for r in rows:
        fh.write(f"{r['slug']}\t{r['word']}\n")

print(f"topics={len(structure)} lessons={len(lesson_slugs)} words={len(rows)}")
for t in structure:
    print(f"  {t['slug']}: {len(t['lessons'])} lessons, {sum(l['wordCount'] for l in t['lessons'])} words")
print(f"problems={len(problems)}")
for p in problems:
    print("  " + p)
sys.exit(1 if problems else 0)
