"""Authoring source for A2 Week 1 · Past and Stories (Task D14).

Grammar: G15 past continuous + when / while · G16 used to + more irregular
verbs · spiral review of A1 G8 past simple. Sounds: schwa /ə/ in unstressed
syllables · weak was / were (connected speech) · word stress in words of 3+
syllables. Helpers: content/a1/lesson_kit.py (level A2: sentences ≤ 15 words).

A2 lesson shape (spec §2.4): 10-14 words incl. collocations / phrasal verbs,
one grammar point + one review item, a 60-120 s dialogue with connected speech
and an inference question, a 150-250-word text, optional writing (8-12
sentences) and an AI role-play with a problem to solve.

Usage (from content/a2):
    python3 build_week1.py [--vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json]
Outputs: week-1.json, audio_manifest_week-1.tsv
"""
import os
import sys

sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: E402,F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week  # noqa: E402

start_week(
    1,
    dialogue_voices={"l1": "FM", "l2": "FM", "l3": "MF", "l4": "FM", "l5": "FM",
                     "l6": "MF", "l7": "MF", "l8": "MF", "l9": "FM"},
    reading_genres={"l1": "ARTICLE", "l2": "EMAIL", "l3": "REVIEW", "l4": "NOTICE", "l5": "PROFILE",
                    "l6": "ARTICLE", "l7": "ARTICLE", "l8": "NOTICE", "l9": "MESSAGE"},
    level="A2",
)

G8 = "grammar:g8-past-simple"
G15 = "grammar:g15-past-continuous"
G16 = "grammar:g16-used-to"
SCHWA = "sound:ə"
WEAK = "sound:weak"
STRESS = "stress"
LESSON_MINUTES = 75
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


def weak_was(key, sentence, ipa, note="was / were không nhấn đọc yếu: /wəz/, /wər/."):
    """Dictation of a sentence with a weak was / were (connected speech)."""
    return connected_dictation(key, sentence, ipa, "weak", note)


def a2_lesson(slug, title, description, activities):
    return {"slug": slug, "title": title, "description": description,
            "estimatedMinutes": LESSON_MINUTES, "activities": activities}


# L1 Your childhood ---------------------------------------------------------------
k = lesson("l1")
lessons.append(a2_lesson(
    "a2-w1-l1-your-childhood", "Your childhood",
    "Kể về tuổi thơ: bạn lớn lên ở đâu, hồi nhỏ thường làm gì. Ngữ pháp: used to / didn't use to.",
    [
        pronunciation("Âm /ə/ (schwa) trong âm tiết không nhấn",
                      "/ə/ là âm ngắn, nhẹ, miệng thả lỏng (giống 'ơ' rất nhanh). Hầu hết âm tiết không nhấn trong tiếng Anh đọc /ə/: "
                      "a-BOUT, po-LICE, CHILD-hood. Đọc rõ âm nhấn, lướt nhanh âm /ə/.", ["ə"], [
            ipa_to_word("/əˈbaʊt/", ["about", "abroad", "a boat"], 0, "about: âm 'a' đầu không nhấn → /ə/.", SCHWA),
            ipa_to_word("/ˈtʃaɪldhʊd/", ["childhood", "children", "childish"], 0, "childhood /ˈtʃaɪldhʊd/: nhấn âm đầu.", STRESS),
            stress(k + "1", "kindergarten", ["kin", "der", "gar", "ten"], 0, "KIN-der-gar-ten: nhấn âm tiết đầu; 'der', 'ten' đọc /ə/.", STRESS),
            stress(k + "2", "neighborhood", ["neigh", "bor", "hood"], 0, "NEIGH-bor-hood: nhấn âm đầu, 'bor' đọc /ər/.", STRESS),
            heard(k + "1", "We used to live in a village.", ["We used to live in a village.", "We use to live in a village.", "We used to leave a village."], 0,
                  "used to đọc /ˈjuːstə/: 'to' rất nhẹ /tə/, nghe như 'yoost-tə'.", WEAK),
        ]),
        vocabulary("Tuổi thơ", ["a2-childhood", "a2-grow-up", "a2-used-to", "a2-kindergarten", "a2-primary-school",
                                "a2-secondary-school", "a2-toy", "a2-naughty", "a2-neighborhood", "a2-playground",
                                "a2-teenager", "a2-cry"], [
            mc("\"Grow up\" nghĩa là gì?", ["lớn lên", "trồng cây", "đứng dậy"], 0, "grow up = lớn lên (từ trẻ con thành người lớn).", "vocab:childhood"),
            mc("\"A naughty boy\" là cậu bé thế nào?", ["nghịch ngợm", "nhút nhát", "chăm chỉ"], 0, "naughty = nghịch ngợm (thường nói về trẻ em).", "vocab:childhood"),
            mc("Trẻ 13-19 tuổi gọi là gì?", ["teenager", "kindergarten", "grandchild"], 0, "teenager: từ thirteen đến nineteen.", "vocab:childhood"),
            mc("\"I used to cry a lot\" nghĩa là gì?", ["Hồi trước tôi hay khóc.", "Bây giờ tôi hay khóc.", "Tôi đã quen khóc."], 0, "used to + V = hồi trước thường làm, bây giờ không.", G16),
        ]),
        grammar("Used to: thói quen trong quá khứ",
                "used to + động từ nguyên mẫu: thói quen / trạng thái hồi trước, nay không còn. Phủ định: didn't use to. Câu hỏi: Did you use to…? "
                "Ôn lại: việc xảy ra một lần ở thời điểm cụ thể dùng quá khứ đơn (I moved to Hanoi in 2010).",
                "g16-used-to", [
            fill("When I was a child, I ___ ___ walk to school. (từng)", ["used to"], "used to + walk.", G16),
            fill("We ___ use to have a TV. (không)", ["didn't"], "Phủ định: didn't use to.", G16),
            mc("___ you use to play in the street?", ["Did", "Do", "Were"], 0, "Câu hỏi: Did + S + use to…?", G16),
            error_correction("I use to live with my grandparents.", 1, ["used"], "Câu khẳng định: used to.", G16),
            error_correction("She used to playing the piano.", 3, ["play"], "used to + động từ nguyên mẫu: play.", G16),
            transform("I played football every afternoon. (Now I don't.)", "Dùng used to", ["I used to play football every afternoon."], "Thói quen cũ → used to + play.", G16),
            fill("My family ___ (move) to Hanoi in 2010.", ["moved"], "Ôn quá khứ đơn: một việc xảy ra một lần, có năm cụ thể → moved.", G8),
        ]),
        listening(k, "Hồi nhỏ bạn thế nào?", [
            ("A", "So, Nam, where did you grow up?"),
            ("B", "In a small village near Nam Dinh. My grandparents had a farm there."),
            ("A", "Really? What was it like?"),
            ("B", "It was great. We didn't have a TV, so we used to play outside all day."),
            ("A", "What did you use to play?"),
            ("B", "Football, mostly. We used to play in the rice fields after the harvest."),
            ("A", "Did you use to help on the farm?"),
            ("B", "Yes, I used to feed the chickens every morning before school."),
            ("A", "Were you a good student?"),
            ("B", "Not really. I was quite naughty. I used to hide my homework from my mum!"),
            ("A", "Do you still go back there?"),
            ("B", "Every Tet. But the village has changed a lot. There's a big road now."),
            ("A", "And the rice fields?"),
            ("B", "Some of them are still there, but there are houses and a supermarket too."),
            ("A", "Do the children still play outside?"),
            ("B", "Not really. They used to play football, but now they play games on their phones."),
            ("A", "That's a bit sad."),
            ("B", "Yes. But my grandparents are happy. They used to walk two hours to the market. Now it takes ten minutes."),
        ], [
            mc("Nam lớn lên ở đâu?", ["in a village near Nam Dinh", "in Hanoi", "in Nam Dinh city centre"], 0, "\"In a small village near Nam Dinh.\"", "listening"),
            mc("Vì sao bọn trẻ chơi ngoài trời cả ngày?", ["They didn't have a TV.", "Their school was closed.", "Their parents worked on the farm."], 0, "\"We didn't have a TV, so we used to play outside all day.\"", "listening"),
            mc("Mỗi sáng trước giờ học, Nam làm gì?", ["fed the chickens", "played football", "did his homework"], 0, "\"I used to feed the chickens every morning before school.\"", "listening"),
            true_false("Nam never goes back to the village now.", False, "\"Every Tet.\" — anh ấy về mỗi dịp Tết.", "listening"),
            mc("Suy luận: Nam nghĩ gì về ngôi làng bây giờ?", ["It is different from his childhood.", "It is exactly the same.", "He doesn't remember it."], 0,
               "Suy luận từ \"the village has changed a lot. There's a big road now.\"", "listening"),
            weak_was(k + "1", "We used to play in the rice fields.", "/wi ˈjuːstə pleɪ ɪn ðə ˈraɪs fiːldz/",
                     "used to nói nhanh thành /ˈjuːstə/: 'to' gần như mất."),
        ]),
        reading("Ngôi làng của bà", "My grandmother's village. When I was a child, I used to spend every summer at my grandmother's house in a village "
                "near Thai Binh. My parents worked in Hanoi, so they used to send me there in June. The house was small and old, but it had "
                "a big garden with banana trees and a pond. There was no air conditioner, so we used to sleep on a mat outside on hot nights. "
                "My grandmother used to tell me stories about the war. I didn't use to like vegetables, but I ate everything she cooked. "
                "In the afternoons, I used to go fishing with the other children. We never caught much, but we laughed a lot. "
                "My grandmother died ten years ago, and my uncle sold the house. Now there is a café in its place. "
                "I still go back sometimes, have a coffee and remember those long summers. The owner is a young man from the city. "
                "He doesn't know that a little girl used to sleep under the stars in his garden.", [
            mc("Vì sao người viết ở nhà bà mỗi mùa hè?", ["Her parents worked in Hanoi.", "Her school was in the village.", "Her grandmother was ill."], 0, "\"My parents worked in Hanoi, so they used to send me there\"", "reading"),
            mc("Vào những đêm nóng, họ ngủ ở đâu?", ["on a mat outside", "in the air-conditioned room", "at a neighbour's house"], 0, "\"we used to sleep on a mat outside on hot nights\"", "reading"),
            true_false("The writer used to like vegetables.", False, "\"I didn't use to like vegetables\"", "reading"),
            true_false("The children caught a lot of fish.", False, "\"We never caught much\"", "reading"),
            mc("Bây giờ chỗ ngôi nhà cũ là gì?", ["a café", "a school", "a new house for her uncle"], 0, "\"Now there is a café in its place.\"", "reading"),
        ]),
        speaking(["I grew up in a small village near Nam Dinh.", "We used to play football in the rice fields.",
                  "I didn't use to like vegetables."]),
    ]))

