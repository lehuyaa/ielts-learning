"""B1 sound and connected-speech cards (Task D27).

The sound focuses of the B1 weeks (docs/foundation-spec.md §2.6):
  weeks 1, 7, 13  weak had / would / been, I'd, must've, would've   → weak-aux, modal-have
  week 2          'll and going to in fast speech, offers / promises → future, feelings
  week 3          -ing endings in fast speech                         → ing-ending
  week 5          word families and stress shift                      → fam-stress
  week 6          compound noun stress                                → compound
  week 9, 8       thought groups, chunking and pausing                → chunking
  week 10         reported questions, pauses around non-defining clauses → reported, chunking
  week 11         phrasal verb stress, verb + particle linking        → phrasal
  week 14         intonation for feelings                             → feelings
  week 15         contrastive stress, rhythm of linking words         → contrast, rhythm
  week 1          rhythm in long sentences                            → rhythm

They are cards of kind CONNECTED like the A2 rules (Task 85): "word" is how a
phrase is written (or "written → spoken"), "ipa" how it is said, and the audio
says `spoken`. Stress cards show the stressed syllable in the IPA (ˈ). The IPA
chart lists them under "Nói tự nhiên (B1)" (orderIndex 201+); lessons show them
with content.phonemes, and connected-speech DICTATION / LISTEN_GAP_FILL items
link to them through payload.connectedSpeech.rule (the card's symbol; skill tag
sound:<symbol>). Symbols are lowercase words of at most 10 letters.

Usage (from content/b1):  python3 build_sounds.py  →  b1-sounds.json,
audio_manifest_sounds.tsv (run ./generate_lesson_audio.sh for the audio).
Import b1-sounds.json before the B1 week bundles.
"""
import json
import re

ORDER_START = 200  # A1 sounds 1-40, A2 rules 101+, B1 cards 201+


def ex(word, ipa, spoken=None):
    """An example phrase. spoken: what the audio says (default: word)."""
    return {"word": word, "ipa": ipa, "spoken": spoken or word}


