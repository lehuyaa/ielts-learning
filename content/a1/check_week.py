"""Checks a built week bundle against its level's rules before importing it.

Usage (from the level's folder, after building):  python3 ../a1/check_week.py week-3.json

Reports, for the bundle's cefrLevel (lesson_kit.py limits):
- passage lengths (PASSAGE_WORDS: listening / reading ranges);
- exercise sentences longer than MAX_WORDS;
- every ERROR_CORRECTION item with its fix applied, to read through;
- IELTS-style items: TFNG options, HEADING paragraphs that exist in the
  lettered reading text, NOTES answers within maxWords;
- long turns and writing prompts (model answer length, paragraphs vs plan);
- vocabulary words per lesson.
The import preview (check_import.py) also grades every expected answer.
Exit code 1 when a rule is broken.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lesson_kit  # noqa: E402

TOKEN = re.compile(r"[\w'’-]+|[.,!?]")


def main(path):
    bundle = json.load(open(path, encoding="utf-8"))
    level = bundle.get("cefrLevel", "A1").upper()
    errors, notes = [], []
    print(f"{path}: level {level}")

    # Passages ------------------------------------------------------------
    ranges = lesson_kit.PASSAGE_WORDS.get(level)
    passages = {p["slug"]: p for p in bundle["passages"]}
    for passage in bundle["passages"]:
        words = len(re.findall(r"[\w'-]+", passage["bodyText"]))
        listening = passage["genre"] in lesson_kit.LISTENING_GENRES
        flag = ""
        if ranges:
            low, high = ranges[0] if listening else ranges[1]
            if not low <= words <= high:
                flag = f"  <-- expected {low}-{high}"
                errors.append(f"{passage['slug']}: {words} words, expected {low}-{high}")
        seconds = f"{round(words / (185 if level == 'B1' else 170) * 60)}s" if listening else ""
        print(f"  {passage['slug']:<44} {passage['genre']:<12} {words:>4} {seconds}{flag}")

    # Lessons -------------------------------------------------------------
    lesson_kit.LEVEL = level
    lessons = bundle["topics"][0]["lessons"]
    for sentence in lesson_kit.too_long_sentences(lessons):
        (errors if level != "A1" else notes).append(f"long sentence: {sentence}")

    for item in lessons:
        for activity in item["activities"]:
            content = activity.get("content") or {}
            if activity["type"] == "VOCABULARY":
                notes.append(f"{item['slug']}: {len(content.get('vocabularySlugs', []))} words")
            if activity["type"] == "WRITING" and content.get("minWords"):
                model = content.get("modelAnswer", "")
                words = len(re.findall(r"[\w'’-]+", model))
                plan = content.get("paragraphPlan") or []
                paragraphs = len([line for line in model.split("\n") if line.strip()])
                notes.append(f"{item['slug']}: writing {words} words in {paragraphs} paragraphs "
                             f"(asks {content['minWords']}-{content['maxWords']}, plan {len(plan)})")
            passage = passages.get(activity.get("passageSlug", ""))
            labelled = [line for line in passage["bodyText"].split("\n") if line.strip()] if passage else []
            for exercise in activity.get("exercises", []):
                payload, answer = exercise["payload"], exercise["answer"]
                where = f"{item['slug']} {activity['slug']}"
                if exercise["type"] == "ERROR_CORRECTION":
                    tokens = list(payload["tokens"])
                    wrong = tokens[answer["wrongIndex"]]
                    tokens[answer["wrongIndex"]] = answer["accepted"][0]
                    print(f"  EC {wrong:>12} -> {' '.join(tokens)}")
                fmt = payload.get("format")
                if fmt == "TFNG":
                    ids = [o["id"] for o in payload["options"]]
                    if ids != ["T", "F", "NG"]:
                        errors.append(f"{where}: TFNG options {ids}")
                if fmt == "HEADING":
                    index = ord(payload.get("paragraph", "?")) - ord("A")
                    if not content.get("paragraphLabels") or not 0 <= index < len(labelled):
                        errors.append(f"{where}: heading for paragraph {payload.get('paragraph')} "
                                      f"but the text has {len(labelled)} lettered paragraphs")
                if fmt == "NOTES":
                    for key, answers in answer["blanks"].items():
                        for value in answers:
                            if len(value.split()) > payload.get("maxWords", 2):
                                errors.append(f"{where}: notes blank {key} {value!r} is too long")
                if exercise["type"] == "LONG_TURN":
                    notes.append(f"{item['slug']}: long turn {payload['title']!r} "
                                 f"({len(payload['prompts'])} prompts, {payload.get('minSeconds', 60)}-{payload.get('maxSeconds', 120)} s)")

    for note in notes:
        print("  " + note)
    if errors:
        print(f"\n{len(errors)} problem(s):")
        for error in errors:
            print("  ERROR " + error)
        sys.exit(1)
    print("\nOK")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