# L2 Telling what happened ----------------------------------------------------------
k = lesson("l2")
lessons.append(a2_lesson(
    "a2-w1-l2-telling-what-happened", "Telling what happened",
    "Kể lại một sự việc: việc gì đang diễn ra thì việc khác xen vào. Ngữ pháp: quá khứ tiếp diễn + when / while.",
    [
        pronunciation("was / were đọc yếu", "Trong câu, was và were thường không nhấn: was → /wəz/, were → /wər/. "
                      "Chỉ đọc mạnh /wɑːz/, /wɜːr/ khi đứng cuối câu hoặc trả lời ngắn: Yes, I was.", ["ə", "weak"], [
            heard(k + "1", "I was waiting for the bus.", ["I was waiting for the bus.", "I'm waiting for the bus.", "I wait for the bus."], 0,
                  "was đọc yếu /wəz/: 'I wəz waiting'.", WEAK),
            heard(k + "2", "They were having lunch.", ["They were having lunch.", "They're having lunch.", "They had lunch."], 0,
                  "were đọc yếu /wər/, nghe gần giống 'they're' — chú ý ngữ cảnh quá khứ.", WEAK),
            mc("Câu nào 'was' được đọc mạnh /wɑːz/?", ["Yes, I was.", "I was driving home.", "She was tired."], 0, "Trả lời ngắn ở cuối câu → đọc mạnh.", WEAK),
            weak_was(k + "1", "It was raining when I left.", "/ɪt wəz ˈreɪnɪŋ wen aɪ left/"),
        ]),
        vocabulary("Kể chuyện", ["a2-suddenly", "a2-while", "a2-during", "a2-at-first", "a2-in-the-end", "a2-luckily",
                                 "a2-unfortunately", "a2-accident", "a2-notice", "a2-fall", "a2-traffic-jam", "a2-break-down"], [
            mc("\"Suddenly\" nghĩa là gì?", ["đột nhiên", "may mắn thay", "cuối cùng"], 0, "suddenly = đột nhiên, không báo trước.", "vocab:story"),
            mc("Từ nào dùng để kể một tin tốt bất ngờ?", ["Luckily", "Unfortunately", "During"], 0, "Luckily, nobody was hurt. = May mà không ai bị thương.", "vocab:story"),
            mc("\"My motorbike broke down\" nghĩa là gì?", ["Xe máy của tôi bị hỏng.", "Xe máy của tôi bị mất.", "Tôi bị ngã xe."], 0, "break down (máy, xe) = bị hỏng.", "vocab:story"),
            mc("\"In the end\" gần nghĩa với từ nào?", ["finally", "at first", "suddenly"], 0, "in the end = finally = cuối cùng.", "vocab:story"),
        ]),
        grammar("Quá khứ tiếp diễn: đang làm thì…",
                "was / were + V-ing: việc đang diễn ra trong quá khứ. Việc ngắn xen vào dùng quá khứ đơn: "
                "I was driving to work when my motorbike broke down. While + việc dài: While I was waiting, it started to rain.",
                "g15-past-continuous", [
            fill("I ___ (drive) to work when the accident happened.", ["was driving"], "Việc đang diễn ra → was driving.", G15),
            fill("They ___ (wait) for the bus when it started to rain.", ["were waiting"], "They → were + waiting.", G15),
            mc("While I ___ a shower, the phone rang.", ["was having", "had", "have"], 0, "while + việc dài → was having.", G15),
            mc("I was cooking ___ the lights went out.", ["when", "while", "during"], 0, "Việc ngắn xen vào → when.", G15),
            error_correction("We was watching TV when you called.", 1, ["were"], "We → were.", G15),
            reorder("What were you doing at eight last night?", "Câu hỏi: What + were + you + V-ing…?", G15),
            fill("I ___ (leave) home at 7:30 and caught the bus.", ["left"], "Ôn quá khứ đơn: leave → left (việc xảy ra trọn vẹn).", G8),
        ]),
        listening(k, "Vì sao đến muộn?", [
            ("A", "Linh! It's nearly ten. What happened?"),
            ("B", "I'm so sorry, Ms Hoa. It was a terrible morning."),
            ("A", "Did you oversleep?"),
            ("B", "No, I left home at seven thirty, as usual. I was riding along Lang Road when my motorbike broke down."),
            ("A", "Oh no. What did you do?"),
            ("B", "At first, I tried to start it again, but it didn't work. So I pushed it to a repair shop."),
            ("A", "Was it far?"),
            ("B", "About one kilometre. And while I was pushing it, it started to rain."),
            ("A", "That's why you're wet! Why didn't you call?"),
            ("B", "My phone battery was dead. Luckily, the mechanic lent me his phone, but your number was in my phone."),
            ("A", "So how did you get here in the end?"),
            ("B", "The mechanic fixed the motorbike in twenty minutes. It was only a small problem with the engine."),
            ("A", "Well, you were lucky. Was it expensive?"),
            ("B", "No, only fifty thousand dong. But I was still pushing it in the rain for half an hour."),
            ("A", "Next time, call reception from someone's phone. The number is on our website."),
            ("B", "You're right. I'm really sorry."),
            ("A", "OK, I understand. Go and dry yourself. The meeting starts in ten minutes."),
        ], [
            mc("Linh rời nhà lúc mấy giờ?", ["7:30", "7:00", "10:00"], 0, "\"I left home at seven thirty, as usual.\"", "listening"),
            mc("Xe máy hỏng khi nào?", ["while she was riding along Lang Road", "while she was parking", "when she arrived at work"], 0, "\"I was riding along Lang Road when my motorbike broke down.\"", "listening"),
            true_false("It was raining when Linh left home.", False, "Trời bắt đầu mưa khi cô ấy đang dắt xe (while I was pushing it).", "listening"),
            mc("Vì sao Linh không gọi điện?", ["Her phone battery was dead.", "She lost her phone.", "She didn't know the number."], 0, "\"My phone battery was dead.\"", "listening"),
            mc("Suy luận: Ms Hoa phản ứng thế nào?", ["She understands and is not angry.", "She is very angry.", "She tells Linh to go home."], 0,
               "Suy luận từ \"OK, I understand. Go and dry yourself.\"", "listening"),
            weak_was(k + "2", "I was riding along Lang Road.", "/aɪ wəz ˈraɪdɪŋ əˈlɔːŋ læŋ roʊd/"),
        ]),
        reading("Email xin lỗi vì đến muộn", "Subject: Sorry about this morning. Dear Ms Hoa, I am writing to say sorry again for arriving late this morning. "
                "I want to explain what happened. I left home at the usual time. I was riding to work along Lang Road when my motorbike suddenly "
                "stopped. At first, I thought it was out of petrol, but the tank was half full. I pushed it to a small repair shop about one "
                "kilometre away. While I was pushing it, it started to rain, and I didn't have a raincoat. The mechanic was very kind. He fixed "
                "the problem in twenty minutes, and he only charged me fifty thousand dong. Unfortunately, my phone battery was dead, so I couldn't "
                "call you. I know the meeting with the client was important, and I am sorry that I missed the first part. I read the notes from the meeting, "
                "and I can send the client the report this afternoon. I will charge my phone every night from now on. "
                "Best regards, Linh", [
            mc("Lúc đầu Linh nghĩ xe bị làm sao?", ["It was out of petrol.", "It had a flat tire.", "The battery was dead."], 0, "\"At first, I thought it was out of petrol\"", "reading"),
            mc("Thợ sửa xe mất bao lâu?", ["twenty minutes", "one hour", "ten minutes"], 0, "\"He fixed the problem in twenty minutes\"", "reading"),
            true_false("Linh had a raincoat.", False, "\"I didn't have a raincoat.\"", "reading"),
            true_false("The repair was very expensive.", False, "Chỉ 50.000 đồng (only fifty thousand dong).", "reading"),
            mc("Linh hứa sẽ làm gì?", ["charge her phone every night", "buy a new motorbike", "take the bus to work"], 0, "\"I will charge my phone every night from now on.\"", "reading"),
        ]),
        speaking(["I was riding to work when my motorbike broke down.", "While I was pushing it, it started to rain.",
                  "Luckily, the mechanic was very kind."]),
    ]))