CARDS = [
    {
        "symbol": "weak-aux", "nameVi": "Đọc yếu had, would, been (I'd, she'd)",
        "mouthVi": "Trong câu nói nhanh, các trợ động từ không được nhấn: had → /əd/ hoặc chỉ còn /d/ (I'd, she'd, we'd), "
                   "would → /wəd/ hoặc /d/, been → /bɪn/ (không phải /biːn/). I'd có hai nghĩa: I had (+ V3) và I would (+ V nguyên mẫu); "
                   "hãy nhìn động từ phía sau: I'd left (had) · I'd leave (would).",
        "mistakesVi": "Người Việt hay đọc rõ 'had' /hæd/ và 'been' /biːn/ nên câu dài nghe nặng và chậm; khi nghe thì bỏ sót hẳn âm /d/ "
                      "của I'd, she'd, nên hiểu nhầm thì của câu (nghe 'I left' thay vì 'I'd left').",
        "examples": [
            ex("I'd already eaten", "/aɪd ɔːlˈredi ˈiːtn/"),
            ex("she'd never been there", "/ʃid ˈnevər bɪn ˈðer/"),
            ex("we'd love to come", "/wid ˈlʌv tə ˈkʌm/"),
            ex("I've been waiting", "/aɪv bɪn ˈweɪtɪŋ/"),
            ex("he had left", "/hi əd ˈleft/"),
            ex("it would be nice", "/ɪt wəd bi ˈnaɪs/"),
        ],
    },
    {
        "symbol": "modal-have", "nameVi": "would've, should've, must've",
        "mouthVi": "Động từ khuyết thiếu + have + V3 rút gọn thành một khối: would have → would've /ˈwʊdəv/, should have → /ˈʃʊdəv/, "
                   "could have → /ˈkʊdəv/, must have → /ˈmʌstəv/, might have → /ˈmaɪtəv/; phủ định giữ /nt/: shouldn't have → /ˈʃʊdntəv/. "
                   "'have' chỉ còn /əv/, nghe rất giống 'of'.",
        "mistakesVi": "Vì 've nghe như 'of', người học hay viết sai 'should of', 'would of' — luôn viết should have / should've. "
                      "Khi nghe, nếu thấy /əv/ ngay sau would / should / must thì đó là câu nói về quá khứ (lẽ ra, chắc hẳn đã).",
        "examples": [
            ex("I should've known", "/aɪ ˈʃʊdəv ˈnoʊn/"),
            ex("you would've loved it", "/ju ˈwʊdəv ˈlʌvd ɪt/"),
            ex("she must've forgotten", "/ʃi ˈmʌstəv fərˈɡɑːtn/"),
            ex("it might've been him", "/ɪt ˈmaɪtəv bɪn ɪm/"),
            ex("we could've walked", "/wi ˈkʊdəv ˈwɔːkt/"),
            ex("you shouldn't have said that", "/ju ˈʃʊdntəv ˈsed ðæt/"),
        ],
    },
    {
        "symbol": "future", "nameVi": "'ll và going to khi nói nhanh",
        "mouthVi": "will gần như luôn rút gọn thành 'll và dính vào chủ ngữ: I'll /aɪl/, you'll /jʊl/, it'll /ˈɪtl/, that'll /ˈðætl/. "
                   "will not → won't /woʊnt/ (khác với want /wɑːnt/). going to + động từ thường nói thành /ɡənə/: "
                   "I'm going to call → /aɪm ɡənə ˈkɔːl/. Phần được nhấn là động từ chính, không phải 'll hay going to.",
        "mistakesVi": "Người học hay bỏ mất 'll khi nghe (nghe 'I call you' thay vì 'I'll call you') và nhầm won't với want. "
                      "Khi nói, đừng đọc 'will' rõ ràng trong mọi câu; chỉ nhấn will khi muốn hứa chắc chắn: I WILL finish it.",
        "examples": [
            ex("I'll call you back", "/aɪl ˈkɔːl ju ˈbæk/"),
            ex("it'll be fine", "/ˈɪtl bi ˈfaɪn/"),
            ex("I won't be late", "/aɪ ˈwoʊnt bi ˈleɪt/"),
            ex("we're going to miss it", "/wɪr ɡənə ˈmɪs ɪt/"),
            ex("that'll cost a lot", "/ˈðætl ˈkɔːst ə ˈlɑːt/"),
        ],
    },
    {
        "symbol": "ing-ending", "nameVi": "Đuôi -ing khi nói nhanh",
        "mouthVi": "-ing là âm /ɪŋ/: lưỡi sau chạm vòm mềm, không bật /ɡ/ ở cuối. Khi -ing đứng trước nguyên âm thì nối sang: "
                   "going out → /ˈɡoʊɪŋ ˈaʊt/ nghe như 'goin-gout'. Trong lời nói thân mật, người bản xứ hay đọc /ɪn/ "
                   "(nothin', somethin'); bạn chỉ cần nghe hiểu, khi nói vẫn đọc /ɪŋ/.",
        "mistakesVi": "Người Việt hay đọc -ing thành 'inh' /ɪɲ/ hoặc bỏ hẳn, nên 'waiting' nghe như 'wait'. Cũng đừng thêm /ɡ/ "
                      "bật ra ở cuối ('sing-g'). Luyện: kéo dài /ɪŋ/ như âm 'ng' trong 'ngủ', rồi nối với từ sau.",
        "examples": [
            ex("I've been waiting all day", "/aɪv bɪn ˈweɪtɪŋ ɔːl ˈdeɪ/"),
            ex("we're going out", "/wɪr ˈɡoʊɪŋ ˈaʊt/"),
            ex("she's working on it", "/ʃiz ˈwɜːrkɪŋ ˈɑːn ɪt/"),
            ex("nothing happened", "/ˈnʌθɪŋ ˈhæpənd/"),
            ex("thinking about it", "/ˈθɪŋkɪŋ əˈbaʊt ɪt/"),
        ],
    },
    {
        "symbol": "fam-stress", "nameVi": "Trọng âm đổi trong họ từ",
        "mouthVi": "Trong một họ từ, trọng âm có thể dịch chuyển khi thêm hậu tố, và nguyên âm cũng đổi theo. "
                   "Các đuôi -ion, -ic, -ity, -ical kéo trọng âm về âm tiết NGAY TRƯỚC chúng: "
                   "PHOtograph → phoTOgraphy → photoGRAphic; ECOnomy → ecoNOmic; DEcorate → decoRAtion; NAtional → natioNAlity. "
                   "Âm tiết không nhấn thường thành /ə/.",
        "mistakesVi": "Người học hay giữ trọng âm của từ gốc cho cả họ từ (đọc 'PHOtography'), khiến người nghe không nhận ra từ. "
                      "Khi học một từ mới, hãy học cả họ từ và đánh dấu trọng âm của từng từ.",
        "examples": [
            ex("photograph", "/ˈfoʊtəɡræf/"),
            ex("photography", "/fəˈtɑːɡrəfi/"),
            ex("economy", "/ɪˈkɑːnəmi/"),
            ex("economic", "/ˌekəˈnɑːmɪk/"),
            ex("decide", "/dɪˈsaɪd/"),
            ex("decision", "/dɪˈsɪʒn/"),
            ex("national", "/ˈnæʃənl/"),
            ex("nationality", "/ˌnæʃəˈnæləti/"),
        ],
    },
    {
        "symbol": "compound", "nameVi": "Trọng âm danh từ ghép",
        "mouthVi": "Danh từ ghép (hai từ thành một khái niệm) thường nhấn vào từ ĐẦU: SMARTphone, PASSword, BUS stop, "
                   "SHOPping mall, CAR park, WEATHer forecast. Còn tính từ + danh từ thông thường thì nhấn từ sau: "
                   "a black BIRD (con chim màu đen) khác a BLACKbird (chim sáo đen).",
        "mistakesVi": "Người Việt hay nhấn đều hai từ hoặc nhấn từ sau (bus STOP), nên nghe như một cụm mô tả chứ không phải một vật. "
                      "Hãy nói từ đầu cao và dài hơn, từ sau thấp và nhẹ.",
        "examples": [
            ex("smartphone", "/ˈsmɑːrtfoʊn/"),
            ex("password", "/ˈpæswɜːrd/"),
            ex("bus stop", "/ˈbʌs stɑːp/"),
            ex("shopping mall", "/ˈʃɑːpɪŋ mɔːl/"),
            ex("credit card", "/ˈkredɪt kɑːrd/"),
            ex("software update", "/ˈsɔːftwer ˈʌpdeɪt/"),
        ],
    },
    {
        "symbol": "phrasal", "nameVi": "Trọng âm và nối âm trong cụm động từ",
        "mouthVi": "Trong cụm động từ, tiểu từ (up, off, out, on, away…) thường được NHẤN, nhất là ở cuối câu: pick it UP, "
                   "turn it OFF, give UP. Phụ âm cuối của động từ nối sang tiểu từ bắt đầu bằng nguyên âm: "
                   "pick it up → /ˌpɪkɪˈtʌp/, look after → /ˌlʊˈkæftər/, get on → /ɡeˈtɑːn/. Đại từ it / them ở giữa đọc rất nhẹ.",
        "mistakesVi": "Người học hay nhấn động từ và đọc nhẹ tiểu từ ('PICK it up'), hoặc tách từng từ nên nghe 'pick... it... up'. "
                      "Khi nghe, cả cụm dính lại như một từ dài; hãy chú ý âm tiết được nhấn ở cuối để đoán tiểu từ.",
        "examples": [
            ex("pick it up", "/ˌpɪkɪˈtʌp/"),
            ex("turn it off", "/ˌtɜːrnɪˈtɔːf/"),
            ex("I gave up", "/aɪ ˌɡeɪˈvʌp/"),
            ex("look after them", "/ˌlʊˈkæftər ðəm/"),
            ex("fill in the form", "/ˌfɪˈlɪn ðə ˈfɔːrm/"),
            ex("check out at noon", "/ˌtʃeˈkaʊt ət ˈnuːn/"),
        ],
    },
    {
        "symbol": "chunking", "nameVi": "Chia cụm ý và ngắt nghỉ (thought groups)",
        "mouthVi": "Câu dài được nói thành từng CỤM Ý (thought group), mỗi cụm một hơi, có một từ được nhấn mạnh nhất, "
                   "và ngắt nhẹ giữa các cụm (ký hiệu |). Ngắt ở dấu phẩy, trước liên từ (because, but, which), và quanh mệnh đề "
                   "quan hệ không xác định: My sister | who lives in Hue | is a nurse. Trong mỗi cụm, các từ dính liền với nhau.",
        "mistakesVi": "Người Việt hay ngắt sau từng từ hoặc nói một mạch không nghỉ, nên người nghe khó theo ý. "
                      "Ngắt sai chỗ còn đổi nghĩa (ngắt quanh 'who lives in Hue' nghĩa là bạn chỉ có một chị gái). "
                      "Trong IELTS Speaking, chia cụm tốt giúp điểm Fluency và Pronunciation.",
        "examples": [
            ex("when I got home | I realized | I'd lost my keys", "/wen aɪ ɡɑːt ˈhoʊm | aɪ ˈriːəlaɪzd | aɪd ˈlɔːst maɪ ˈkiːz/",
               "When I got home, I realized I'd lost my keys."),
            ex("my sister | who lives in Hue | is a nurse", "/maɪ ˈsɪstər | hu lɪvz ɪn ˈhweɪ | ɪz ə ˈnɜːrs/",
               "My sister, who lives in Hue, is a nurse."),
            ex("if I were you | I'd take the job", "/ɪf aɪ wər ˈjuː | aɪd teɪk ðə ˈdʒɑːb/", "If I were you, I'd take the job."),
            ex("the train was late | so we took a taxi", "/ðə treɪn wəz ˈleɪt | soʊ wi tʊk ə ˈtæksi/",
               "The train was late, so we took a taxi."),
            ex("in my opinion | public transport | should be free", "/ɪn maɪ əˈpɪnjən | ˈpʌblɪk ˈtrænspɔːrt | ʃəd bi ˈfriː/",
               "In my opinion, public transport should be free."),
        ],
    },
    {
        "symbol": "reported", "nameVi": "Ngữ điệu câu hỏi tường thuật",
        "mouthVi": "Câu hỏi tường thuật và câu hỏi gián tiếp là CÂU KỂ, nên ngữ điệu đi xuống ở cuối như câu kể: "
                   "She asked me where I lived ↘. Câu hỏi gián tiếp lịch sự (Could you tell me…?) thì lên giọng ở cuối cả câu "
                   "vì toàn câu là câu hỏi Yes/No: Could you tell me where the station is ↗? Trong lời tường thuật, nhấn vào thông tin mới.",
        "mistakesVi": "Người học hay lên giọng ở giữa câu như đang hỏi thật (She asked me where did I live ↗), làm câu nghe sai cả "
                      "ngữ pháp lẫn ngữ điệu. Hãy nói phần sau 'asked' như một câu kể bình thường.",
        "examples": [
            ex("she asked me where I lived ↘", "/ʃi ˈæskt mi wer aɪ ˈlɪvd/", "She asked me where I lived."),
            ex("he asked if I was ready ↘", "/hi ˈæskt ɪf aɪ wəz ˈredi/", "He asked if I was ready."),
            ex("they told us to wait ↘", "/ðeɪ ˈtoʊld əs tə ˈweɪt/", "They told us to wait."),
            ex("could you tell me where the station is ↗", "/kəd ju ˈtel mi wer ðə ˈsteɪʃn ɪz/",
               "Could you tell me where the station is?"),
            ex("do you know what time it opens ↗", "/də ju ˈnoʊ wʌt ˈtaɪm ɪt ˈoʊpənz/", "Do you know what time it opens?"),
        ],
    },
    {
        "symbol": "feelings", "nameVi": "Ngữ điệu thể hiện cảm xúc",
        "mouthVi": "Cùng một câu, ngữ điệu cho biết cảm xúc. Ngạc nhiên: giọng lên cao rồi xuống mạnh, khoảng cao độ rộng (Really? ↗↘). "
                   "Tiếc nuối, thất vọng: giọng thấp, chậm, xuống dần (I should've told her ↘). Nhẹ nhõm: thở ra, xuống dài (Oh, thank goodness ↘). "
                   "Lời đề nghị và lời hứa thân thiện: giọng ấm, lên nhẹ ở cuối (Shall I carry that ↗? I'll help you ↘). "
                   "Giọng đều đều dễ bị hiểu là không quan tâm hoặc khó chịu.",
        "mistakesVi": "Người Việt hay giữ giọng ngang hoặc dùng thanh điệu tiếng Việt lên từng từ, khiến lời cảm ơn hay lời xin lỗi nghe "
                      "thiếu thành ý. Hãy cho phần nhấn rơi vào một từ chính và để cao độ thay đổi rõ ở từ đó.",
        "examples": [
            ex("really? you won? ↗↘", "/ˈrɪəli | ju ˈwʌn/", "Really? You won?"),
            ex("I wish I'd known ↘", "/aɪ ˈwɪʃ aɪd ˈnoʊn/", "I wish I'd known."),
            ex("oh, thank goodness ↘", "/oʊ | ˈθæŋk ˈɡʊdnəs/", "Oh, thank goodness."),
            ex("shall I carry that for you? ↗", "/ʃəl aɪ ˈkæri ðæt fər ju/", "Shall I carry that for you?"),
            ex("I promise I'll be careful ↘", "/aɪ ˈprɑːmɪs aɪl bi ˈkerfl/", "I promise I'll be careful."),
        ],
    },
    {
        "symbol": "contrast", "nameVi": "Nhấn mạnh để đối lập (contrastive stress)",
        "mouthVi": "Khi so sánh hai ý hoặc sửa lời người khác, ta nhấn mạnh từ mang thông tin ĐỐI LẬP, kể cả từ nhỏ: "
                   "I didn't say SHE took it, I said HE took it. · The flat is SMALL, but it's CHEAP. · Not TUESday — THURSday. "
                   "Từ được nhấn nói to hơn, dài hơn, cao hơn; phần còn lại đọc nhẹ.",
        "mistakesVi": "Người học hay nhấn đều mọi từ, nên người nghe không thấy ý đối lập; trong tranh luận hoặc bài nói IELTS, "
                      "lập luận nghe thiếu sức thuyết phục. Hãy gạch dưới hai từ đối lập trước khi nói.",
        "examples": [
            ex("not Tuesday — Thursday", "/nɑːt ˈtuːzdeɪ | ˈθɜːrzdeɪ/", "Not Tuesday. Thursday."),
            ex("the flat is small, but it's cheap", "/ðə flæt ɪz ˈsmɔːl | bət ɪts ˈtʃiːp/", "The flat is small, but it's cheap."),
            ex("I prefer tea, whereas she prefers coffee", "/aɪ prɪˈfɜːr ˈtiː | werˈæz ʃi prɪˈfɜːrz ˈkɔːfi/",
               "I prefer tea, whereas she prefers coffee."),
            ex("cities are exciting, but villages are calmer", "/ˈsɪtiz ər ɪkˈsaɪtɪŋ | bət ˈvɪlɪdʒɪz ər ˈkɑːmər/",
               "Cities are exciting, but villages are calmer."),
            ex("I didn't say she took it", "/aɪ ˈdɪdnt ˈseɪ ʃi tʊk ɪt/", "I didn't say she took it."),
        ],
    },
    {
        "symbol": "rhythm", "nameVi": "Nhịp câu dài và từ nối",
        "mouthVi": "Tiếng Anh có nhịp theo trọng âm: các âm tiết được nhấn đến đều đặn như nhịp trống, các âm tiết không nhấn ở giữa "
                   "được nói nhanh và nhẹ để 'lọt' vào nhịp. Câu dài hơn nhưng số từ nhấn bằng nhau thì thời gian gần bằng nhau. "
                   "Từ nối đầu câu (However, In addition, As a result) là một cụm riêng, nhấn ở âm tiết chính "
                   "(howEVer, as a reSULT) rồi ngắt nhẹ.",
        "mistakesVi": "Tiếng Việt đọc mỗi âm tiết dài như nhau, nên khi nói tiếng Anh người Việt hay đọc từng âm tiết rõ ràng, "
                      "câu dài thành chậm và nặng. Hãy vỗ tay theo từ được nhấn và nói lướt phần còn lại.",
        "examples": [
            ex("CATS chase MICE", "/ˈkæts ˈtʃeɪs ˈmaɪs/", "Cats chase mice."),
            ex("the CATS have been CHASing the MICE", "/ðə ˈkæts əv bɪn ˈtʃeɪsɪŋ ðə ˈmaɪs/", "The cats have been chasing the mice."),
            ex("however, | it was too late", "/haʊˈevər | ɪt wəz tuː ˈleɪt/", "However, it was too late."),
            ex("as a result, | prices went up", "/əz ə rɪˈzʌlt | ˈpraɪsɪz went ˈʌp/", "As a result, prices went up."),
            ex("in addition, | it's very cheap", "/ɪn əˈdɪʃn | ɪts ˈveri ˈtʃiːp/", "In addition, it's very cheap."),
        ],
    },
]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60]


