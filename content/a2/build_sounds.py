"""A2 connected-speech sound cards (Task 85): weak forms, linking, /j/ /w/
linking, contractions, elision, gonna / wanna and h-dropping.

They are sound cards of kind CONNECTED: the IPA chart lists them under
"Nói nối và nói nhanh (A2)", lessons show them with content.phonemes, and
connected-speech DICTATION / LISTEN_GAP_FILL items link to them through
payload.connectedSpeech.rule (the card's symbol). Each example is a phrase:
"word" is how it is written (or "written → spoken"), "ipa" how it is said,
and the audio says it the spoken way.

Usage (from content/a2):  python3 build_sounds.py  →  a2-sounds.json,
audio_manifest_sounds.tsv (run ./generate_lesson_audio.sh for the audio).
Import a2-sounds.json before the A2 week bundles.
"""
import json
import re

AUDIO_ROOT = "/audio/a2/sounds"


def ex(word, ipa, spoken=None):
    """An example phrase. spoken: what the audio says (default: word)."""
    return {"word": word, "ipa": ipa, "spoken": spoken or word}


CARDS = [
    {
        "symbol": "weak", "nameVi": "Từ đọc yếu (weak forms)",
        "mouthVi": "Các từ chức năng như to, for, of, and, at, can, was, have, them khi không được nhấn sẽ đọc rất nhanh "
                   "và nguyên âm biến thành /ə/: to → /tə/, for → /fər/, of → /əv/, and → /ən/, can → /kən/, was → /wəz/. "
                   "Từ mang nghĩa (danh từ, động từ chính, tính từ) vẫn được nhấn rõ.",
        "mistakesVi": "Người Việt hay đọc rõ từng từ ('tu', 'pho', 'end') nên câu nghe cứng, và khi nghe người bản xứ thì "
                      "không nhận ra 'of', 'to', 'for' vì chúng gần như biến mất. Hãy nghe trọng âm: phần nhấn là ý chính.",
        "examples": [
            ex("a cup of tea", "/ə ˈkʌp əv ˈtiː/"),
            ex("fish and chips", "/ˈfɪʃ ən ˈtʃɪps/"),
            ex("I was at home", "/aɪ wəz ət ˈhoʊm/"),
            ex("I can swim", "/aɪ kən ˈswɪm/"),
            ex("going to work", "/ˈɡoʊɪŋ tə ˈwɜːrk/"),
            ex("a gift for you", "/ə ˈɡɪft fər juː/"),
        ],
    },
    {
        "symbol": "linking", "nameVi": "Nối âm (phụ âm + nguyên âm)",
        "mouthVi": "Khi một từ kết thúc bằng phụ âm và từ sau bắt đầu bằng nguyên âm, phụ âm được 'kéo' sang từ sau: "
                   "turn it off nghe như 'tur-ni-toff', an apple như 'a-napple'. Nói cả cụm liền một hơi, không ngắt giữa các từ.",
        "mistakesVi": "Người Việt hay tách từng từ và thêm khoảng nghỉ ('turn... it... off'), hoặc nuốt mất phụ âm cuối. "
                      "Khi nghe, cụm nối liền dễ bị tưởng là một từ lạ: 'pick it up' nghe như 'pi-ki-tup'.",
        "examples": [
            ex("turn it off", "/ˌtɜːrnɪˈtɔːf/"),
            ex("an apple", "/əˈnæpl/"),
            ex("pick it up", "/ˌpɪkɪˈtʌp/"),
            ex("look at it", "/ˈlʊkətɪt/"),
            ex("get out", "/ɡeˈtaʊt/"),
            ex("an hour ago", "/əˈnaʊər əˈɡoʊ/"),
        ],
    },
    {
        "symbol": "jw-link", "nameVi": "Nối /j/ và /w/ giữa hai nguyên âm",
        "mouthVi": "Hai nguyên âm đứng cạnh nhau được nối bằng một âm lướt: sau /iː/ /aɪ/ /eɪ/ /ɔɪ/ thêm /j/ nhẹ (I am → /aɪ jæm/), "
                   "sau /uː/ /oʊ/ /aʊ/ thêm /w/ nhẹ (go out → /ɡoʊ waʊt/). Âm lướt này giúp câu trôi, không bị ngắt.",
        "mistakesVi": "Người Việt hay ngắt hẳn giữa hai nguyên âm hoặc chèn âm tắc ('go | out'). Không cần cố phát âm to "
                      "/j/ /w/, chỉ cần nói liền là tự nhiên có.",
        "examples": [
            ex("I am", "/aɪ jæm/"),
            ex("she is", "/ʃiː jɪz/"),
            ex("go out", "/ɡoʊ waʊt/"),
            ex("do it", "/duː wɪt/"),
            ex("two eggs", "/tuː weɡz/"),
            ex("the end", "/ðiː jend/"),
        ],
    },
    {
        "symbol": "contract", "nameVi": "Dạng rút gọn (contractions)",
        "mouthVi": "Khi nói, người bản xứ hầu như luôn rút gọn: I have → I've /aɪv/, she has → she's /ʃiːz/, has not → hasn't /ˈhæznt/, "
                   "will not → won't /woʊnt/, I would → I'd /aɪd/, they are → they're /ðer/. Phần rút gọn chỉ còn một phụ âm nhỏ "
                   "nên phải nghe kỹ âm cuối của chủ ngữ.",
        "mistakesVi": "Người Việt hay bỏ sót 've, 's, 'd khi nghe (I've finished nghe thành I finished) và nhầm won't /woʊnt/ "
                      "với want /wɑːnt/. Hiện tại hoàn thành ở A2 gần như luôn ở dạng rút gọn: I've, she's, we haven't.",
        "examples": [
            ex("I've finished", "/aɪv ˈfɪnɪʃt/"),
            ex("she's been there", "/ʃiːz ˈbɪn ðer/"),
            ex("he hasn't called", "/hi ˈhæznt ˈkɔːld/"),
            ex("I won't be late", "/aɪ ˈwoʊnt bi ˈleɪt/"),
            ex("I'd like that", "/aɪd ˈlaɪk ðæt/"),
            ex("they're coming", "/ðer ˈkʌmɪŋ/"),
        ],
    },
    {
        "symbol": "elision", "nameVi": "Nuốt âm (elision)",
        "mouthVi": "Khi /t/ hoặc /d/ nằm giữa hai phụ âm, người bản xứ thường bỏ hẳn nó: next day → /ˈneks deɪ/, "
                   "last night → /ˈlæs naɪt/, sandwich → /ˈsænwɪtʃ/, I don't know → /aɪ ˈdoʊn noʊ/. Cụm vẫn được hiểu nhờ ngữ cảnh.",
        "mistakesVi": "Khi nghe, người Việt hay tìm âm /t/ /d/ không có ở đó và tưởng là từ khác ('las night'). Khi nói, "
                      "đọc đủ cũng không sai, nhưng hiểu quy tắc này giúp nghe nhanh hơn rất nhiều.",
        "examples": [
            ex("next day", "/ˈneks deɪ/"),
            ex("last night", "/ˈlæs naɪt/"),
            ex("sandwich", "/ˈsænwɪtʃ/"),
            ex("handbag", "/ˈhænbæɡ/"),
            ex("I don't know", "/aɪ ˈdoʊn noʊ/"),
            ex("must be", "/ˈmʌs bi/"),
        ],
    },
    {
        "symbol": "gonna", "nameVi": "gonna, wanna, gotta",
        "mouthVi": "Trong lời nói thân mật: going to → gonna /ˈɡʌnə/, want to → wanna /ˈwɑːnə/, got to → gotta /ˈɡɑːtə/, "
                   "let me → lemme /ˈlemi/, give me → gimme /ˈɡɪmi/. Đây là cách nói, không phải cách viết: "
                   "khi viết email hay bài viết hãy viết đầy đủ going to, want to. Trong bài chép chính tả, viết gonna / wanna vẫn được chấm đúng.",
        "mistakesVi": "Người học hay không nhận ra gonna = going to nên bỏ lỡ cả ý tương lai của câu. Ở A2 bạn chỉ cần "
                      "nghe hiểu; tự nói gonna / wanna là tùy, nhưng đừng viết chúng trong email công việc.",
        "examples": [
            ex("going to → gonna", "/ˈɡʌnə/", "I'm gonna call you later."),
            ex("want to → wanna", "/ˈwɑːnə/", "Do you wanna come?"),
            ex("got to → gotta", "/ˈɡɑːtə/", "I gotta go now."),
            ex("let me → lemme", "/ˈlemi/", "Lemme see."),
            ex("give me → gimme", "/ˈɡɪmi/", "Gimme a minute."),
        ],
    },
    {
        "symbol": "h-drop", "nameVi": "Bỏ /h/ ở từ đọc yếu",
        "mouthVi": "Trong câu nói nhanh, /h/ của he, him, her, his, have, has thường biến mất khi từ đó không được nhấn, "
                   "rồi nối với từ trước: tell him → /ˈtelɪm/, ask her → /ˈæskər/, has he? → /ˈhæzi/. "
                   "Ở đầu câu hoặc khi nhấn mạnh thì /h/ vẫn đọc rõ.",
        "mistakesVi": "Người Việt nghe 'tell him' thành 'tell 'em' hoặc 'telling', và không nhận ra 'has he'. Hãy nghĩ tới "
                      "him / her / his khi nghe một âm /ɪm/ /ər/ /ɪz/ nối sau động từ.",
        "examples": [
            ex("tell him", "/ˈtelɪm/"),
            ex("ask her", "/ˈæskər/"),
            ex("what's his name?", "/ˈwʌts ɪz ˈneɪm/"),
            ex("has he called?", "/ˈhæzi ˈkɔːld/"),
            ex("I've met her", "/aɪv ˈmetər/"),
        ],
    },
]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60]