# L3 Describing a holiday ------------------------------------------------------------
k = lesson("l3")
lessons.append(a2_lesson(
    "a2-w1-l3-describing-a-holiday", "Describing a holiday",
    "Kể về một kỳ nghỉ: đi đâu, thời tiết, chuyện gì xảy ra. Ngữ pháp: quá khứ tiếp diễn để tả bối cảnh, quá khứ đơn để kể sự việc.",
    [
        pronunciation("Trọng âm từ 3 âm tiết trở lên", "Từ dài có một âm tiết nhấn mạnh, các âm tiết khác lướt nhanh, thường là /ə/: "
                      "HOL-i-day, va-CA-tion, BEAU-ti-ful, un-for-GET-ta-ble.", ["ə"], [
            stress(k + "1", "holiday", ["hol", "i", "day"], 0, "HOL-i-day: nhấn âm đầu.", STRESS),
            stress(k + "2", "vacation", ["va", "ca", "tion"], 1, "va-CA-tion: nhấn âm giữa; 'va', 'tion' đọc /ə/.", STRESS),
            stress(k + "3", "unforgettable", ["un", "for", "get", "ta", "ble"], 2, "un-for-GET-ta-ble: nhấn âm thứ ba.", STRESS),
            stress(k + "4", "photograph", ["pho", "to", "graph"], 0, "PHO-to-graph: nhấn âm đầu (khác pho-TOG-ra-pher).", STRESS),
            word_to_ipa(k + "1", "adventure", ["/ədˈventʃər/", "/ˈædventʃər/", "/ædvenˈtʃʊr/"], 0, "ad-VEN-ture: nhấn âm giữa, 'ad' đọc /əd/.", STRESS),
        ]),
        vocabulary("Kỳ nghỉ", ["a2-sightseeing", "a2-explore", "a2-amazing", "a2-unforgettable", "a2-memorable", "a2-exhausted",
                               "a2-souvenir", "a2-local", "a2-view", "a2-crowded", "a2-shine", "a2-at-first"], [
            mc("\"Go sightseeing\" nghĩa là gì?", ["đi tham quan", "đi mua sắm", "đi bơi"], 0, "sightseeing = đi thăm các điểm nổi tiếng.", "vocab:holiday"),
            mc("\"We were exhausted\" nghĩa là gì?", ["Chúng tôi kiệt sức.", "Chúng tôi rất vui.", "Chúng tôi bị lạc."], 0, "exhausted = rất, rất mệt.", "vocab:holiday"),
            mc("Từ trái nghĩa với 'crowded'", ["quiet", "amazing", "local"], 0, "crowded (đông đúc) ↔ quiet (vắng, yên tĩnh).", "vocab:holiday"),
            mc("\"An unforgettable trip\" là chuyến đi thế nào?", ["khó quên", "dễ quên", "bị quên đồ"], 0, "un + forget + able: không thể quên.", "vocab:holiday"),
        ]),
        grammar("Tả bối cảnh và kể sự việc",
                "Mở đầu câu chuyện bằng quá khứ tiếp diễn để tả bối cảnh (The sun was shining. People were swimming.), "
                "rồi dùng quá khứ đơn cho các sự việc chính (Then we saw a dolphin.).",
                "g15-past-continuous", [
            fill("The sun ___ (shine) and children were playing on the beach.", ["was shining"], "Tả bối cảnh → was shining.", G15),
            mc("We were walking in the old town when we ___ an old friend.", ["met", "were meeting", "meet"], 0, "Việc ngắn xen vào → quá khứ đơn: met.", G15),
            fill("What ___ you doing when the storm started?", ["were"], "you → were.", G15),
            error_correction("While we were swim, a big wave came.", 3, ["swimming"], "were + V-ing: swimming.", G15),
            mc("It ___ when we arrived in Sa Pa.", ["was snowing", "snowed every day", "is snowing"], 0, "Bối cảnh lúc đến nơi → was snowing.", G15),
            translate("Khi chúng tôi đến, trời đang mưa.", ["When we arrived, it was raining.", "It was raining when we arrived."], "Việc ngắn (arrived) + bối cảnh (was raining).", G15),
            fill("We ___ (take) a lot of photos in Hoi An.", ["took"], "Ôn quá khứ đơn: take → took.", G8),
        ]),
        listening(k, "Kỳ nghỉ ở Phú Quốc", [
            ("A", "Welcome back, Lan! How was Phu Quoc?"),
            ("B", "Amazing, but not exactly as we planned."),
            ("A", "Why? What happened?"),
            ("B", "Well, on the first two days it was raining all the time. We couldn't go to the beach."),
            ("A", "Oh no. So what did you do?"),
            ("B", "We visited a pepper farm and a fish sauce factory. The smell was terrible, but it was interesting."),
            ("A", "And the beach?"),
            ("B", "On the third day the sun was shining, so we took a boat trip to the small islands."),
            ("A", "Lovely. Did you swim?"),
            ("B", "Yes! We were swimming near the boat when we saw a group of dolphins."),
            ("A", "Really? Did you take a photo?"),
            ("B", "No, I was too excited. My husband was laughing because I forgot my camera."),
            ("A", "What about the food?"),
            ("B", "Wonderful. We ate seafood every evening at the night market."),
            ("A", "And the hotel?"),
            ("B", "It was fine, but the air conditioner was very noisy. We were sleeping badly for the first two nights."),
            ("A", "Would you go back?"),
            ("B", "Definitely. But next time, in the dry season!"),
        ], [
            mc("Hai ngày đầu thời tiết thế nào?", ["It was raining.", "It was very hot.", "It was windy."], 0, "\"on the first two days it was raining all the time\"", "listening"),
            mc("Họ làm gì khi trời mưa?", ["visited a pepper farm and a factory", "stayed in the hotel", "went shopping"], 0, "\"We visited a pepper farm and a fish sauce factory.\"", "listening"),
            mc("Họ thấy cá heo khi nào?", ["while they were swimming", "while they were eating", "when they arrived"], 0, "\"We were swimming near the boat when we saw a group of dolphins.\"", "listening"),
            true_false("Lan took a photo of the dolphins.", False, "\"No, I was too excited.\"", "listening"),
            mc("Suy luận: Lan cảm thấy thế nào về chuyến đi?", ["Happy, although the weather was bad at first.", "Disappointed because of the rain.", "Bored."], 0,
               "Suy luận: \"Amazing, but not exactly as we planned.\"", "listening"),
            weak_was(k + "3", "The sun was shining.", "/ðə sʌn wəz ˈʃaɪnɪŋ/"),
        ]),
        reading("Đánh giá chuyến tour", "Review: Two days in Ha Long Bay ★★★★☆. We booked this two-day cruise in October. When we arrived at the "
                "harbour, it was raining and the sky was grey, so at first we were disappointed. The boat was clean and the cabins were "
                "comfortable. On the first afternoon, while we were having lunch, the rain stopped and the sun came out. The views were amazing. "
                "We went kayaking through a cave and explored a small beach. In the evening the crew taught us how to make spring rolls. "
                "The food was excellent, especially the seafood. The only problem was the noise: a group of young people were singing "
                "karaoke until midnight. On the second morning we got up early to do tai chi on the deck. It was very peaceful. "
                "After breakfast we visited a floating village, where the guide told us how families used to live on the water. "
                "I recommend this cruise, but bring earplugs!", [
            mc("Thời tiết khi họ đến bến cảng thế nào?", ["It was raining.", "It was sunny.", "It was snowing."], 0, "\"When we arrived at the harbour, it was raining\"", "reading"),
            mc("Trời tạnh mưa khi nào?", ["while they were having lunch", "while they were sleeping", "on the second morning"], 0, "\"while we were having lunch, the rain stopped\"", "reading"),
            true_false("The crew taught them to make spring rolls.", True, "\"the crew taught us how to make spring rolls\"", "reading"),
            mc("Vấn đề duy nhất là gì?", ["the noise from karaoke", "the food", "the dirty cabins"], 0, "\"The only problem was the noise\"", "reading"),
            mc("Vì sao người viết khuyên mang nút tai?", ["Other guests sang karaoke late.", "The engine was loud.", "The crew talked all night."], 0, "Có người hát karaoke đến nửa đêm.", "reading"),
        ]),
        speaking(["On the first two days it was raining all the time.", "We were swimming when we saw some dolphins.",
                  "It was an unforgettable holiday."]),
    ]))