def check(cards):
    problems, seen = [], set()
    for card in cards:
        sym = card["symbol"]
        if sym in seen:
            problems.append(f"duplicate symbol {sym}")
        seen.add(sym)
        # Same shape as the frontend's isRuleSymbol and the 10-byte phoneme symbol column.
        if not re.fullmatch(r"[a-z-]{4,10}", sym):
            problems.append(f"bad symbol {sym}")
        if not 5 <= len(card["examples"]) <= 8:
            problems.append(f"{sym}: need 5-8 examples")
        for example in card["examples"]:
            if not (example["ipa"].startswith("/") and example["ipa"].endswith("/")):
                problems.append(f"{sym}: IPA must be /…/: {example['ipa']}")
    return problems


def build():
    problems = check(CARDS)
    if problems:
        raise SystemExit("\n".join(problems))
    phonemes, manifest, paths = [], [], set()
    for index, card in enumerate(CARDS, start=1):
        words = []
        for example in card["examples"]:
            path = f"sounds/{card['symbol']}-{slug(example['spoken'])}"
            if path in paths:
                raise SystemExit(f"duplicate audio path {path}")
            paths.add(path)
            manifest.append((path, example["spoken"]))
            words.append({"word": example["word"], "ipa": example["ipa"], "audioUrl": f"/audio/b1/{path}.m4a"})
        phonemes.append({
            "symbol": card["symbol"], "kind": "CONNECTED", "nameVi": card["nameVi"],
            "exampleWords": words, "minimalPairs": [],
            "mouthVi": card["mouthVi"], "mistakesVi": card["mistakesVi"],
            "audioUrl": words[0]["audioUrl"],
            "orderIndex": ORDER_START + index,
        })
    return {"version": 1, "courseSlug": "foundation-english", "cefrLevel": "B1", "phonemes": phonemes, "topics": []}, manifest


if __name__ == "__main__":
    bundle, manifest = build()
    with open("b1-sounds.json", "w", encoding="utf-8") as fh:
        json.dump(bundle, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    with open("audio_manifest_sounds.tsv", "w", encoding="utf-8") as fh:
        for path, text in manifest:
            fh.write(f"{path}\t{text}\n")
    print(f"sound cards={len(bundle['phonemes'])} audio={len(manifest)}")