def build():
    phonemes, manifest = [], []
    for index, card in enumerate(CARDS, start=1):
        words = []
        for example in card["examples"]:
            path = f"sounds/{card['symbol']}-{slug(example['spoken'])}"
            manifest.append((path, example["spoken"]))
            words.append({"word": example["word"], "ipa": example["ipa"], "audioUrl": f"/audio/a2/{path}.m4a"})
        phonemes.append({
            "symbol": card["symbol"], "kind": "CONNECTED", "nameVi": card["nameVi"],
            "exampleWords": words, "minimalPairs": [],
            "mouthVi": card["mouthVi"], "mistakesVi": card["mistakesVi"],
            "audioUrl": words[0]["audioUrl"],
            # After the 40 IPA sounds (orderIndex 1-40).
            "orderIndex": 100 + index,
        })
    return {"version": 1, "courseSlug": "foundation-english", "cefrLevel": "A2", "phonemes": phonemes, "topics": []}, manifest


if __name__ == "__main__":
    bundle, manifest = build()
    with open("a2-sounds.json", "w", encoding="utf-8") as fh:
        json.dump(bundle, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    with open("audio_manifest_sounds.tsv", "w", encoding="utf-8") as fh:
        for path, text in manifest:
            fh.write(f"{path}\t{text}\n")
    print(f"sound cards={len(bundle['phonemes'])} audio={len(manifest)}")