# L4 Lost property -------------------------------------------------------------------
k = lesson("l4")
lessons.append(a2_lesson(
    "a2-w1-l4-lost-property", "Lost property",
    "Báo mất đồ: mất ở đâu, lúc đang làm gì, đồ trông thế nào, bên trong có gì. Ngữ pháp: quá khứ tiếp diễn + when.",
    [
        pronunciation("/ə/ trong từ chức năng", "Các từ nhỏ không nhấn trong câu đọc /ə/: a /ə/, of /əv/, to /tə/, and /ən/, for /fər/. "
                      "'a black bag with a red label' → /ə ˈblæk ˈbæɡ wɪð ə ˈred ˈleɪbəl/.", ["ə", "weak"], [
            connected_gap_fill(k + "1", "It's a black bag with a red label.", "It's {{1}} black bag with {{2}} red label.", {"1": ["a"], "2": ["a"]},
                               "/ɪts ə ˈblæk ˈbæɡ wɪð ə ˈred ˈleɪbəl/", "weak", "a đọc yếu /ə/, rất ngắn."),
            connected_gap_fill(k + "2", "There was a pair of glasses in it.", "There {{1}} a pair {{2}} glasses in it.", {"1": ["was"], "2": ["of"]},
                               "/ðər wəz ə ˈper əv ˈɡlæsɪz ɪn ɪt/", "weak", "was → /wəz/, of → /əv/."),
            ipa_to_word("/ˈleɪbəl/", ["label", "level", "table"], 0, "label /ˈleɪbəl/: âm thứ hai /ə/.", SCHWA),
            stress(k + "1", "umbrella", ["um", "brel", "la"], 1, "um-BREL-la: nhấn âm giữa; 'um', 'la' đọc /ə/.", STRESS),
        ]),
        vocabulary("Báo mất đồ", ["a2-lost-property", "a2-missing", "a2-label", "a2-handle", "a2-zip", "a2-contents",
                                  "a2-wallet", "a2-backpack", "a2-fill-in", "a2-contact-number", "a2-by-mistake", "a2-in-a-hurry"], [
            mc("\"Lost property office\" là nơi nào?", ["phòng đồ thất lạc", "đồn công an", "quầy bán vé"], 0, "lost property = đồ bị mất, người khác nhặt được.", "vocab:lost"),
            mc("\"The contents of the bag\" là gì?", ["đồ bên trong túi", "giá của túi", "nhãn hiệu túi"], 0, "contents = những thứ bên trong.", "vocab:lost"),
            mc("\"Please fill in this form\" nghĩa là gì?", ["Vui lòng điền vào mẫu đơn này.", "Vui lòng ký vào đây.", "Vui lòng mang theo đơn."], 0, "fill in = điền (mẫu đơn).", "vocab:lost"),
            mc("\"I left it on the train in a hurry\" nghĩa là gì?", ["Tôi vội nên để quên nó trên tàu.", "Tôi chạy theo tàu.", "Tôi mua nó trên tàu."], 0, "in a hurry = vội vàng; leave = để quên.", "vocab:lost"),
        ]),
        grammar("Mất lúc đang làm gì?",
                "Kể lúc mất đồ: I was getting off the train when I dropped my wallet. Hỏi: What were you doing when you lost it? "
                "Tả đồ vật dùng there was / there were: There was a laptop in it.",
                "g15-past-continuous", [
            fill("I ___ (get) off the bus when I dropped my phone.", ["was getting"], "Việc đang diễn ra → was getting.", G15),
            mc("What ___ you doing when you lost it?", ["were", "did", "are"], 0, "Câu hỏi quá khứ tiếp diễn: What were you doing…?", G15),
            fill("Somebody ___ (take) my bag while I was buying a ticket.", ["took"], "Việc ngắn xen vào → took.", G15),
            error_correction("I was sit in the café when I noticed it.", 2, ["sitting"], "was + V-ing: sitting.", G15),
            mc("There ___ two books and a charger in my bag.", ["were", "was", "is"], 0, "Ôn: two books số nhiều → there were.", G8),
            reorder("I was talking on the phone when I left it.", "Việc dài (was talking) + when + việc ngắn (left).", G15),
            translate("Tôi để quên túi khi đang xuống tàu.", ["I left my bag when I was getting off the train.", "I forgot my bag when I was getting off the train."], "leave → left; was getting off.", G15),
        ]),
        listening(k, "Phòng đồ thất lạc ở ga", [
            ("A", "Good morning. Lost property. How can I help?"),
            ("B", "Hi. I think I left my backpack on the train from Hai Phong yesterday."),
            ("A", "OK. What time was the train?"),
            ("B", "It arrived here at four fifteen. I was getting off in a hurry because my phone was ringing."),
            ("A", "I see. Can you describe the backpack?"),
            ("B", "It's dark blue with a grey handle. There's a small label with my name on the zip."),
            ("A", "And the contents?"),
            ("B", "My laptop, a charger, and a pair of glasses in a brown case."),
            ("A", "Let me check. We have three blue backpacks from yesterday. Is this yours?"),
            ("B", "No, mine is smaller. And it hasn't got a front pocket."),
            ("A", "Then it hasn't arrived yet. Please fill in this form with your contact number."),
            ("B", "Sure. Will you call me if somebody brings it?"),
            ("A", "Yes, as soon as it arrives."),
            ("B", "Thanks. Can I ask one more thing? Is there a fee?"),
            ("A", "Twenty thousand dong for each item. You pay when you collect it."),
            ("B", "That's fine. And how long do you keep things?"),
            ("A", "Thirty days. But don't worry. Bags with laptops usually come back quickly."),
        ], [
            numbers(k + "1", "It arrived here at four fifteen.", "Tàu đến lúc mấy giờ?", "TIME", ["4:15", "16:15"], "four fifteen = 4:15."),
            mc("Vì sao anh ấy xuống tàu vội?", ["His phone was ringing.", "He was late for work.", "The train was leaving."], 0, "\"because my phone was ringing\"", "listening"),
            mc("Ba lô màu gì?", ["dark blue with a grey handle", "grey with a blue handle", "black with a red label"], 0, "\"It's dark blue with a grey handle.\"", "listening"),
            true_false("There was a camera in the backpack.", False, "Trong ba lô có laptop, sạc và kính.", "listening"),
            mc("Suy luận: ba lô nhân viên đưa ra có phải của anh ấy không?", ["No, his is smaller and has no front pocket.", "Yes, it is his.", "He isn't sure."], 0,
               "Suy luận: \"No, mine is smaller. And it hasn't got a front pocket.\"", "listening"),
            weak_was(k + "1", "My phone was ringing.", "/maɪ foʊn wəz ˈrɪŋɪŋ/"),
        ]),
        reading("Thông báo của phòng đồ thất lạc", "City Railway Lost Property Office. Did you leave something on one of our trains? Items found on trains "
                "and at stations come to this office within 24 hours. We keep them for 30 days. After that, we give clothes and books to "
                "charity, and we destroy phones and laptops for security reasons. To find your item, come to the office with your ID card, "
                "or fill in the online form on our website. Please describe the item carefully: its colour, size, brand and any labels. "
                "Tell us which train you were on and what time you were travelling. If you lost a wallet or a phone, you must also tell "
                "us what was inside or what the lock screen looks like. Opening hours: Monday to Saturday, 7 a.m. to 7 p.m. "
                "The office is closed on Sundays and public holidays. There is a fee of 20,000 dong for each item.", [
            mc("Đồ thất lạc được giữ bao lâu?", ["30 days", "24 hours", "one week"], 0, "\"We keep them for 30 days.\"", "reading"),
            mc("Sau đó quần áo và sách được xử lý thế nào?", ["They go to charity.", "They are destroyed.", "They are sold."], 0, "\"we give clothes and books to charity\"", "reading"),
            true_false("You can go to the office on Sunday.", False, "\"The office is closed on Sundays\"", "reading"),
            true_false("You must pay to get your item back.", True, "\"There is a fee of 20,000 dong for each item.\"", "reading"),
            mc("Nếu mất điện thoại, bạn phải nói thêm điều gì?", ["what the lock screen looks like", "the price of the phone", "your phone password"], 0, "\"what the lock screen looks like\"", "reading"),
        ]),
        speaking(["I think I left my backpack on the train.", "I was getting off in a hurry.",
                  "It's dark blue with a grey handle."]),
    ]))

# L5 Your last job --------------------------------------------------------------------
k = lesson("l5")
lessons.append(a2_lesson(
    "a2-w1-l5-your-last-job", "Your last job",
    "Kể về công việc cũ: từng làm gì, phụ trách gì, vì sao nghỉ. Ngữ pháp: used to cho công việc hằng ngày trước đây.",
    [
        pronunciation("Trọng âm từ dài về công việc", "Từ chỉ nghề và công việc có nhiều âm tiết: re-SPON-si-ble, ex-PE-ri-ence, ac-COUNT-ant, "
                      "MAN-a-ger. Âm tiết không nhấn đọc nhanh, thường là /ə/.", ["ə"], [
            stress(k + "1", "responsible", ["re", "spon", "si", "ble"], 1, "re-SPON-si-ble: nhấn âm thứ hai.", STRESS),
            stress(k + "2", "experience", ["ex", "pe", "ri", "ence"], 1, "ex-PE-ri-ence: nhấn âm thứ hai.", STRESS),
            stress(k + "3", "manager", ["man", "a", "ger"], 0, "MAN-a-ger: nhấn âm đầu, 'a' và 'ger' đọc /ə/.", STRESS),
            stress(k + "4", "department", ["de", "part", "ment"], 1, "de-PART-ment: nhấn âm giữa.", STRESS),
            word_to_ipa(k + "1", "career", ["/kəˈrɪr/", "/ˈkærɪr/", "/ˈkɑːrɪər/"], 0, "ca-REER: nhấn âm sau, 'ca' đọc /kə/ (khác 'carrier').", SCHWA),
        ]),
        vocabulary("Công việc cũ", ["a2-career", "a2-responsible", "a2-in-charge-of", "a2-employer", "a2-quit", "a2-salary",
                                    "a2-promotion", "a2-shift", "a2-staff", "a2-earn", "a2-retired", "a2-lend"], [
            mc("\"I was in charge of the shop\" nghĩa là gì?", ["Tôi phụ trách cửa hàng.", "Tôi mua cửa hàng.", "Tôi làm ca ở cửa hàng."], 0, "in charge of = phụ trách.", "vocab:work"),
            mc("\"Quit\" một công việc nghĩa là gì?", ["nghỉ việc", "được tuyển", "được thăng chức"], 0, "quit = tự nghỉ việc.", "vocab:work"),
            mc("\"A night shift\" là gì?", ["ca đêm", "chuyến tàu đêm", "giờ làm thêm"], 0, "shift = ca làm việc.", "vocab:work"),
            mc("\"Earn\" nghĩa là gì?", ["kiếm (tiền)", "tiêu (tiền)", "cho mượn (tiền)"], 0, "earn money = kiếm tiền.", "vocab:work"),
        ]),
        grammar("Used to: công việc trước đây",
                "Dùng used to cho việc thường làm ở công việc cũ: I used to work night shifts. Việc xảy ra một lần dùng quá khứ đơn: "
                "I quit in 2022. Đừng dùng used to cho thói quen hiện tại (dùng usually).",
                "g16-used-to", [
            fill("I ___ ___ start work at six in the morning. (từng)", ["used to"], "used to + start.", G16),
            mc("Did you ___ to work at weekends?", ["use", "used", "using"], 0, "Sau did: use to (không có -d).", G16),
            fill("She didn't ___ to earn much at that company.", ["use"], "didn't use to.", G16),
            error_correction("I used to working in a hotel.", 3, ["work"], "used to + động từ nguyên mẫu: work.", G16),
            mc("Now I ___ get up at seven.", ["usually", "used to", "use to"], 0, "Thói quen hiện tại → usually.", G16),
            transform("My boss gave me a lot of freedom. (thói quen cũ)", "Dùng used to", ["My boss used to give me a lot of freedom."], "used to + give.", G16),
            fill("I ___ (quit) that job in 2022.", ["quit"], "Ôn quá khứ đơn: quit → quit (không đổi).", G8),
        ]),
        listening(k, "Nói chuyện với quản lý mới", [
            ("A", "So, Tuan, tell me about your last job."),
            ("B", "I used to work for a hotel in Da Nang. I was a receptionist for three years."),
            ("A", "What were you responsible for?"),
            ("B", "Check-in and check-out, mostly. And I was in charge of the night staff on weekends."),
            ("A", "Did you use to work night shifts?"),
            ("B", "Yes, every second week. That was the hard part. I used to sleep all day."),
            ("A", "Why did you leave?"),
            ("B", "Two reasons. My wife got a job in Hanoi, and I wanted to work in an office."),
            ("A", "Was the salary good?"),
            ("B", "Not bad, but we didn't use to get a bonus. Tourists gave us tips, though."),
            ("A", "And what did you learn there?"),
            ("B", "How to deal with angry customers. That's very useful in customer service."),
            ("A", "Can you give me an example?"),
            ("B", "Once a guest was shouting because his room wasn't ready. I offered him a free drink and found him a better room."),
            ("A", "And was he happy in the end?"),
            ("B", "Very happy. He wrote a great review about me on the hotel website."),
            ("A", "Good. We need people like that."),
        ], [
            mc("Tuấn từng làm gì?", ["a hotel receptionist", "a tour guide", "a night security guard"], 0, "\"I was a receptionist for three years.\"", "listening"),
            numbers(k + "1", "I was a receptionist for three years.", "Tuấn làm lễ tân bao nhiêu năm?", "NUMBER", ["3"], "three years = 3 năm."),
            mc("Anh ấy phụ trách ai vào cuối tuần?", ["the night staff", "the kitchen staff", "the tourists"], 0, "\"I was in charge of the night staff on weekends.\"", "listening"),
            true_false("Tuan used to get a bonus.", False, "\"we didn't use to get a bonus\"", "listening"),
            mc("Suy luận: Tuấn đang xin việc ở mảng nào?", ["customer service", "a hotel in Da Nang", "a tourist company"], 0,
               "Suy luận: \"That's very useful in customer service.\"", "listening"),
            gap_fill(k + "1", "I used to sleep all day.", "I {{1}} {{2}} sleep all day.", {"1": ["used"], "2": ["to"]}, "used to đọc liền /ˈjuːstə/.", "sound:weak"),
        ]),
        reading("Hồ sơ của ứng viên", "Candidate profile: Pham Thi Mai. Mai is 31 and lives in Hanoi. After she graduated from the University of "
                "Commerce in 2016, she used to work as a sales assistant in a large electronics shop. She was responsible for helping "
                "customers choose laptops and phones, and she used to train new staff. In 2019 she got a promotion and became a team leader. "
                "She was in charge of eight people. In 2022 she quit because the shop closed, and she started a small online business "
                "selling handmade bags. She didn't use to have any experience in marketing, but she learned quickly and now has 5,000 "
                "followers. Mai is looking for a full-time job in customer service. She is patient, hard-working and good with people. "
                "Her old manager says she was the most reliable person in the team. In her free time, Mai used to play volleyball, "
                "but now she prefers yoga and cooking.", [
            mc("Năm 2016 Mai làm gì?", ["She graduated from university.", "She got a promotion.", "She started a business."], 0, "\"After she graduated … in 2016\"", "reading"),
            mc("Năm 2019 điều gì xảy ra?", ["She became a team leader.", "She quit her job.", "She moved to Hanoi."], 0, "\"In 2019 she got a promotion and became a team leader.\"", "reading"),
            true_false("Mai quit because she didn't like her boss.", False, "Cô ấy nghỉ vì cửa hàng đóng cửa (the shop closed).", "reading"),
            true_false("Mai used to have experience in marketing.", False, "\"She didn't use to have any experience in marketing\"", "reading"),
            mc("Mai đang tìm việc gì?", ["a full-time job in customer service", "a part-time sales job", "a job in marketing"], 0, "\"looking for a full-time job in customer service\"", "reading"),
        ]),
        speaking(["I used to work for a hotel in Da Nang.", "I was in charge of the night staff.",
                  "I left because my wife got a job in Hanoi."]),
    ]))

# L6 Life events -----------------------------------------------------------------------
k = lesson("l6")
lessons.append(a2_lesson(
    "a2-w1-l6-life-events", "Life events",
    "Những dấu mốc trong đời: sinh ra, tốt nghiệp, kết hôn, chuyển nhà. Ôn quá khứ đơn với động từ bất quy tắc, dùng năm và 'ago'.",
    [
        pronunciation("Đọc năm và ngày tháng", "Năm đọc thành hai cặp số: 1995 = nineteen ninety-five, 2010 = twenty ten, 2008 = two thousand and eight. "
                      "Ngày: the twelfth of May. 'and', 'of' đọc yếu /ən/, /əv/.", ["ə"], [
            numbers(k + "1", "I was born in nineteen ninety-four.", "Năm sinh là năm nào?", "NUMBER", ["1994"], "nineteen ninety-four = 1994."),
            numbers(k + "2", "We got married in twenty eighteen.", "Họ cưới năm nào?", "NUMBER", ["2018"], "twenty eighteen = 2018."),
            numbers(k + "3", "She graduated in two thousand and nine.", "Cô ấy tốt nghiệp năm nào?", "NUMBER", ["2009"], "two thousand and nine = 2009."),
            stress(k + "1", "anniversary", ["an", "ni", "ver", "sa", "ry"], 2, "an-ni-VER-sa-ry: nhấn âm thứ ba.", STRESS),
            stress(k + "2", "graduation", ["grad", "u", "a", "tion"], 2, "grad-u-A-tion: từ đuôi -tion nhấn âm ngay trước nó.", STRESS),
        ]),
        vocabulary("Dấu mốc cuộc đời", ["a2-born", "a2-graduate", "a2-degree", "a2-get-married", "a2-move-house", "a2-leave-school",
                                        "a2-fall-in-love", "a2-retire", "a2-anniversary", "a2-pregnant", "a2-die", "a2-career"], [
            mc("\"Graduate\" nghĩa là gì?", ["tốt nghiệp", "nghỉ hưu", "chuyển nhà"], 0, "graduate from university = tốt nghiệp đại học.", "vocab:life"),
            mc("\"They fell in love in Da Lat\" nghĩa là gì?", ["Họ yêu nhau ở Đà Lạt.", "Họ ngã ở Đà Lạt.", "Họ cưới ở Đà Lạt."], 0, "fall in love (fell) = phải lòng.", "vocab:life"),
            mc("\"Retire\" là gì?", ["nghỉ hưu", "nghỉ phép", "nghỉ ốm"], 0, "retire = thôi làm việc vì đến tuổi.", "vocab:life"),
            mc("\"Our tenth wedding anniversary\" là gì?", ["kỷ niệm mười năm ngày cưới", "đám cưới thứ mười", "mười năm sau đám cưới"], 0, "anniversary = ngày kỷ niệm.", "vocab:life"),
        ]),
        grammar("Ôn: kể dấu mốc bằng quá khứ đơn",
                "Mỗi dấu mốc là một việc xảy ra một lần → quá khứ đơn: I was born in 1994. I left school in 2012. "
                "Nhớ các động từ bất quy tắc: fall → fell, leave → left, meet → met, grow → grew. Hai năm trước = two years ago. "
                "Thói quen trong một giai đoạn → used to: At university, I used to work part-time.",
                "g16-used-to", [
            fill("I ___ (be) born in a small town in 1994.", ["was"], "be born → was born.", G8),
            fill("We ___ (fall) in love at university.", ["fell"], "fall → fell.", G16),
            fill("I ___ (leave) school when I was eighteen.", ["left"], "leave → left.", G16),
            mc("My parents got married thirty years ___.", ["ago", "before", "since"], 0, "Khoảng thời gian tính đến nay → ago.", G8),
            error_correction("She graduate from university in 2019.", 1, ["graduated"], "Quá khứ đơn của động từ thường: graduate → graduated.", G8),
            mc("At university, I ___ work in a café at weekends.", ["used to", "use to", "was"], 0, "Thói quen trong một giai đoạn → used to.", G16),
            translate("Chúng tôi chuyển nhà hai năm trước.", ["We moved house two years ago.", "We moved two years ago."], "move → moved; two years ago.", G8),
        ]),
        listening(k, "Album ảnh cuộc đời", [
            ("A", "Mai, I'm making a photo book for your birthday. Can you check some dates?"),
            ("B", "Sure. Let me see."),
            ("A", "This is you as a baby. You were born in 1994, right?"),
            ("B", "Yes, in Hai Duong. We moved to Hanoi when I was six."),
            ("A", "And this is your graduation. I wrote 2015."),
            ("B", "No, that was in 2016. I studied for four years, not three."),
            ("A", "Oops. And here you are in Da Lat. Is that where you met Long?"),
            ("B", "Yes! We met on a tour in 2017 and fell in love immediately."),
            ("A", "So romantic. And the wedding was in 2019?"),
            ("B", "No, we got married in 2020. It was during the pandemic, so only twenty people came."),
            ("A", "I'll change it. And this one? You're holding a baby."),
            ("B", "That's my son, Bin. He was born in 2021, a year after the wedding."),
            ("A", "And this photo with the boxes?"),
            ("B", "That was when we moved house last year. We were packing for a week!"),
            ("A", "I'll put that one at the end. You've had a busy life!"),
        ], [
            mc("Mai sinh ra ở đâu?", ["in Hai Duong", "in Hanoi", "in Da Lat"], 0, "\"Yes, in Hai Duong.\"", "listening"),
            numbers(k + "4", "No, that was in 2016.", "Mai tốt nghiệp năm nào?", "NUMBER", ["2016"], "twenty sixteen = 2016."),
            mc("Mai gặp Long ở đâu?", ["on a tour in Da Lat", "at university", "at her wedding"], 0, "\"We met on a tour in 2017\"", "listening"),
            true_false("A lot of people came to the wedding.", False, "\"only twenty people came\"", "listening"),
            mc("Suy luận: vì sao chỉ có 20 khách?", ["Because of the pandemic.", "They had no money.", "They didn't invite friends."], 0,
               "Suy luận: \"It was during the pandemic\".", "listening"),
            weak_was(k + "2", "It was during the pandemic.", "/ɪt wəz ˈdʊrɪŋ ðə pænˈdemɪk/"),
        ]),
        reading("Cuộc đời ông tôi", "My grandfather's life. My grandfather was born in 1950 in a village in Ha Nam. His family was very poor, and he "
                "left school when he was twelve to help on the farm. In 1970 he moved to Hanoi and found a job in a factory. He used to work "
                "twelve hours a day, six days a week. In 1975 he met my grandmother at a friend's wedding. They fell in love quickly and got "
                "married a year later. They had four children; my mother was the youngest. In the 1980s my grandfather started a small "
                "bicycle repair shop. It was not easy, but he worked hard, and the shop became popular. He retired in 2010 and gave the shop "
                "to my uncle. Last year my grandparents celebrated their 47th wedding anniversary. All twelve grandchildren came to the party. "
                "My grandfather made a short speech. He said he was lucky because he went to that wedding in 1975.", [
            mc("Vì sao ông thôi học năm 12 tuổi?", ["to help on the farm", "to move to Hanoi", "to work in a factory"], 0, "\"he left school when he was twelve to help on the farm\"", "reading"),
            mc("Ông gặp bà ở đâu?", ["at a friend's wedding", "in the factory", "in the village"], 0, "\"he met my grandmother at a friend's wedding\"", "reading"),
            mc("Ông bà cưới năm nào?", ["1976", "1975", "1970"], 0, "Gặp năm 1975, cưới \"a year later\" → 1976.", "reading"),
            true_false("The writer's mother was the oldest child.", False, "\"my mother was the youngest\"", "reading"),
            true_false("The grandfather still works in the shop.", False, "Ông nghỉ hưu năm 2010 (He retired in 2010).", "reading"),
        ]),
        speaking(["I was born in 1994 in Hai Duong.", "We met on a tour and fell in love.",
                  "My grandfather retired in 2010."]),
    ]))

# L7 A funny story --------------------------------------------------------------------
k = lesson("l7")
lessons.append(a2_lesson(
    "a2-w1-l7-a-funny-story", "A funny story",
    "Kể một chuyện vui: bối cảnh, sự việc, kết thúc. Ngữ pháp: quá khứ tiếp diễn và quá khứ đơn trong một câu chuyện; từ nối at first, then, in the end.",
    [
        pronunciation("Nhịp câu: nhấn từ nội dung, lướt từ chức năng", "Trong câu kể chuyện, từ mang nghĩa (danh từ, động từ chính, tính từ) được nhấn; "
                      "was, were, a, the, to, and đọc yếu /ə/. Nghe nhịp: I was SLEEPing on the BUS when my PHONE RANG.", ["ə", "weak"], [
            heard(k + "1", "I was sleeping on the bus when my phone rang.", ["I was sleeping on the bus when my phone rang.", "I'm sleeping on the bus and my phone rang.", "I slept on the bus when my phone rang."], 0,
                  "was đọc yếu /wəz/ nối vào 'sleeping'.", WEAK),
            weak_was(k + "1", "Everyone was looking at me.", "/ˈevriwʌn wəz ˈlʊkɪŋ ət mi/"),
            connected_gap_fill(k + "1", "We were laughing for ten minutes.", "We {{1}} laughing {{2}} ten minutes.", {"1": ["were"], "2": ["for"]},
                               "/wi wər ˈlæfɪŋ fər ten ˈmɪnɪts/", "weak", "were → /wər/, for → /fər/."),
            stress(k + "1", "embarrassing", ["em", "bar", "rass", "ing"], 1, "em-BAR-rass-ing: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Chuyện vui và cảm xúc", ["a2-embarrassed", "a2-shout", "a2-by-accident", "a2-scared", "a2-fall", "a2-tear",
                                            "a2-shake", "a2-at-first", "a2-in-the-end", "a2-confused", "a2-notice", "a2-cry"], [
            mc("\"I was so embarrassed\" nghĩa là gì?", ["Tôi xấu hổ quá.", "Tôi sợ quá.", "Tôi mệt quá."], 0, "embarrassed = ngượng, xấu hổ.", "vocab:story"),
            mc("\"By accident\" nghĩa là gì?", ["vô tình", "cố ý", "bằng ô tô"], 0, "by accident = không cố ý.", "vocab:story"),
            mc("Quá khứ của 'tear' (xé, rách) là gì?", ["tore", "teared", "torn"], 0, "tear → tore → torn.", G16),
            mc("\"I was confused\" nghĩa là gì?", ["Tôi bối rối.", "Tôi bực mình.", "Tôi tự tin."], 0, "confused = không hiểu chuyện gì.", "vocab:story"),
        ]),
        grammar("Kể một câu chuyện hoàn chỉnh",
                "Bối cảnh: quá khứ tiếp diễn (I was waiting for a taxi). Sự việc chính: quá khứ đơn nối bằng then, suddenly, at first, in the end. "
                "Động từ bất quy tắc hay gặp khi kể chuyện: fall → fell, tear → tore, shake → shook, hit → hit.",
                "g15-past-continuous", [
            fill("I ___ (wait) for a taxi when a man shouted my name.", ["was waiting"], "Bối cảnh → was waiting.", G15),
            fill("Then I ___ (fall) over a bag.", ["fell"], "Sự việc → fell.", G16),
            mc("While she ___, her trousers tore.", ["was dancing", "danced", "dances"], 0, "while + việc dài → was dancing.", G15),
            mc("___, we were scared, but then we laughed.", ["At first", "In the end", "Finally"], 0, "Lúc đầu → At first.", G15),
            error_correction("Everybody were laughing at me.", 1, ["was"], "everybody là số ít → was.", G15),
            reorder("While I was singing, my microphone stopped working.", "While + việc dài, việc ngắn.", G15),
            transform("I was running for the bus. I dropped my phone. (dùng when)", "Nối hai câu bằng when", ["I was running for the bus when I dropped my phone.", "When I was running for the bus, I dropped my phone."], "Việc dài + when + việc ngắn.", G15),
        ]),
        listening(k, "Chuyện ở tiệc công ty", [
            ("A", "OK, Hung, your turn. Tell us something funny."),
            ("B", "Alright. Last year I was at a big wedding in the countryside."),
            ("A", "Whose wedding?"),
            ("B", "My cousin's. Everyone was dancing, and the band was playing very loudly."),
            ("B", "I was carrying a tray of drinks to my uncle's table when a dog ran between my legs."),
            ("A", "Oh no! Did you fall?"),
            ("B", "I fell straight into the cake table. The wedding cake was on the floor."),
            ("A", "You're joking! What did the bride do?"),
            ("B", "At first, she was shouting. I was so embarrassed. Then her grandmother started laughing."),
            ("A", "And everyone laughed?"),
            ("B", "Yes. In the end, we ate the cake from the plates. It was still delicious."),
            ("A", "I don't believe you!"),
            ("B", "It's true. My cousin shows the video at every family party."),
            ("A", "Wait, somebody filmed it?"),
            ("B", "Of course. Somebody is always filming at a wedding. The dog was the star of the video."),
            ("A", "Whose dog was it?"),
            ("B", "Nobody knows! It ate a piece of cake and ran away."),
        ], [
            mc("Câu chuyện xảy ra ở đâu?", ["at his cousin's wedding", "at a company party", "at his uncle's house"], 0, "\"My cousin's.\" — đám cưới em họ.", "listening"),
            mc("Hùng đang làm gì khi con chó chạy qua?", ["carrying a tray of drinks", "dancing", "eating cake"], 0, "\"I was carrying a tray of drinks … when a dog ran between my legs.\"", "listening"),
            true_false("The bride laughed at first.", False, "\"At first, she was shouting.\"", "listening"),
            mc("Ai bắt đầu cười trước?", ["the bride's grandmother", "the bride", "Hung's uncle"], 0, "\"Then her grandmother started laughing.\"", "listening"),
            mc("Suy luận: bây giờ gia đình nghĩ gì về chuyện này?", ["They think it's funny.", "They are still angry.", "They never talk about it."], 0,
               "Suy luận: \"My cousin shows the video at every family party.\"", "listening"),
            weak_was(k + "2", "The band was playing very loudly.", "/ðə bænd wəz ˈpleɪɪŋ ˈveri ˈlaʊdli/"),
        ]),
        reading("Ngày ngượng nhất của tôi", "My most embarrassing day. It happened on my first day at a new company. I was very nervous, so I got "
                "up early and put on my best white shirt. I was having breakfast at a street stall near the office when a motorbike drove "
                "through a big puddle. Dirty water went all over my shirt. I didn't have time to go home, so I bought a cheap T-shirt at the "
                "market. It was bright yellow with a big cartoon duck on it. When I walked into the office, everyone was looking at me. "
                "At first, I wanted to hide under my desk. Then my new manager came over. I was ready to explain, but he just smiled and "
                "said, \"Nice duck!\" Everybody laughed, and suddenly I didn't feel nervous anymore. In the end, the duck T-shirt became a "
                "team joke. Now we all wear funny T-shirts on Fridays. I still have the duck T-shirt, and I wear it every year on my work anniversary.", [
            mc("Vì sao áo sơ mi bị bẩn?", ["A motorbike drove through a puddle.", "She dropped her breakfast.", "It was raining."], 0, "\"a motorbike drove through a big puddle\"", "reading"),
            mc("Cô ấy làm gì khi áo bẩn?", ["bought a T-shirt at the market", "went home to change", "borrowed a shirt"], 0, "\"I bought a cheap T-shirt at the market.\"", "reading"),
            true_false("The manager was angry.", False, "Quản lý chỉ cười và nói \"Nice duck!\"", "reading"),
            mc("Lúc đầu cô ấy muốn làm gì?", ["hide under her desk", "go home", "explain to everyone"], 0, "\"At first, I wanted to hide under my desk.\"", "reading"),
            mc("Bây giờ nhóm làm gì vào thứ Sáu?", ["wear funny T-shirts", "eat breakfast together", "wear white shirts"], 0, "\"Now we all wear funny T-shirts on Fridays.\"", "reading"),
        ]),
        speaking(["I was carrying a tray of drinks when a dog ran between my legs.", "At first, I was so embarrassed.",
                  "In the end, everybody laughed."]),
    ]))

# L8 Witness report -------------------------------------------------------------------
k = lesson("l8")
lessons.append(a2_lesson(
    "a2-w1-l8-witness-report", "Witness report",
    "Làm nhân chứng: tả lại vụ tai nạn hoặc vụ trộm, người đó trông thế nào, mặc gì, đang làm gì. Ngữ pháp: quá khứ tiếp diễn để tả cảnh.",
    [
        pronunciation("Câu hỏi với was / were", "Trong câu hỏi, was / were ở đầu câu vẫn đọc khá nhẹ: Was he wearing a helmet? /wəz i…/. "
                      "Trong câu trả lời ngắn thì đọc mạnh: Yes, he was. /wɑːz/ · No, they weren't. /wɜːrnt/.", ["weak"], [
            heard(k + "1", "Was he wearing a helmet?", ["Was he wearing a helmet?", "Is he wearing a helmet?", "Was she wearing a helmet?"], 0,
                  "Was he → /wəzi/: h bị lướt, nối với was.", WEAK),
            mc("Trả lời ngắn nào đúng cho: Were they driving fast?", ["Yes, they were.", "Yes, they was.", "Yes, they did."], 0, "Were…? → Yes, they were.", G15),
            weak_was(k + "1", "Two men were standing near the gate.", "/tuː men wər ˈstændɪŋ nɪr ðə ɡeɪt/"),
            stress(k + "1", "motorbike", ["mo", "tor", "bike"], 0, "MO-tor-bike: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Nhân chứng", ["a2-witness", "a2-accident", "a2-thief", "a2-steal", "a2-escape", "a2-notice",
                                  "a2-in-his-thirties", "a2-medium-height", "a2-beard", "a2-tattoo", "a2-helmet", "a2-statement"], [
            mc("\"A witness\" là ai?", ["người nhìn thấy sự việc", "kẻ trộm", "cảnh sát"], 0, "witness = nhân chứng.", "vocab:crime"),
            mc("\"He was in his thirties\" nghĩa là gì?", ["Anh ta khoảng 30-39 tuổi.", "Anh ta 13 tuổi.", "Anh ta ở phòng 30."], 0, "in his thirties = độ tuổi ba mươi.", "vocab:crime"),
            mc("Quá khứ của 'steal' là gì?", ["stole", "stealed", "stolen"], 0, "steal → stole → stolen.", G16),
            mc("\"The thief escaped\" nghĩa là gì?", ["Tên trộm đã chạy thoát.", "Tên trộm bị bắt.", "Tên trộm xin lỗi."], 0, "escape = trốn thoát.", "vocab:crime"),
        ]),
        grammar("Tả lại cảnh lúc xảy ra sự việc",
                "Nhân chứng tả cảnh bằng quá khứ tiếp diễn: A man was standing… He was wearing a black jacket. "
                "Sự việc chính bằng quá khứ đơn: He grabbed the bag and ran away. Hỏi: Was he wearing…? What was she doing?",
                "g15-past-continuous", [
            fill("The man ___ (wear) a black jacket and a red cap.", ["was wearing"], "Tả trang phục lúc đó → was wearing.", G15),
            fill("___ the driver using his phone? — Yes, he was.", ["Was"], "Câu hỏi: Was + he + V-ing?", G15),
            mc("Two people ___ across the road when the car came.", ["were walking", "was walking", "walked always"], 0, "Two people → were walking.", G15),
            mc("A man ___ her bag and ran away.", ["grabbed", "was grabbing", "grabs"], 0, "Hành động ngắn, chính → quá khứ đơn.", G15),
            error_correction("The thief was run towards the market.", 3, ["running"], "was + V-ing: running.", G15),
            mc("What ___ the woman doing? — She was waiting for a taxi.", ["was", "did", "were"], 0, "the woman → was.", G15),
            fill("The police ___ (catch) him two hours later.", ["caught"], "Ôn quá khứ đơn: catch → caught.", G8),
        ]),
        listening(k, "Trả lời công an", [
            ("A", "Excuse me, did you see the accident?"),
            ("B", "Yes, I did. I was standing at the bus stop over there."),
            ("A", "Can you tell me what happened?"),
            ("B", "A woman was crossing the road with her shopping. A motorbike was coming very fast from the bridge."),
            ("A", "Was the light red?"),
            ("B", "Yes, it was red for the motorbike. But the driver wasn't looking. I think he was using his phone."),
            ("A", "What happened next?"),
            ("B", "He hit her bag and she fell. Luckily she wasn't badly hurt. But he didn't stop."),
            ("A", "Can you describe him?"),
            ("B", "He was in his twenties, quite slim, and he was wearing a green jacket. He didn't have a helmet."),
            ("A", "Did you notice the number plate?"),
            ("B", "Only part of it. It started with 29. Sorry, it all happened very quickly."),
            ("A", "That's OK. Which way did he go?"),
            ("B", "Towards the market. He was riding very fast between the cars."),
            ("A", "Thank you. Can you come to the police station to make a statement?"),
            ("B", "Now? I was going to a meeting, but I can call my boss and explain."),
        ], [
            mc("Nhân chứng đang ở đâu?", ["at the bus stop", "on the bridge", "in a shop"], 0, "\"I was standing at the bus stop\"", "listening"),
            mc("Người phụ nữ đang làm gì?", ["crossing the road with her shopping", "riding a motorbike", "waiting for the bus"], 0, "\"A woman was crossing the road with her shopping.\"", "listening"),
            true_false("The motorbike driver was wearing a helmet.", False, "\"He didn't have a helmet.\"", "listening"),
            mc("Người lái xe mặc gì?", ["a green jacket", "a black jacket", "a red cap"], 0, "\"he was wearing a green jacket\"", "listening"),
            mc("Suy luận: vì sao người lái xe không dừng ở đèn đỏ?", ["He wasn't paying attention.", "The light was green.", "His brakes broke."], 0,
               "Suy luận: \"the driver wasn't looking… he was using his phone\".", "listening"),
            numbers(k + "1", "It started with 29.", "Biển số bắt đầu bằng số nào?", "NUMBER", ["29"], "twenty-nine = 29."),
        ]),
        reading("Thông báo tìm nhân chứng", "Police appeal: Did you see this robbery? On Tuesday evening, at about 8:30 p.m., a woman was walking "
                "home along Tran Hung Dao Street when a man on a motorbike stole her handbag. She was talking on her phone and did not see him "
                "coming. The man grabbed the bag and drove towards Hoan Kiem Lake. The bag contained a wallet, an ID card and the keys to her "
                "flat. The woman fell and hurt her arm. A taxi driver stopped to help her and called the police. The thief was in his thirties "
                "and of medium height. He was wearing a dark grey hoodie and had a tattoo on his left hand. The motorbike was a red scooter. "
                "If you were in the area and noticed anything, please contact the Hoan Kiem police station on 024 3825 5555. "
                "You do not have to give your name. Please also check any videos on your phone or dashcam from that evening.", [
            mc("Vụ cướp xảy ra lúc mấy giờ?", ["about 8:30 p.m.", "about 8:30 a.m.", "about 10 p.m."], 0, "\"at about 8:30 p.m.\"", "reading"),
            mc("Người phụ nữ đang làm gì khi bị giật túi?", ["talking on her phone", "waiting for a taxi", "riding a motorbike"], 0, "\"She was talking on her phone\"", "reading"),
            true_false("The woman was not hurt.", False, "\"The woman fell and hurt her arm.\"", "reading"),
            mc("Đặc điểm nào giúp nhận ra tên trộm?", ["a tattoo on his left hand", "a beard", "a green jacket"], 0, "\"had a tattoo on his left hand\"", "reading"),
            true_false("You must give your name if you call the police.", False, "\"You do not have to give your name.\"", "reading"),
        ]),
        speaking(["I was standing at the bus stop.", "The driver was using his phone.",
                  "He was wearing a green jacket and he didn't have a helmet."]),
    ]))

# L9 Catching up with an old friend ----------------------------------------------------
k = lesson("l9")
lessons.append(a2_lesson(
    "a2-w1-l9-catching-up", "Catching up with an old friend",
    "Gặp lại bạn cũ: nhắc chuyện ngày xưa, kể chuyện sau khi ra trường. Ôn used to, quá khứ tiếp diễn và quá khứ đơn.",
    [
        pronunciation("Nối âm: used to, did you, was it", "Khi nói nhanh: used to → /ˈjuːstə/, did you → /ˈdɪdʒə/, what did you → /wʌdɪdʒə/. "
                      "Hãy viết đầy đủ khi chép chính tả.", ["weak", "linking"], [
            connected_dictation(k + "1", "Did you use to play football?", "/ˈdɪdʒə ˈjuːstə pleɪ ˈfʊtbɔːl/", "weak",
                                "did you → /ˈdɪdʒə/, use to → /ˈjuːstə/."),
            connected_dictation(k + "2", "What did you do after school?", "/ˈwʌdɪdʒə duː ˈæftər skuːl/", "linking",
                                "what did you → /ˈwʌdɪdʒə/: các từ nối liền thành một khối."),
            heard(k + "1", "We used to sit next to each other.", ["We used to sit next to each other.", "We use to sit next to each other.", "We used to sit next to her."], 0,
                  "each other → /iːtʃ ˈʌðər/; used to → /ˈjuːstə/.", WEAK),
            stress(k + "1", "remember", ["re", "mem", "ber"], 1, "re-MEM-ber: nhấn âm giữa.", STRESS),
        ]),
        vocabulary("Gặp lại bạn cũ", ["a2-lose-touch", "a2-keep-in-touch", "a2-close-friend", "a2-these-days", "a2-at-that-time",
                                      "a2-recently", "a2-in-the-past", "a2-grow-up", "a2-childhood", "a2-make-friends", "a2-get-on-with", "a2-get-married"], [
            mc("\"We lost touch after school\" nghĩa là gì?", ["Chúng tôi mất liên lạc sau khi ra trường.", "Chúng tôi chia tay sau giờ học.", "Chúng tôi chạm tay nhau."], 0, "lose touch = mất liên lạc.", "vocab:friends"),
            mc("\"These days\" nghĩa là gì?", ["dạo này, ngày nay", "những ngày đó", "mấy hôm trước"], 0, "these days = bây giờ (so với trước).", "vocab:friends"),
            mc("\"At that time\" nghĩa là gì?", ["hồi đó", "đúng giờ", "lúc này"], 0, "at that time = vào thời điểm đó (quá khứ).", "vocab:friends"),
            mc("\"I get on well with him\" nghĩa là gì?", ["Tôi hợp với anh ấy.", "Tôi lên xe với anh ấy.", "Tôi thắng anh ấy."], 0, "get on with = hòa hợp.", "vocab:friends"),
        ]),
        grammar("Ôn tập: hồi đó và bây giờ",
                "Hồi đó (thói quen): used to. Một việc đã xảy ra: quá khứ đơn. Bối cảnh lúc một việc xảy ra: quá khứ tiếp diễn. "
                "Bây giờ: hiện tại đơn (These days I work in…).",
                "g16-used-to", [
            fill("We ___ ___ sit next to each other in class. (từng)", ["used to"], "Thói quen hồi đó → used to.", G16),
            fill("I ___ (study) in Japan when I heard the news.", ["was studying"], "Bối cảnh → was studying.", G15),
            mc("___ you use to have long hair?", ["Did", "Were", "Do"], 0, "Did you use to…?", G16),
            mc("These days I ___ for a bank.", ["work", "used to work", "was working"], 0, "Bây giờ → hiện tại đơn.", G16),
            error_correction("We didn't used to like each other.", 2, ["use"], "didn't + use to.", G16),
            error_correction("What was you doing in 2020?", 1, ["were"], "you → were.", G15),
            translate("Hồi đó chúng tôi từng đi học bằng xe đạp.", ["At that time we used to go to school by bike.", "We used to go to school by bike at that time.", "At that time we used to cycle to school."], "used to + go.", G16),
        ]),
        listening(k, "Gặp lại sau mười năm", [
            ("A", "Linh? Is that you? It's been ten years!"),
            ("B", "Hoang! Oh my god. You look so different. You used to have long hair!"),
            ("A", "Ha, yes. I cut it when I started working. So what are you doing these days?"),
            ("B", "I'm a nurse at Bach Mai Hospital. And you?"),
            ("A", "I'm an engineer. I was working in Japan for five years, but I came back last year."),
            ("B", "Wow. Do you remember our English teacher, Mr Thanh?"),
            ("A", "Of course! He used to give us so much homework."),
            ("B", "And you used to copy mine every morning!"),
            ("A", "No, I didn't! Well, maybe once or twice. Hey, do you remember the school trip to Ha Long?"),
            ("B", "Yes! You fell into the water while you were taking a photo."),
            ("A", "I still have that photo. Why did we lose touch?"),
            ("B", "I don't know. Let's keep in touch this time. Give me your number."),
            ("A", "Sure. Are you still in touch with anyone from our class?"),
            ("B", "Only Mai. She was living in Saigon, but she came back to Hanoi recently."),
            ("A", "Let's all meet up one weekend."),
        ], [
            mc("Trước đây Hoàng có đặc điểm gì?", ["He had long hair.", "He wore glasses.", "He was very tall."], 0, "\"You used to have long hair!\"", "listening"),
            mc("Bây giờ Linh làm nghề gì?", ["a nurse", "an engineer", "a teacher"], 0, "\"I'm a nurse at Bach Mai Hospital.\"", "listening"),
            numbers(k + "1", "I was working in Japan for five years.", "Hoàng làm ở Nhật bao nhiêu năm?", "NUMBER", ["5"], "five years = 5 năm."),
            mc("Hoàng bị rơi xuống nước khi nào?", ["while he was taking a photo", "while he was swimming", "when he was copying homework"], 0, "\"You fell into the water while you were taking a photo.\"", "listening"),
            mc("Suy luận: Hoàng có thật sự chép bài của Linh không?", ["Yes, sometimes.", "No, never.", "Only in Japan."], 0,
               "Suy luận: \"No, I didn't! Well, maybe once or twice.\" — có chép vài lần.", "listening"),
        ]),
        reading("Tin nhắn sau buổi gặp", "Hi Hoang! It was so good to see you yesterday. I was walking home after work when I suddenly remembered "
                "something: the old photos from our school trip! I looked in my mum's house last night and found a box of them. There's one "
                "of you in the water at Ha Long, and you're still holding your camera. I also found a photo of our whole class with Mr Thanh. "
                "He was wearing that funny brown hat. Do you remember? He used to wear it every Monday. I was talking to Mai on the phone "
                "this morning, and she says Mr Thanh retired last year. He lives near West Lake now. What do you think about visiting him "
                "together next month? Mai and Duc want to come too. We could take him some flowers and show him the photos. "
                "Let me know when you're free. And please don't lose my number again! Linh", [
            mc("Linh tìm thấy ảnh ở đâu?", ["at her mum's house", "on her phone", "at Mr Thanh's house"], 0, "\"I looked in my mum's house last night\"", "reading"),
            mc("Thầy Thanh thường đội mũ nâu khi nào?", ["every Monday", "on school trips", "every day"], 0, "\"He used to wear it every Monday.\"", "reading"),
            true_false("Mr Thanh still teaches at the school.", False, "\"Mr Thanh retired last year.\"", "reading"),
            mc("Linh đề nghị làm gì?", ["visit Mr Thanh together", "go on a trip to Ha Long", "make a photo book"], 0, "\"visiting him together next month\"", "reading"),
            mc("Ai biết tin thầy nghỉ hưu và kể cho Linh?", ["Mai", "Duc", "Hoang"], 0, "\"I was talking to Mai… she says Mr Thanh retired\"", "reading"),
        ]),
        speaking(["You used to have long hair!", "I was working in Japan for five years.",
                  "Let's keep in touch this time."]),
    ]))

# Checkpoint lesson (week review) ----------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a2-w1-review", "title": "Week 1 review", "estimatedMinutes": 30,
    "description": "Ôn tập tuần 1: quá khứ tiếp diễn + when / while, used to, động từ bất quy tắc, kể chuyện, mất đồ và nhân chứng.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 1",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý, có một trục trặc cần xử lý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 2 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a2-w1-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "PRONUNCIATION"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("I ___ (cook) dinner when the power went off.", ["was cooking"], "Việc đang diễn ra → was cooking.", G15),
            fill("While they ___ (sleep), somebody stole their car.", ["were sleeping"], "They → were sleeping.", G15),
            mc("I was reading ___ the doorbell rang.", ["when", "while", "during"], 0, "Việc ngắn xen vào → when.", G15),
            fill("We ___ ___ go swimming in the river every summer. (từng)", ["used to"], "used to + go.", G16),
            mc("Did your parents ___ to live in the countryside?", ["use", "used", "using"], 0, "Did … use to.", G16),
            fill("Someone ___ (steal) my wallet on the bus.", ["stole"], "steal → stole.", G16),
            fill("The little boy ___ (fall) off the swing.", ["fell"], "fall → fell.", G16),
            error_correction("She was drive too fast when the police stopped her.", 2, ["driving"], "was + V-ing: driving.", G15),
            error_correction("I didn't used to drink coffee.", 2, ["use"], "didn't use to.", G16),
            reorder("What were you doing when the accident happened?", "What + were + you + V-ing + when…?", G15),
            translate("Hồi nhỏ tôi từng sợ chó.", ["I used to be afraid of dogs when I was a child.", "When I was a child, I used to be scared of dogs.", "I used to be scared of dogs as a child."], "used to + be afraid of.", G16),
            weak_was(k + "1", "It was snowing when we arrived.", "/ɪt wəz ˈsnoʊɪŋ wen wi əˈraɪvd/"),
            stress(k + "1", "unfortunately", ["un", "for", "tu", "nate", "ly"], 1, "un-FOR-tu-nate-ly: nhấn âm thứ hai.", STRESS),
        ],
    }],
})

# AI role-play (Task D13): one scenario per situation lesson.
ROLE_PLAYS = {
    "a2-w1-l1-your-childhood": "a2-w1-your-childhood",
    "a2-w1-l2-telling-what-happened": "a2-w1-telling-what-happened",
    "a2-w1-l3-describing-a-holiday": "a2-w1-describing-a-holiday",
    "a2-w1-l4-lost-property": "a2-w1-lost-property",
    "a2-w1-l5-your-last-job": "a2-w1-your-last-job",
    "a2-w1-l6-life-events": "a2-w1-life-events",
    "a2-w1-l7-a-funny-story": "a2-w1-a-funny-story",
    "a2-w1-l8-witness-report": "a2-w1-witness-report",
    "a2-w1-l9-catching-up": "a2-w1-catching-up",
}

finish(lessons, {
    "slug": "a2-week-1", "title": "Week 1 · Past and Stories", "track": "CORE", "orderIndex": 1,
    "description": "Tuổi thơ, kể chuyện đã xảy ra, kỳ nghỉ, báo mất đồ, công việc cũ, dấu mốc cuộc đời, chuyện vui, làm nhân chứng và gặp lại bạn cũ. "
                   "Ngữ pháp: quá khứ tiếp diễn + when / while, used to và động từ bất quy tắc.",
    "icon": "book-open", "emoji": "📖", "color": "indigo",
}, ROLE_PLAYS)
