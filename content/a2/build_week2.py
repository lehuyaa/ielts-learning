"""Authoring source for A2 Week 2 · Experiences (Task D15).

Grammar: G17 present perfect: ever / never, just / already / yet, been / gone
· spiral review of G8 past simple and G15 past continuous. Sounds: contractions
I've, she's, hasn't · weak have / has and h-dropping (connected speech) ·
/v/ at the end of I've / we've. Helpers: content/a1/lesson_kit.py (level A2).

Usage (from content/a2):
    python3 build_week2.py [--vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json]
Outputs: week-2.json, audio_manifest_week-2.tsv
"""
import os
import sys

sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: E402,F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week  # noqa: E402

start_week(
    2,
    dialogue_voices={"l1": "MF", "l2": "FF", "l3": "FM", "l4": "MF", "l5": "FM",
                     "l6": "FM", "l7": "MF", "l8": "FM", "l9": "MF"},
    reading_genres={"l1": "ARTICLE", "l2": "MESSAGE", "l3": "REVIEW", "l4": "REVIEW", "l5": "SCHEDULE",
                    "l6": "MESSAGE", "l7": "EMAIL", "l8": "NOTICE", "l9": "MESSAGE"},
    level="A2",
)

G8 = "grammar:g8-past-simple"
G15 = "grammar:g15-past-continuous"
G17 = "grammar:g17-present-perfect"
CONTRACT = "sound:contract"
HDROP = "sound:h-drop"
STRESS = "stress"
LESSON_MINUTES = 75
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


def contraction(key, sentence, ipa, note):
    """Dictation of a sentence with a contraction (I've, she's, hasn't…)."""
    return connected_dictation(key, sentence, ipa, "contract", note)


def a2_lesson(slug, title, description, activities):
    return {"slug": slug, "title": title, "description": description,
            "estimatedMinutes": LESSON_MINUTES, "activities": activities}


# L1 Travel experiences -------------------------------------------------------------
k = lesson("l1")
lessons.append(a2_lesson(
    "a2-w2-l1-travel-experiences", "Travel experiences",
    "Hỏi và kể kinh nghiệm du lịch: bạn đã từng đến đâu, chưa bao giờ làm gì. Ngữ pháp: hiện tại hoàn thành với ever / never, been to.",
    [
        pronunciation("Dạng rút gọn I've, you've, we've", "Khi nói, have sau chủ ngữ gần như luôn rút gọn: I have → I've /aɪv/, we have → we've /wiːv/. "
                      "Âm /v/ cuối rất nhẹ, phải nghe kỹ: I've been ≠ I been. Câu hỏi Have you ever…? đọc 'həv yə ˈevər'.", ["contract", "v"], [
            heard(k + "1", "I've been to Japan twice.", ["I've been to Japan twice.", "I been to Japan twice.", "I went to Japan twice."], 0,
                  "I've → /aɪv/: âm /v/ nhỏ nhưng có.", CONTRACT),
            heard(k + "2", "We've never been abroad.", ["We've never been abroad.", "We never been abroad.", "We were never abroad."], 0,
                  "We've → /wiːv/.", CONTRACT),
            contraction(k + "1", "Have you ever been to Thailand?", "/həv jə ˈevər bɪn tə ˈtaɪlænd/",
                        "Have đầu câu hỏi đọc yếu /həv/, you → /jə/."),
            stress(k + "1", "destination", ["des", "ti", "na", "tion"], 2, "des-ti-NA-tion: nhấn âm trước -tion.", STRESS),
            stress(k + "2", "experience", ["ex", "pe", "ri", "ence"], 1, "ex-PE-ri-ence: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Kinh nghiệm du lịch", ["a2-experience", "a2-abroad", "a2-destination", "a2-adventure", "a2-explore", "a2-ever",
                                           "a2-journey", "a2-flight", "a2-unforgettable", "a2-recommend", "a2-worth", "a2-backpack"], [
            mc("\"Have you ever been abroad?\" nghĩa là gì?", ["Bạn đã bao giờ ra nước ngoài chưa?", "Bạn có muốn ra nước ngoài không?", "Bạn đang ở nước ngoài à?"], 0, "ever = đã bao giờ; abroad = nước ngoài.", G17),
            mc("\"It's worth a visit\" nghĩa là gì?", ["Đáng để ghé thăm.", "Tốn tiền để thăm.", "Không nên đến."], 0, "worth = đáng (làm gì).", "vocab:travel"),
            mc("\"Destination\" là gì?", ["điểm đến", "điểm xuất phát", "chuyến bay"], 0, "destination = nơi bạn đi đến.", "vocab:travel"),
            mc("Từ nào gần nghĩa với 'travel around a place to learn about it'?", ["explore", "rent", "land"], 0, "explore = khám phá.", "vocab:travel"),
        ]),
        grammar("Hiện tại hoàn thành: ever, never, been to",
                "have / has + V3 để nói kinh nghiệm, không nói thời điểm: I've been to Laos. She has never flown. Hỏi: Have you ever + V3…? "
                "Trả lời: Yes, I have. / No, I haven't. Nếu nói thời điểm cụ thể, chuyển sang quá khứ đơn: I went there in 2019.",
                "g17-present-perfect", [
            fill("Have you ever ___ (be) to Singapore?", ["been"], "be → been.", G17),
            fill("I have never ___ (eat) durian.", ["eaten"], "eat → eaten.", G17),
            mc("___ she ever travelled alone?", ["Has", "Have", "Did"], 0, "she → Has.", G17),
            mc("Have you ever tried snake wine? — No, I ___.", ["haven't", "didn't", "don't"], 0, "Trả lời ngắn: No, I haven't.", G17),
            error_correction("I have went to Bangkok twice.", 2, ["been"], "have + V3: go → been / gone.", G17),
            error_correction("Has you ever seen snow?", 0, ["Have"], "you → Have.", G17),
            fill("I ___ (go) to Laos in 2019. It was great.", ["went"], "Ôn: có năm cụ thể → quá khứ đơn: went.", G8),
        ]),
        listening(k, "Đồng nghiệp mê du lịch", [
            ("A", "Have you ever been abroad, Hien?"),
            ("B", "Yes, I've been to Thailand and Korea. What about you, Daniel?"),
            ("A", "Oh, I've been to about thirty countries. I love travelling."),
            ("B", "Thirty! Which one is your favourite?"),
            ("A", "Probably Peru. I went there three years ago and walked to Machu Picchu."),
            ("B", "That sounds amazing. Have you ever been to Laos? It's very close to Vietnam."),
            ("A", "No, I haven't. Is it worth a visit?"),
            ("B", "Definitely. I went to Luang Prabang last year. It's quiet and very beautiful."),
            ("A", "What did you do there?"),
            ("B", "We visited temples, swam under a waterfall and ate a lot of sticky rice."),
            ("A", "I've never tried Lao food. Is it spicy?"),
            ("B", "Some dishes are very spicy. Have you ever eaten papaya salad?"),
            ("A", "Yes, in Bangkok. I cried for ten minutes!"),
            ("B", "Then be careful in Laos. It's even hotter there."),
            ("A", "OK. I've just decided. Laos is my next destination. Can you recommend a hotel?"),
            ("B", "Sure. I'll send you the name of the guesthouse we stayed at."),
        ], [
            mc("Hiền đã đến những nước nào?", ["Thailand and Korea", "Peru and Laos", "Japan and Korea"], 0, "\"I've been to Thailand and Korea.\"", "listening"),
            numbers(k + "1", "I've been to about thirty countries.", "Daniel đã đến khoảng bao nhiêu nước?", "NUMBER", ["30"], "about thirty = khoảng 30."),
            mc("Daniel đi Peru khi nào?", ["three years ago", "last year", "never"], 0, "\"I went there three years ago\"", "listening"),
            true_false("Daniel has been to Laos.", False, "\"No, I haven't.\"", "listening"),
            mc("Suy luận: Daniel phản ứng thế nào với đồ ăn cay?", ["He finds very spicy food difficult.", "He loves spicy food.", "He has never eaten spicy food."], 0,
               "Suy luận: \"I cried for ten minutes!\" khi ăn gỏi đu đủ.", "listening"),
            contraction(k + "2", "I've never tried Lao food.", "/aɪv ˈnevər traɪd laʊ fuːd/", "I've → /aɪv/."),
        ]),
        reading("Bạn đã làm được bao nhiêu điều?", "Ten travel experiences before you are thirty. Have you ever slept on a night train? Have you ever "
                "eaten something you couldn't name? Our readers sent us their favourite travel experiences. Here are the top five. "
                "First, watch the sunrise from a mountain. Many readers have climbed Fansipan, and they say the cold early start is worth it. "
                "Second, travel alone at least once. \"I've travelled alone three times, and I've met amazing people every time,\" says Thu from Hue. "
                "Third, take a long train journey. The train from Hanoi to Saigon takes about thirty hours, and you see the whole country from the window. "
                "Fourth, learn to cook a local dish. Nam has taken cooking classes in four countries. Fifth, stay with a local family. "
                "\"We've stayed in homestays in Ha Giang,\" says Lan. \"It was the best part of our trip.\" How many have you done? "
                "Send us your list!", [
            mc("Nhiều bạn đọc đã leo núi nào để ngắm bình minh?", ["Fansipan", "Ha Giang", "Mount Fuji"], 0, "\"Many readers have climbed Fansipan\"", "reading"),
            mc("Thu đã đi du lịch một mình mấy lần?", ["three times", "once", "four times"], 0, "\"I've travelled alone three times\"", "reading"),
            numbers(k + "2", "The train from Hanoi to Saigon takes about thirty hours.", "Tàu Hà Nội - Sài Gòn mất khoảng bao nhiêu giờ?", "NUMBER", ["30"], "about thirty hours."),
            true_false("Nam has taken cooking classes in four countries.", True, "\"Nam has taken cooking classes in four countries.\"", "reading"),
            mc("Lan nói điều gì là phần hay nhất của chuyến đi?", ["staying in homestays", "the night train", "the sunrise"], 0, "\"We've stayed in homestays… It was the best part of our trip.\"", "reading"),
        ]),
        speaking(["Have you ever been to Laos?", "I've been to Thailand and Korea.", "I've never tried Lao food."]),
    ]))

# L2 Sharing news --------------------------------------------------------------------
k = lesson("l2")
lessons.append(a2_lesson(
    "a2-w2-l2-sharing-news", "Sharing news",
    "Chia sẻ tin mới: vừa đổi việc, vừa chuyển nhà, đã xong khóa học. Ngữ pháp: hiện tại hoàn thành với just và already.",
    [
        pronunciation("she's, he's, it's: is hay has?", "she's có thể là she is hoặc she has. Nghe từ phía sau: she's tired (is) — she's finished (has + V3). "
                      "Đuôi 's đọc /z/ sau âm hữu thanh (she's /ʃiːz/), /s/ sau âm vô thanh (it's /ɪts/).", ["contract"], [
            mc("Trong \"She's just found a new job\", 's là gì?", ["has", "is", "was"], 0, "Sau 's là V3 (found) → has.", CONTRACT),
            mc("Trong \"He's very happy\", 's là gì?", ["is", "has", "does"], 0, "Sau 's là tính từ → is.", CONTRACT),
            heard(k + "1", "She's just moved to a new flat.", ["She's just moved to a new flat.", "She just moves to a new flat.", "She's just moving to a new flat."], 0,
                  "She's + V3 (moved) → has moved.", CONTRACT),
            contraction(k + "1", "He's already told his parents.", "/hiːz ɔːlˈredi toʊld hɪz ˈperənts/", "He's = he has: rất ngắn /hiːz/."),
        ]),
        vocabulary("Tin mới", ["a2-recently", "a2-lately", "a2-promotion", "a2-quit", "a2-move-house", "a2-get-married",
                               "a2-pregnant", "a2-graduate", "a2-delighted", "a2-proud", "a2-congratulations", "a1-guess"], [
            mc("\"Guess what!\" dùng khi nào?", ["khi sắp kể một tin bất ngờ", "khi hỏi đường", "khi xin lỗi"], 0, "Guess what! = Đoán xem nào! (mở đầu một tin mới).", "vocab:news"),
            mc("\"I'm delighted\" nghĩa là gì?", ["Tôi rất vui mừng.", "Tôi rất mệt.", "Tôi rất tiếc."], 0, "delighted = very pleased.", "vocab:news"),
            mc("Câu chúc mừng ai đó có việc mới?", ["Congratulations on your new job!", "Sorry about your new job.", "Good luck with your old job."], 0, "Congratulations on + N.", "vocab:news"),
            mc("\"Recently\" nghĩa là gì?", ["gần đây", "sắp tới", "lâu rồi"], 0, "recently = not long ago.", "vocab:news"),
        ]),
        grammar("Just và already",
                "just = vừa mới; already = đã… rồi (sớm hơn mong đợi). Cả hai đứng giữa have/has và V3: I've just heard the news. "
                "She has already left. Khi kể chi tiết (khi nào, ở đâu), chuyển sang quá khứ đơn: I've just got a new job. I started on Monday.",
                "g17-present-perfect", [
            fill("I've ___ heard the news. It happened ten minutes ago. (vừa mới)", ["just"], "vừa mới → just.", G17),
            fill("They have ___ booked the hotel, so we don't need to. (đã… rồi)", ["already"], "đã… rồi → already.", G17),
            mc("Lan ___ just had a baby girl!", ["has", "have", "is"], 0, "Lan → has.", G17),
            mc("I've just found a new job. I ___ on Monday.", ["started", "have started", "start"], 0, "Có thời điểm (on Monday) → quá khứ đơn.", G8),
            error_correction("She has already finish the course.", 3, ["finished"], "has + V3: finished.", G17),
            reorder("We have just moved to a new flat.", "just đứng giữa have và V3.", G17),
            translate("Anh ấy vừa mới được thăng chức.", ["He has just got a promotion.", "He's just got a promotion.", "He has just been promoted."], "has + just + got.", G17),
        ]),
        listening(k, "Điện thoại với chị gái", [
            ("A", "Hi! Guess what? I've got some big news."),
            ("B", "Wait, cousin Nam says you've quit your job. Is it true?"),
            ("A", "No! I haven't quit. I've just got a promotion. I'm the new team leader."),
            ("B", "Oh, that's different! Congratulations! When did you hear?"),
            ("A", "This morning. My manager called me into her office at nine."),
            ("B", "Have you told Mum and Dad yet?"),
            ("A", "Not yet. I've only told you and my husband."),
            ("B", "Mum will be so proud. So why did Nam say you quit?"),
            ("A", "I think he heard me on the phone. I said I'm leaving my old desk. I'm moving to an office upstairs."),
            ("B", "Ha! Typical Nam. Is there a pay rise too?"),
            ("A", "Yes, about twenty percent. And I've already booked a table for dinner on Saturday to celebrate."),
            ("B", "Where?"),
            ("A", "At that Italian place near the lake. You and your husband are invited."),
            ("B", "Lovely. I'll call Nam and tell him the real story."),
            ("A", "Please do. He's probably told the whole family by now!"),
        ], [
            mc("Tin mới thật sự là gì?", ["She got a promotion.", "She quit her job.", "She moved house."], 0, "\"I've just got a promotion.\"", "listening"),
            mc("Cô ấy nghe tin khi nào?", ["this morning", "yesterday", "last week"], 0, "\"This morning.\"", "listening"),
            true_false("She has already told her parents.", False, "\"Have you told Mum and Dad yet?\" — \"Not yet.\"", "listening"),
            numbers(k + "1", "Yes, about twenty percent.", "Lương tăng khoảng bao nhiêu phần trăm?", "NUMBER", ["20"], "twenty percent = 20%."),
            mc("Suy luận: vì sao Nam hiểu nhầm?", ["He heard only part of a phone call.", "Her manager told him.", "He read it online."], 0,
               "Suy luận: \"I think he heard me on the phone. I said I'm leaving my old desk.\"", "listening"),
            contraction(k + "2", "I've already booked a table.", "/aɪv ɔːlˈredi bʊkt ə ˈteɪbəl/", "I've already → /aɪvɔːlˈredi/: nối /v/ với nguyên âm."),
        ]),
        reading("Tin nhắn nhóm gia đình", "Family group chat. Mai: Hi everyone! I have some news. Long and I have just bought our first flat! "
                "We signed the papers this morning. It's in Long Bien, on the twelfth floor, and it has a big balcony. We haven't moved in yet "
                "because the kitchen isn't finished, but we've already chosen the furniture. Dad: Congratulations! I'm so proud of you both. "
                "Have you paid the deposit? Mai: Yes, we paid it last month. Grandma: Wonderful news. Have you found a good school for Bin? "
                "Mai: Not yet, but there are two schools nearby. We've visited one already. Aunt Hoa: Congratulations! Have you planned a "
                "party? Mai: Of course! We'll have a small party when we move in, probably next month. Everyone is invited. Long has already "
                "started making a list of things we need. It's very long! Cousin Nam: Can I come early and help? I've just bought a van!", [
            mc("Mai và Long vừa làm gì?", ["bought their first flat", "moved into a new flat", "had a party"], 0, "\"Long and I have just bought our first flat!\"", "reading"),
            mc("Vì sao họ chưa dọn vào?", ["The kitchen isn't finished.", "They haven't paid.", "The school is far."], 0, "\"We haven't moved in yet because the kitchen isn't finished\"", "reading"),
            true_false("They have already chosen the furniture.", True, "\"we've already chosen the furniture\"", "reading"),
            true_false("Mai has found a school for Bin.", False, "\"Not yet, but there are two schools nearby.\"", "reading"),
            mc("Vì sao Nam có thể giúp chuyển nhà?", ["He has just bought a van.", "He lives nearby.", "He is a builder."], 0, "\"I've just bought a van!\"", "reading"),
        ]),
        speaking(["Guess what? I've just got a promotion.", "I haven't told my parents yet.", "We've already booked a table."]),
    ]))

# L3 Food you have tried -------------------------------------------------------------
k = lesson("l3")
lessons.append(a2_lesson(
    "a2-w2-l3-food-you-have-tried", "Food you have tried",
    "Nói về các món đã thử và chưa thử, giới thiệu món ăn cho bạn nước ngoài. Ngữ pháp: hiện tại hoàn thành + quá khứ đơn để kể chi tiết.",
    [
        pronunciation("Have yếu /həv/ và bỏ /h/", "have / has không nhấn đọc yếu: /həv/, /həz/, và khi nói nhanh còn mất /h/: "
                      "Where have you been? → /ˈwerəv jə bɪn/. What has she eaten? → /ˈwʌtəz ʃi ˈiːtən/.", ["h-drop", "weak"], [
            connected_dictation(k + "1", "What have you tried so far?", "/ˈwʌtəv jə traɪd soʊ fɑːr/", "h-drop",
                                "have không nhấn mất /h/: what have → /ˈwʌtəv/."),
            connected_gap_fill(k + "1", "Has she ever eaten snails?", "{{1}} she ever eaten snails?", {"1": ["Has"]},
                               "/həz ʃi ˈevər ˈiːtən sneɪlz/", "h-drop", "Has đầu câu hỏi đọc yếu /həz/."),
            heard(k + "1", "Have you had pho yet?", ["Have you had pho yet?", "Did you have pho yet?", "Do you have pho yet?"], 0,
                  "Have you had → /həv jə hæd/: have yếu, had mạnh.", HDROP),
            stress(k + "1", "delicious", ["de", "li", "cious"], 1, "de-LI-cious: nhấn âm giữa.", STRESS),
        ]),
        vocabulary("Hương vị", ["a2-spicy", "a2-sour", "a2-salty", "a2-bitter", "a2-raw", "a2-crispy", "a2-tasty",
                                "a2-flavor", "a2-seafood", "a2-herb", "a2-allergic", "a2-vegetarian"], [
            mc("Chanh có vị gì?", ["sour", "bitter", "salty"], 0, "Lemon → sour (chua).", "vocab:food"),
            mc("\"Raw fish\" là gì?", ["cá sống", "cá rán", "cá khô"], 0, "raw = chưa nấu chín.", "vocab:food"),
            mc("\"I'm allergic to shrimp\" nghĩa là gì?", ["Tôi bị dị ứng tôm.", "Tôi rất thích tôm.", "Tôi chưa ăn tôm bao giờ."], 0, "allergic to = dị ứng với.", "vocab:food"),
            mc("Nem rán giòn tả bằng từ nào?", ["crispy", "raw", "bitter"], 0, "crispy = giòn.", "vocab:food"),
        ]),
        grammar("Đã thử chưa? Kể chi tiết thế nào?",
                "Hỏi kinh nghiệm bằng hiện tại hoàn thành: Have you ever tried balut? Khi trả lời có, kể chi tiết bằng quá khứ đơn: "
                "Yes, I have. I tried it in Saigon last year. It was strange! Phân từ hay gặp: eat → eaten, drink → drunk, try → tried, have → had.",
                "g17-present-perfect", [
            fill("Have you ever ___ (drink) coconut coffee?", ["drunk"], "drink → drunk.", G17),
            fill("I've ___ (have) bun cha three times this week.", ["had"], "have → had.", G17),
            mc("Yes, I have. I ___ it at a market in Hoi An.", ["ate", "have eaten", "eat"], 0, "Chi tiết nơi chốn, lúc nào → quá khứ đơn.", G8),
            mc("She ___ never eaten raw fish.", ["has", "have", "is"], 0, "She → has.", G17),
            error_correction("Have you ever eat frog?", 3, ["eaten"], "Have + V3: eaten.", G17),
            mc("I ___ it in 2020, at a night market in Da Lat.", ["tried", "have tried", "have try"], 0, "Có năm (in 2020) → quá khứ đơn: tried.", G17),
            translate("Bạn đã bao giờ ăn bánh xèo chưa?", ["Have you ever eaten banh xeo?", "Have you ever tried banh xeo?", "Have you ever had banh xeo?"], "Have you ever + V3?", G17),
        ]),
        listening(k, "Ở lễ hội ẩm thực", [
            ("A", "Wow, so much food! Minh, what have you tried here before?"),
            ("B", "I've tried almost everything. Have you ever eaten banh xeo, Sophie?"),
            ("A", "Yes, I have. I had it in Saigon last month. It was crispy and delicious."),
            ("B", "Good. What about bun bo Hue? It's a spicy noodle soup."),
            ("A", "I've never tried it. How spicy is it?"),
            ("B", "Quite spicy, but you can ask for less chilli."),
            ("A", "OK. And what's that? The one with the long queue."),
            ("B", "That's balut. Have you heard of it?"),
            ("A", "Yes, I've seen it on YouTube. It's a duck egg, right? I'm not brave enough."),
            ("B", "Many foreigners say that. I've only eaten it twice myself."),
            ("A", "What about that red soup over there? It looks very hot."),
            ("B", "Be careful. That's the spiciest dish at the festival. My friend tried it and cried."),
            ("A", "Then I'll skip it. Can you recommend something sweet?"),
            ("B", "Have you ever had che? There are about twenty kinds here."),
            ("A", "I've had one kind, with beans and coconut. Let's try a new one."),
        ], [
            mc("Sophie đã ăn bánh xèo ở đâu?", ["in Saigon", "at this festival", "in Hue"], 0, "\"I had it in Saigon last month.\"", "listening"),
            true_false("Sophie has tried bun bo Hue before.", False, "\"I've never tried it.\"", "listening"),
            mc("Sophie biết về trứng vịt lộn qua đâu?", ["YouTube", "a friend", "a cookbook"], 0, "\"I've seen it on YouTube.\"", "listening"),
            numbers(k + "1", "There are about twenty kinds here.", "Ở lễ hội có khoảng bao nhiêu loại chè?", "NUMBER", ["20"], "about twenty."),
            mc("Suy luận: Sophie sẽ ăn trứng vịt lộn không?", ["Probably not.", "Yes, right now.", "She has already eaten it."], 0,
               "Suy luận: \"I'm not brave enough.\"", "listening"),
            contraction(k + "2", "I've only eaten it twice.", "/aɪv ˈoʊnli ˈiːtən ɪt twaɪs/", "I've only → /aɪvˈoʊnli/."),
        ]),
        reading("Đánh giá quán ăn", "Review: Bep Nha Ba ★★★★★. I've eaten in many Vietnamese restaurants in Hanoi, but this small family "
                "restaurant is my new favourite. My friends and I went there last Friday. The menu is short, but every dish is fresh. "
                "We ordered fish cooked in a clay pot, morning glory with garlic and a sour soup with pineapple and tomatoes. "
                "The fish was salty and sweet at the same time, and the soup was perfect on a hot evening. My friend is vegetarian, and the "
                "cook made her a special tofu dish. It wasn't on the menu! Prices are reasonable: we paid 600,000 dong for four people. "
                "The only problem is the size. There are only eight tables, and you can't book, so we waited for twenty minutes. "
                "Have you been there yet? If not, go early, and try the coconut ice cream. I've already been back twice, "
                "and both times the owner remembered our names.", [
            mc("Người viết đến quán khi nào?", ["last Friday", "yesterday", "last month"], 0, "\"My friends and I went there last Friday.\"", "reading"),
            mc("Món canh có gì?", ["pineapple and tomatoes", "fish and tofu", "garlic and morning glory"], 0, "\"a sour soup with pineapple and tomatoes\"", "reading"),
            true_false("The tofu dish was on the menu.", False, "\"It wasn't on the menu!\"", "reading"),
            numbers(k + "2", "We paid six hundred thousand dong for four people.", "Bốn người trả bao nhiêu tiền?", "NUMBER", ["600000", "600,000"], "600,000 đồng."),
            mc("Người viết đã quay lại quán mấy lần?", ["twice", "once", "never"], 0, "\"I've already been back twice.\"", "reading"),
        ]),
        speaking(["Have you ever eaten banh xeo?", "Yes, I have. I had it in Saigon last month.", "I've never tried balut."]),
    ]))

# L4 Films and books you have seen ---------------------------------------------------
k = lesson("l4")
lessons.append(a2_lesson(
    "a2-w2-l4-films-and-books", "Films and books you have seen",
    "Nói về phim đã xem, sách đã đọc và chọn phim cùng bạn. Ngữ pháp: hiện tại hoàn thành với yet / already, seen / read.",
    [
        pronunciation("haven't, hasn't và -n't", "Dạng phủ định rút gọn: haven't /ˈhævənt/, hasn't /ˈhæzənt/. Âm /t/ cuối thường rất nhẹ hoặc mất "
                      "khi từ sau bắt đầu bằng phụ âm: I haven't seen it → /aɪ ˈhævən siːn ɪt/. Hãy nghe âm 'n' để biết câu phủ định.", ["contract"], [
            heard(k + "1", "I haven't seen it yet.", ["I haven't seen it yet.", "I have seen it yet.", "I had seen it yet."], 0,
                  "haven't → /ˈhævənt/: chú ý âm /ən/.", CONTRACT),
            heard(k + "2", "She hasn't read the book.", ["She hasn't read the book.", "She has read the book.", "She isn't reading the book."], 0,
                  "hasn't → /ˈhæzənt/.", CONTRACT),
            contraction(k + "1", "We haven't watched the last episode yet.", "/wi ˈhævən wɑːtʃt ðə læst ˈepɪsoʊd jet/", "haven't + phụ âm: /t/ gần như mất."),
            stress(k + "1", "documentary", ["doc", "u", "men", "ta", "ry"], 2, "doc-u-MEN-ta-ry: nhấn âm thứ ba.", STRESS),
            word_to_ipa(k + "1", "series", ["/ˈsɪriːz/", "/ˈsiːrɪs/", "/səˈriːz/"], 0, "series /ˈsɪriːz/: số ít và số nhiều giống nhau.", STRESS),
        ]),
        vocabulary("Phim và sách", ["a2-series", "a2-episode", "a2-documentary", "a2-director", "a2-plot", "a2-character",
                                    "a2-subtitles", "a2-comedy", "a2-horror-film", "a2-novel", "a2-ending", "a2-streaming"], [
            mc("\"Episode\" là gì?", ["một tập phim", "một chương sách", "một bộ phim"], 0, "episode = một tập của phim bộ.", "vocab:films"),
            mc("\"The plot\" là gì?", ["cốt truyện", "nhân vật", "đạo diễn"], 0, "plot = cốt truyện.", "vocab:films"),
            mc("Phim về sự thật, động vật, lịch sử gọi là gì?", ["documentary", "comedy", "horror film"], 0, "documentary = phim tài liệu.", "vocab:films"),
            mc("\"Don't tell me the ending!\" nghĩa là gì?", ["Đừng kể đoạn kết cho tôi!", "Đừng tắt phim!", "Đừng kết thúc sớm!"], 0, "ending = đoạn kết.", "vocab:films"),
        ]),
        grammar("Yet và already với phim, sách",
                "yet đứng cuối câu phủ định và câu hỏi: Have you seen it yet? I haven't read it yet. already đứng giữa: I've already seen it. "
                "Phân từ: see → seen, read → read /red/, watch → watched, write → written.",
                "g17-present-perfect", [
            fill("Have you watched the new episode ___? (chưa?)", ["yet"], "Câu hỏi → yet ở cuối.", G17),
            fill("I've ___ seen that film. Let's watch something else. (rồi)", ["already"], "đã… rồi → already.", G17),
            mc("She hasn't finished the novel ___.", ["yet", "already", "just"], 0, "Phủ định → yet.", G17),
            fill("Have you ___ (read) this book? — Yes, twice.", ["read"], "read → read (đọc /red/).", G17),
            error_correction("I haven't saw the new Spider-Man film.", 2, ["seen"], "haven't + V3: seen.", G17),
            reorder("Have you seen the last episode yet?", "Câu hỏi: Have you + V3 … yet?", G17),
            mc("When ___ you see it? — Last weekend.", ["did", "have", "has"], 0, "Hỏi When → quá khứ đơn.", G8),
        ]),
        listening(k, "Tối nay xem phim gì?", [
            ("A", "Movie night! What shall we watch? Have you seen Dune?"),
            ("B", "Yes, I've already seen it. Twice, actually. I saw it at the cinema last year."),
            ("A", "OK. What about that new Korean series everyone's talking about?"),
            ("B", "I've watched the first three episodes. You haven't started it yet, right?"),
            ("A", "No, I haven't. So that won't work either."),
            ("B", "Have you seen any films by Tran Anh Hung?"),
            ("A", "No, I've never seen one. Is he a director?"),
            ("B", "Yes, he's Vietnamese, but he lives in France. His films are slow but very beautiful."),
            ("A", "Hmm, I'm tired tonight. I want something funny."),
            ("B", "A comedy, then. Have you seen Home Alone?"),
            ("A", "Everybody has seen Home Alone! I've seen it about ten times."),
            ("B", "Fine. What about a documentary? There's a new one about Son Doong cave."),
            ("A", "Oh, I haven't seen that yet. And I've always wanted to visit Son Doong."),
            ("B", "Perfect. Have we got any snacks?"),
            ("A", "I've just made popcorn. Let's start."),
            ("B", "Wait, have you turned off your phone? You always check it during films."),
            ("A", "OK, OK. It's off now. Press play!"),
        ], [
            mc("Khoa đã xem Dune mấy lần?", ["twice", "once", "never"], 0, "\"I've already seen it. Twice, actually.\"", "listening"),
            mc("Khoa đã xem bao nhiêu tập phim Hàn?", ["three", "all of them", "none"], 0, "\"I've watched the first three episodes.\"", "listening"),
            true_false("The woman has seen a film by Tran Anh Hung.", False, "\"No, I've never seen one.\"", "listening"),
            mc("Cuối cùng họ chọn xem gì?", ["a documentary about Son Doong", "Home Alone", "a Korean series"], 0, "\"Oh, I haven't seen that yet… Perfect.\"", "listening"),
            mc("Suy luận: vì sao cô ấy không muốn xem phim của Trần Anh Hùng tối nay?", ["She is tired and wants something light.", "She doesn't like French films.", "She has seen them all."], 0,
               "Suy luận: \"I'm tired tonight. I want something funny.\" — phim của ông ấy chậm.", "listening"),
            contraction(k + "2", "I haven't seen that yet.", "/aɪ ˈhævən siːn ðæt jet/", "haven't + seen: /t/ gần như mất."),
        ]),
        reading("Đánh giá sách", "Book review: The Girl from Hue ★★★★☆. I've just finished this novel, and I'm still thinking about it. "
                "It tells the story of Lan, a young woman who leaves her small town and moves to Saigon in the 1990s. At first she works in a "
                "noisy factory, then she becomes a teacher, and finally she starts her own school. The plot is simple, but the characters are "
                "very real. I've lived in Saigon for ten years, and the descriptions of the city in the nineties are perfect. "
                "The author, Nguyen Thu Ha, has written three novels, but this is the first one in English. The translation is easy to read, "
                "so it's good for English learners too. My only complaint is the ending. It's too fast, and I wanted to know more about Lan's "
                "family. Have you read it yet? A film version is coming next year, and the director has already chosen the actors. "
                "Read the book first!", [
            mc("Lan chuyển đến đâu?", ["Saigon", "Hue", "Hanoi"], 0, "\"moves to Saigon in the 1990s\"", "reading"),
            mc("Cuối cùng Lan làm gì?", ["starts her own school", "works in a factory", "goes back to Hue"], 0, "\"finally she starts her own school\"", "reading"),
            numbers(k + "2", "The author has written three novels.", "Tác giả đã viết bao nhiêu cuốn tiểu thuyết?", "NUMBER", ["3"], "three novels."),
            true_false("The reviewer liked the ending very much.", False, "\"My only complaint is the ending. It's too fast\"", "reading"),
            true_false("The director has already chosen the actors.", True, "\"the director has already chosen the actors\"", "reading"),
        ]),
        speaking(["Have you seen the new Korean series yet?", "I've already seen it twice.", "I haven't read the book yet."]),
    ]))

# L5 Checking tasks before a trip -------------------------------------------------------
k = lesson("l5")
lessons.append(a2_lesson(
    "a2-w2-l5-checking-before-a-trip", "Checking tasks before a trip",
    "Kiểm tra danh sách việc trước chuyến đi: đã làm gì, chưa làm gì, việc gì sẽ làm ngay. Ngữ pháp: already / yet + will cho quyết định tức thì.",
    [
        pronunciation("Đọc liền I've already, we've packed", "Âm /v/ của I've, we've nối vào nguyên âm phía sau: I've already → /aɪvɔːlˈredi/. "
                      "Trước phụ âm, /v/ rất nhẹ: we've packed → /wiːv pækt/. Đuôi -ed sau /k/ đọc /t/: packed /pækt/.", ["contract", "linking"], [
            connected_dictation(k + "1", "I've already printed the tickets.", "/aɪvɔːlˈredi ˈprɪntɪd ðə ˈtɪkɪts/", "linking", "I've already: /v/ nối vào 'already'."),
            ending(k + "1", "packed", "/t/", "Sau /k/ vô thanh → /t/: /pækt/.", "sound:ending-ed"),
            ending(k + "2", "printed", "/ɪd/", "Sau /t/ → /ɪd/: /ˈprɪntɪd/.", "sound:ending-ed"),
            ending(k + "3", "charged", "/d/", "Sau /dʒ/ hữu thanh → /d/.", "sound:ending-ed"),
        ]),
        vocabulary("Chuẩn bị chuyến đi", ["a2-pack", "a2-boarding-pass", "a2-luggage", "a2-check-out", "a2-reservation", "a2-charger",
                                          "a2-departure", "a2-timetable", "a2-confirm", "a2-in-advance", "a2-itinerary", "a2-seat-belt"], [
            mc("\"Pack your bag\" nghĩa là gì?", ["xếp đồ vào túi", "mở túi ra", "mua túi mới"], 0, "pack = xếp đồ vào túi, vali.", "vocab:trip"),
            mc("\"Itinerary\" là gì?", ["lịch trình chuyến đi", "vé khứ hồi", "hành lý"], 0, "itinerary = kế hoạch đi đâu, khi nào.", "vocab:trip"),
            mc("\"Book in advance\" nghĩa là gì?", ["đặt trước", "đặt muộn", "hủy đặt"], 0, "in advance = trước thời điểm đó.", "vocab:trip"),
            mc("\"Confirm the booking\" nghĩa là gì?", ["xác nhận việc đặt chỗ", "hủy đặt chỗ", "đổi chỗ"], 0, "confirm = xác nhận.", "vocab:trip"),
        ]),
        grammar("Đã xong chưa? Already, yet và quyết định ngay",
                "Kiểm tra danh sách: Have you … yet? — Yes, I've already… / No, I haven't … yet. "
                "Nếu chưa làm và quyết định làm ngay lúc nói, dùng will: I haven't booked the taxi yet. I'll do it now.",
                "g17-present-perfect", [
            fill("Have you charged the power bank ___? (chưa?)", ["yet"], "Câu hỏi → yet.", G17),
            fill("Don't worry. I've ___ packed the sunscreen. (rồi)", ["already"], "already = rồi.", G17),
            mc("We haven't changed any money yet. I ___ go to the bank now.", ["'ll", "have", "did"], 0, "Quyết định ngay lúc nói → will ('ll).", G17),
            mc("___ Bin finished his homework yet?", ["Has", "Have", "Did"], 0, "Bin → Has.", G17),
            error_correction("I hasn't packed my bag yet.", 1, ["haven't"], "I → haven't.", G17),
            transform("I have printed the tickets. (thêm already)", "Thêm already", ["I have already printed the tickets.", "I've already printed the tickets."], "already đứng giữa have và V3.", G17),
            translate("Anh đã khóa cửa sổ chưa?", ["Have you locked the windows yet?", "Have you locked the window yet?"], "Have you + V3 … yet?", G17),
        ]),
        listening(k, "Đêm trước chuyến đi", [
            ("A", "OK, let's check the list. Have you printed the tickets yet?"),
            ("B", "Yes, I've already printed them. They're in the blue folder."),
            ("A", "Good. And the passports?"),
            ("B", "In the folder too. Have you packed the kids' clothes?"),
            ("A", "I've packed Bin's clothes, but I haven't finished Na's bag yet. She can't decide which toys to bring."),
            ("B", "Typical. What about the hotel? Have they confirmed the booking?"),
            ("A", "Yes, I got an email this afternoon. Breakfast is included."),
            ("B", "Great. Have you booked the taxi to the airport?"),
            ("A", "Oh no. I haven't. I completely forgot."),
            ("B", "Our flight is at six. We need to leave at four."),
            ("A", "I'll book it on the app right now. Four o'clock, right?"),
            ("B", "Yes. Have you asked your mum to feed the cat?"),
            ("A", "Yes, I've already given her the spare key."),
            ("B", "Perfect. I think we're ready. Let's go to bed early."),
            ("A", "Wait, have you charged the camera?"),
            ("B", "Not yet. I'll do it now."),
            ("A", "And I'll set two alarms. We can't miss this flight."),
        ], [
            mc("Vé được để ở đâu?", ["in the blue folder", "in Bin's bag", "on the phone"], 0, "\"They're in the blue folder.\"", "listening"),
            mc("Vì sao túi của Na chưa xong?", ["She can't decide which toys to bring.", "She is asleep.", "They don't have a bag."], 0, "\"She can't decide which toys to bring.\"", "listening"),
            numbers(k + "1", "Our flight is at six. We need to leave at four.", "Họ cần rời nhà lúc mấy giờ?", "TIME", ["4:00", "04:00"], "leave at four."),
            true_false("They have already booked the taxi.", False, "\"I haven't. I completely forgot.\"", "listening"),
            mc("Suy luận: ai sẽ cho mèo ăn?", ["the wife's mother", "the neighbour", "the hotel"], 0,
               "Suy luận: \"Have you asked your mum to feed the cat?\" — \"I've already given her the spare key.\"", "listening"),
            contraction(k + "2", "I haven't finished her bag yet.", "/aɪ ˈhævən ˈfɪnɪʃt ər bæɡ jet/", "haven't + phụ âm: /t/ mất; her → /ər/."),
        ]),
        reading("Lịch trình chuyến đi", "Family trip to Da Nang: itinerary and checklist. Saturday: taxi at 4:00 a.m., flight VN 115 at 6:00, "
                "arrive in Da Nang at 7:20. Check in at Sea Breeze Hotel from 2 p.m. (we can leave our luggage at reception in the morning). "
                "Afternoon: My Khe Beach. Sunday: day trip to Hoi An. The tour bus picks us up at 8:30 in front of the hotel. "
                "Lunch is included. Evening: lantern boat on the river. Monday: Ba Na Hills. Buy cable car tickets online in advance, "
                "because the queues are very long. Tuesday: free morning, check out at 12, flight home at 4 p.m. Checklist: tickets printed ✓, "
                "hotel confirmed ✓, Hoi An tour booked ✓, Ba Na tickets ✗ (not yet — the website wasn't working), travel insurance ✓, "
                "money changed ✗, cat food bought ✓. Remember: Na needs her medicine twice a day, and Bin has to finish his school project "
                "before we leave.", [
            mc("Họ có thể làm gì nếu đến khách sạn trước 2 giờ chiều?", ["leave their luggage at reception", "check in early", "have lunch in the room"], 0, "\"we can leave our luggage at reception in the morning\"", "reading"),
            numbers(k + "2", "The tour bus picks us up at eight thirty.", "Xe tour đón lúc mấy giờ?", "TIME", ["8:30", "08:30"], "8:30."),
            mc("Vì sao nên mua vé cáp treo trước?", ["The queues are very long.", "It's cheaper on the day.", "The tour includes it."], 0, "\"because the queues are very long\"", "reading"),
            true_false("They have already bought the Ba Na tickets.", False, "\"Ba Na tickets ✗ (not yet…)\"", "reading"),
            mc("Việc nào chưa làm?", ["changing money", "booking the Hoi An tour", "buying travel insurance"], 0, "\"money changed ✗\"", "reading"),
        ]),
        speaking(["Have you printed the tickets yet?", "I've already packed the kids' clothes.", "I haven't booked the taxi. I'll do it now."]),
    ]))

# L6 Visiting a friend's new home -----------------------------------------------------
k = lesson("l6")
lessons.append(a2_lesson(
    "a2-w2-l6-visiting-a-new-home", "Visiting a friend's new home",
    "Thăm nhà mới của bạn: khen, hỏi đã làm gì với căn nhà, đã quen hàng xóm chưa. Ngữ pháp: hiện tại hoàn thành cho thay đổi và kết quả.",
    [
        pronunciation("you've, they've, she's trong câu khen", "Khi khen: You've done a great job! → /juːv dʌn ə ɡreɪt dʒɑːb/. "
                      "They've painted it → /ðeɪv ˈpeɪntɪd ɪt/. Âm /v/ nối thẳng vào động từ.", ["contract"], [
            heard(k + "1", "You've done a great job!", ["You've done a great job!", "You do a great job!", "You did a great job!"], 0, "You've → /juːv/.", CONTRACT),
            heard(k + "2", "They've painted the walls.", ["They've painted the walls.", "They painted the walls.", "They're painting the walls."], 0, "They've → /ðeɪv/.", CONTRACT),
            contraction(k + "1", "She's bought a new sofa.", "/ʃiːz bɔːt ə nuː ˈsoʊfə/", "She's + V3 = she has."),
            stress(k + "1", "furniture", ["fur", "ni", "ture"], 0, "FUR-ni-ture: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Nhà mới", ["a2-flat", "a2-move-in", "a2-unpack", "a2-spacious", "a2-balcony", "a2-view",
                               "a2-curtain", "a2-carpet", "a2-wardrobe", "a2-furnished", "a2-nearby", "a2-landlord"], [
            mc("\"Spacious\" nghĩa là gì?", ["rộng rãi", "chật hẹp", "sáng sủa"], 0, "spacious = có nhiều không gian.", "vocab:home"),
            mc("\"We've just moved in\" nghĩa là gì?", ["Chúng tôi vừa dọn đến.", "Chúng tôi vừa dọn đi.", "Chúng tôi vừa mua nhà."], 0, "move in = dọn đến ở.", "vocab:home"),
            mc("\"Unpack\" nghĩa là gì?", ["dỡ đồ ra", "đóng gói", "dọn dẹp"], 0, "un + pack = dỡ đồ.", "vocab:home"),
            mc("Nơi treo quần áo trong phòng ngủ?", ["wardrobe", "carpet", "balcony"], 0, "wardrobe = tủ quần áo.", "vocab:home"),
        ]),
        grammar("Đã thay đổi gì? Kết quả bây giờ",
                "Hiện tại hoàn thành nói về thay đổi có kết quả ở hiện tại: We've painted the living room (giờ phòng màu khác). "
                "Have you met the neighbours yet? I've lost my key (giờ không có chìa). Kể chi tiết thì dùng quá khứ đơn.",
                "g17-present-perfect", [
            fill("We ___ (paint) the bedroom blue. Do you like it?", ["have painted", "'ve painted"], "Thay đổi, kết quả nhìn thấy → have painted.", G17),
            fill("Have you ___ (meet) your neighbours yet?", ["met"], "meet → met.", G17),
            mc("Oh no, I ___ my key! I can't open the door.", ["'ve lost", "lose", "was losing"], 0, "Kết quả hiện tại (không mở được cửa) → I've lost.", G17),
            mc("We ___ the sofa last week from an online shop.", ["bought", "have bought", "buy"], 0, "last week → quá khứ đơn.", G8),
            error_correction("She have put plants on the balcony.", 1, ["has"], "She → has.", G17),
            reorder("We haven't unpacked all the boxes yet.", "haven't + V3 + … + yet.", G17),
            translate("Bạn đã trang trí căn hộ rất đẹp!", ["You've decorated the flat beautifully!", "You have decorated the flat beautifully!", "You've decorated the apartment beautifully!"], "You've + V3.", G17),
        ]),
        listening(k, "Thăm căn hộ mới của Thu", [
            ("A", "Welcome to my new flat! Come in."),
            ("B", "Wow, Thu, it's so bright! You've done a great job."),
            ("A", "Thanks. We've painted all the walls white, and we've changed the curtains."),
            ("B", "How long have you lived here? Oh wait, you moved in two weeks ago, right?"),
            ("A", "Yes, two weeks. We haven't unpacked everything yet. Don't look in the spare room!"),
            ("B", "Ha, OK. Have you met the neighbours yet?"),
            ("A", "Only the old lady next door. She's already brought us a cake."),
            ("B", "That's kind. Oh, here's a little present for you."),
            ("A", "A plant! It's beautiful. But, um, we've just got a cat, and she eats plants."),
            ("B", "Oh no. I didn't know you had a cat."),
            ("A", "We adopted her last weekend. Her name is Mochi."),
            ("B", "Maybe we can put the plant on the balcony? Can Mochi go out there?"),
            ("A", "No, we always keep the balcony door closed. That's a great idea."),
            ("B", "Good. And next time, I'll bring cat food instead!"),
            ("A", "Mochi will love you. Now, have you eaten? I've just made some spring rolls."),
        ], [
            mc("Thu đã làm gì với căn hộ?", ["painted the walls white and changed the curtains", "bought new furniture", "made a new kitchen"], 0, "\"We've painted all the walls white, and we've changed the curtains.\"", "listening"),
            mc("Thu dọn đến khi nào?", ["two weeks ago", "two months ago", "last weekend"], 0, "\"you moved in two weeks ago, right?\" — \"Yes, two weeks.\"", "listening"),
            true_false("Thu has met all her neighbours.", False, "\"Only the old lady next door.\"", "listening"),
            mc("Họ giải quyết vấn đề chậu cây thế nào?", ["put it on the balcony", "give it to the neighbour", "take it back to the shop"], 0, "\"Maybe we can put the plant on the balcony?\" — \"That's a great idea.\"", "listening"),
            mc("Suy luận: căn phòng phụ đang thế nào?", ["It is full of boxes.", "It is the cat's room.", "It has just been painted."], 0,
               "Suy luận: \"We haven't unpacked everything yet. Don't look in the spare room!\"", "listening"),
            contraction(k + "2", "We've just got a cat.", "/wiːv dʒʌst ɡɑːt ə kæt/", "We've just: /v/ rất nhẹ trước phụ âm."),
        ]),
        reading("Tin nhắn cảm ơn", "Hi Linh! Thanks so much for coming yesterday. It was lovely to show you the flat. Good news: the plant is "
                "happy on the balcony, and Mochi hasn't found it yet! Since you left, we've done a lot. Long has finally unpacked the boxes "
                "in the spare room, and we've found my grandmother's old mirror. It was in the box with the kitchen things! I've hung it in "
                "the hall, and it looks perfect. We still haven't bought a dining table, so we're eating on the sofa. Have you seen any nice "
                "second-hand furniture shops near you? We don't want to spend too much after paying the deposit. Oh, and the old lady next "
                "door has invited us to dinner on Sunday. I'm a bit nervous because I haven't spoken to her much yet. Any advice? "
                "What do people usually bring? Hope to see you again soon. Next time I'll cook! Thu", [
            mc("Long đã làm gì?", ["unpacked the boxes in the spare room", "bought a dining table", "painted the hall"], 0, "\"Long has finally unpacked the boxes in the spare room\"", "reading"),
            mc("Thu tìm thấy chiếc gương ở đâu?", ["in the box with the kitchen things", "in the spare room", "at her grandmother's house"], 0, "\"It was in the box with the kitchen things!\"", "reading"),
            true_false("They have bought a dining table.", False, "\"We still haven't bought a dining table\"", "reading"),
            mc("Thu hỏi Linh điều gì?", ["about second-hand furniture shops", "about cat food", "about the deposit"], 0, "\"Have you seen any nice second-hand furniture shops near you?\"", "reading"),
            mc("Vì sao Thu hơi lo?", ["She hasn't spoken to her neighbour much.", "She can't cook.", "Mochi is ill."], 0, "\"I'm a bit nervous because I haven't spoken to her much yet.\"", "reading"),
        ]),
        speaking(["You've done a great job!", "Have you met the neighbours yet?", "We haven't unpacked everything yet."]),
    ]))

# L7 Hotel problems -------------------------------------------------------------------
k = lesson("l7")
lessons.append(a2_lesson(
    "a2-w2-l7-hotel-problems", "Hotel problems",
    "Xử lý sự cố khi nhận phòng: phòng chưa dọn, thiếu đồ, máy lạnh hỏng. Ngữ pháp: hiện tại hoàn thành (hasn't been…, has broken) + yêu cầu lịch sự.",
    [
        pronunciation("Nhấn để nhấn mạnh vấn đề", "Khi phàn nàn, nhấn mạnh từ quan trọng và giữ giọng lịch sự: The room ISN'T ready. "
                      "The air conditioner HASN'T worked since we arrived. hasn't và isn't phải đọc rõ âm /n/.", ["contract"], [
            heard(k + "1", "The room hasn't been cleaned.", ["The room hasn't been cleaned.", "The room has been cleaned.", "The room isn't clean."], 0,
                  "hasn't been → /ˈhæzən bɪn/.", CONTRACT),
            contraction(k + "1", "We've waited for an hour.", "/wiːv ˈweɪtɪd fər ən ˈaʊər/", "We've waited: /v/ nối nhẹ; for an hour → /fərənˈaʊər/."),
            stress(k + "1", "reservation", ["res", "er", "va", "tion"], 2, "res-er-VA-tion: nhấn âm trước -tion.", STRESS),
            stress(k + "2", "receptionist", ["re", "cep", "tion", "ist"], 1, "re-CEP-tion-ist: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Sự cố khách sạn", ["a2-reception", "a2-receptionist", "a2-reservation", "a2-available", "a2-complain", "a2-facilities",
                                       "a2-double-room", "a2-included", "a2-luggage", "a2-wifi", "a2-noise", "a2-as-soon-as-possible"], [
            mc("\"Is there a room available?\" nghĩa là gì?", ["Còn phòng trống không?", "Phòng có đẹp không?", "Phòng ở tầng mấy?"], 0, "available = còn trống.", "vocab:hotel"),
            mc("\"I'd like to complain about the noise\" nghĩa là gì?", ["Tôi muốn phàn nàn về tiếng ồn.", "Tôi thích tiếng ồn.", "Tôi muốn ở chỗ ồn."], 0, "complain about = phàn nàn về.", "vocab:hotel"),
            mc("\"Breakfast is included\" nghĩa là gì?", ["Đã bao gồm bữa sáng.", "Không có bữa sáng.", "Bữa sáng phải trả thêm."], 0, "included = đã có trong giá.", "vocab:hotel"),
            mc("\"As soon as possible\" nghĩa là gì?", ["càng sớm càng tốt", "khi nào cũng được", "ngày mai"], 0, "ASAP = càng sớm càng tốt.", "vocab:hotel"),
        ]),
        grammar("Báo sự cố bằng hiện tại hoàn thành",
                "Nói vấn đề đang có: The air conditioner has stopped working. Somebody has taken our towels. The room hasn't been cleaned yet. "
                "Hỏi tiến độ: Has the technician arrived yet? Yêu cầu lịch sự: Could you…? Can I…?",
                "g17-present-perfect", [
            fill("The air conditioner ___ (stop) working. It's very hot.", ["has stopped", "'s stopped"], "Vấn đề còn ở hiện tại → has stopped.", G17),
            fill("___ the technician arrived yet?", ["Has"], "the technician → Has.", G17),
            mc("We ___ for our room for two hours.", ["'ve waited", "waited every day", "wait"], 0, "Việc kéo dài đến bây giờ → we've waited.", G17),
            mc("___ I leave my luggage here?", ["Can", "Have", "Did"], 0, "Xin phép lịch sự → Can I…?", G17),
            error_correction("Our room haven't been cleaned yet.", 2, ["hasn't"], "Our room (số ít) → hasn't.", G17),
            error_correction("Somebody has took our towels.", 2, ["taken"], "has + V3: take → taken.", G17),
            fill("When we ___ (arrive), the receptionist was busy.", ["arrived"], "Ôn: việc ngắn trong câu kể → quá khứ đơn; bối cảnh: was busy.", G15),
        ]),
        listening(k, "Phòng chưa sẵn sàng", [
            ("A", "Good afternoon. Welcome to Riverside Hotel. Do you have a booking?"),
            ("B", "Yes, I've booked a double room for two nights. The name is Tran Van Minh."),
            ("A", "Let me check. Yes, Mr Minh. I'm sorry, but your room isn't ready yet."),
            ("B", "Oh. Check-in is at two, and it's already quarter past two."),
            ("A", "I know. The cleaners haven't finished. A large group has just checked out."),
            ("B", "The problem is I have a meeting at four, and I need to change first."),
            ("A", "I understand. Can I offer you another room? We have a single room available now."),
            ("B", "A single room? I've paid for a double."),
            ("A", "Only for an hour. You can change there, and we'll move your luggage when the double room is ready."),
            ("B", "OK, that works. Has the double room got a view of the river?"),
            ("A", "Yes, it has. And we'll give you a free dinner tonight for the problem."),
            ("B", "That's very kind. Can I also have the wifi password?"),
            ("A", "Of course. It's on this card. Here's your key for room 305."),
            ("B", "Thank you. Could you call me when the double room is ready?"),
            ("A", "Certainly. As soon as possible."),
        ], [
            mc("Anh Minh đặt phòng gì?", ["a double room for two nights", "a single room for one night", "a family room"], 0, "\"I've booked a double room for two nights.\"", "listening"),
            numbers(k + "1", "It's already quarter past two.", "Lúc đó là mấy giờ?", "TIME", ["2:15", "14:15"], "quarter past two = 2:15."),
            mc("Vì sao phòng chưa sẵn sàng?", ["A large group has just checked out.", "The air conditioner is broken.", "They lost his booking."], 0, "\"A large group has just checked out.\"", "listening"),
            mc("Khách sạn giải quyết thế nào?", ["a single room for an hour and a free dinner", "a discount on the room", "a room in another hotel"], 0, "Phòng đơn tạm một tiếng + bữa tối miễn phí.", "listening"),
            mc("Suy luận: vì sao anh Minh cần phòng ngay?", ["He needs to change before a meeting.", "He is very tired.", "He wants to swim."], 0,
               "Suy luận: \"I have a meeting at four, and I need to change first.\"", "listening"),
            numbers(k + "2", "Here's your key for room three oh five.", "Phòng tạm số mấy?", "NUMBER", ["305"], "three oh five = 305."),
        ]),
        reading("Email phàn nàn khách sạn", "Subject: Problems during my stay (Booking 48211). Dear Manager, I stayed at your hotel from 3 to 5 "
                "June, and I'd like to tell you about some problems. When we arrived, our room wasn't ready, and we waited in the lobby for "
                "more than an hour. The receptionist was polite, but nobody explained why. In the room, the air conditioner was very noisy, "
                "and on the second night it stopped working completely. We called reception twice, but the technician never came. "
                "Also, the room hasn't got a view of the sea, but the photo on your website shows one. I have stayed at many hotels in "
                "Nha Trang, and I usually write good reviews. The breakfast was excellent, and the pool area was clean. However, I think "
                "a partial refund is fair. Could you reply by the end of this week? Thank you for your time. Yours faithfully, Pham Thi Hong", [
            mc("Chị Hồng ở khách sạn khi nào?", ["from 3 to 5 June", "from 5 to 7 June", "for one night"], 0, "\"from 3 to 5 June\"", "reading"),
            mc("Vấn đề với máy lạnh là gì?", ["It was noisy and then stopped working.", "It was too cold.", "There wasn't one."], 0, "\"very noisy… it stopped working completely\"", "reading"),
            true_false("The technician came quickly.", False, "\"the technician never came\"", "reading"),
            mc("Chị ấy khen điều gì?", ["the breakfast and the pool", "the view of the sea", "the technician"], 0, "\"The breakfast was excellent, and the pool area was clean.\"", "reading"),
            mc("Chị ấy yêu cầu gì?", ["a partial refund", "a free night", "a new room"], 0, "\"I think a partial refund is fair.\"", "reading"),
        ]),
        speaking(["I've booked a double room for two nights.", "The air conditioner has stopped working.",
                  "Could you call me when the room is ready?"]),
    ]))

# L8 Lost luggage ---------------------------------------------------------------------
k = lesson("l8")
lessons.append(a2_lesson(
    "a2-w2-l8-lost-luggage", "Lost luggage",
    "Báo mất hành lý ở sân bay: vali chưa đến, mô tả vali, để lại địa chỉ, hỏi bồi thường. Ngữ pháp: hiện tại hoàn thành (hasn't arrived, has gone).",
    [
        pronunciation("been và gone; số hiệu chuyến bay", "has been = đã đi và đã về; has gone = đã đi, chưa về: Your bag has gone to Bangkok. "
                      "Số chuyến bay đọc từng chữ số: VN 312 → V-N three one two; số 0 đọc 'oh'.", ["contract"], [
            numbers(k + "1", "Our flight was VN three one two from Seoul.", "Số hiệu chuyến bay là gì? (chỉ ghi số)", "NUMBER", ["312"], "three one two = 312."),
            heard(k + "1", "Your suitcase has gone to Bangkok.", ["Your suitcase has gone to Bangkok.", "Your suitcase has been to Bangkok.", "Your suitcase is going to Bangkok."], 0,
                  "has gone: đã đi và vẫn còn ở đó.", "grammar:g17-present-perfect"),
            contraction(k + "1", "It hasn't arrived yet.", "/ɪt ˈhæzənt əˈraɪvd jet/", "hasn't + nguyên âm: /t/ còn nghe rõ, nối vào 'arrived'."),
            stress(k + "1", "compensation", ["com", "pen", "sa", "tion"], 2, "com-pen-SA-tion: nhấn âm trước -tion.", STRESS),
        ]),
        vocabulary("Hành lý thất lạc", ["a2-luggage", "a2-missing", "a2-label", "a2-handle", "a2-wheel", "a2-zip",
                                        "a2-deliver", "a2-contents", "a2-compensation", "a2-passenger", "a2-land", "a2-delay"], [
            mc("\"My suitcase is missing\" nghĩa là gì?", ["Vali của tôi bị thất lạc.", "Vali của tôi bị hỏng.", "Vali của tôi quá nặng."], 0, "missing = không thấy đâu.", "vocab:luggage"),
            mc("\"We'll deliver it to your hotel\" nghĩa là gì?", ["Chúng tôi sẽ giao nó đến khách sạn của bạn.", "Bạn phải đến lấy.", "Chúng tôi sẽ gửi nó về nước."], 0, "deliver = giao đến.", "vocab:luggage"),
            mc("\"Compensation\" là gì?", ["tiền bồi thường", "tiền vé", "phí hành lý"], 0, "compensation = tiền đền bù.", "vocab:luggage"),
            mc("Bộ phận nào giúp kéo vali dễ dàng?", ["wheels", "label", "zip"], 0, "wheels = bánh xe.", "vocab:luggage"),
        ]),
        grammar("Hành lý đã đến chưa?",
                "Báo tình trạng hiện tại: My suitcase hasn't arrived. It has gone to the wrong airport. Have you found it yet? "
                "Kể lúc gửi hành lý dùng quá khứ đơn: I checked it in at Seoul.",
                "g17-present-perfect", [
            fill("My suitcase ___ (not arrive) yet.", ["hasn't arrived", "has not arrived"], "Chưa đến → hasn't arrived.", G17),
            mc("We think your bag ___ to Bangkok by mistake.", ["has gone", "has been", "goes"], 0, "Đã đi và chưa về → has gone.", G17),
            fill("Have you ___ (find) my bag yet?", ["found"], "find → found.", G17),
            mc("I ___ it in at Incheon Airport this morning.", ["checked", "have checked", "check"], 0, "Thời điểm cụ thể → quá khứ đơn.", G8),
            error_correction("They have already deliver two bags.", 3, ["delivered"], "have + V3: delivered.", G17),
            reorder("Has anyone found a large blue suitcase?", "Has + anyone + V3…?", G17),
            translate("Hành lý của tôi chưa đến.", ["My luggage hasn't arrived.", "My luggage has not arrived.", "My luggage hasn't arrived yet."], "Luggage không đếm được → hasn't arrived.", G17),
        ]),
        listening(k, "Quầy hành lý thất lạc", [
            ("A", "Hello. Is there a problem with your luggage?"),
            ("B", "Yes. I've waited for an hour, but my suitcase hasn't arrived."),
            ("A", "I'm sorry. Which flight were you on?"),
            ("B", "VN 312 from Seoul. It landed at eleven."),
            ("A", "Let me check the system. Hmm, your bag has gone to Bangkok. It was on the wrong plane."),
            ("B", "Bangkok? How did that happen?"),
            ("A", "It sometimes happens when flights change. Can you describe it, please?"),
            ("B", "It's a large blue suitcase with four wheels. There's a yellow label on the handle."),
            ("A", "What's inside?"),
            ("B", "Clothes, presents for my family and my work laptop. I need the laptop on Monday."),
            ("A", "It should arrive on tomorrow's flight. Where are you staying?"),
            ("B", "At the Lotus Hotel in District 1. Will you deliver it?"),
            ("A", "Yes, we'll deliver it to your hotel by tomorrow evening. Please fill in this form."),
            ("B", "And if it doesn't come? I've already missed one meeting today."),
            ("A", "Then you can claim compensation. Keep the receipts for anything you buy."),
        ], [
            mc("Chuyến bay từ đâu?", ["Seoul", "Bangkok", "Hanoi"], 0, "\"VN 312 from Seoul.\"", "listening"),
            numbers(k + "2", "It landed at eleven.", "Máy bay hạ cánh lúc mấy giờ?", "TIME", ["11:00"], "landed at eleven."),
            mc("Vali bây giờ ở đâu?", ["in Bangkok", "in Seoul", "at the hotel"], 0, "\"your bag has gone to Bangkok\"", "listening"),
            mc("Vali trông thế nào?", ["large and blue, with a yellow label", "small and black", "blue with two wheels"], 0, "\"a large blue suitcase with four wheels… a yellow label\"", "listening"),
            true_false("They will deliver the suitcase to his hotel.", True, "\"we'll deliver it to your hotel by tomorrow evening\"", "listening"),
            mc("Suy luận: vì sao anh ấy lo về chiếc laptop?", ["He needs it for work on Monday.", "It is very expensive.", "It has his photos."], 0,
               "Suy luận: \"my work laptop. I need the laptop on Monday.\"", "listening"),
        ]),
        reading("Quy định về hành lý thất lạc", "Delayed and lost baggage: what to do. If your baggage has not arrived, go to the Baggage Service "
                "desk before you leave the arrivals hall. We will give you a reference number. Keep it, because you need it to check "
                "the status online. Most delayed bags arrive within 48 hours, and we deliver them to your address for free. "
                "If you need things urgently, such as a toothbrush or clean clothes, you can buy them and we will pay you back up to "
                "1,500,000 dong. Keep all receipts. If we have not found your bag after 21 days, it is officially lost, and you can claim "
                "compensation. Please note: we do not pay for cash, jewellery or electronic devices in checked baggage, so always carry "
                "these items in your hand luggage. Damaged bags must be reported within 7 days. You can also report a problem in our app. "
                "Contact us: baggage@vietair.vn.", [
            mc("Bạn phải đến quầy dịch vụ hành lý khi nào?", ["before you leave the arrivals hall", "within 48 hours", "after 21 days"], 0, "\"before you leave the arrivals hall\"", "reading"),
            mc("Hầu hết hành lý chậm đến trong bao lâu?", ["48 hours", "7 days", "21 days"], 0, "\"Most delayed bags arrive within 48 hours\"", "reading"),
            numbers(k + "3", "We will pay you back up to one million five hundred thousand dong.", "Hãng hoàn tối đa bao nhiêu tiền mua đồ cần thiết?", "NUMBER", ["1500000", "1,500,000"], "1,500,000 đồng."),
            true_false("The airline pays for a laptop in checked baggage.", False, "\"we do not pay for … electronic devices in checked baggage\"", "reading"),
            mc("Khi nào hành lý được coi là mất hẳn?", ["after 21 days", "after 48 hours", "after 7 days"], 0, "\"after 21 days, it is officially lost\"", "reading"),
        ]),
        speaking(["My suitcase hasn't arrived.", "It's a large blue suitcase with four wheels.", "Will you deliver it to my hotel?"]),
    ]))

# L9 Video call with family -----------------------------------------------------------
k = lesson("l9")
lessons.append(a2_lesson(
    "a2-w2-l9-video-call-with-family", "Video call with family",
    "Gọi video về nhà: xử lý mạng chập chờn, kể việc đã làm trong tuần, hỏi thăm gia đình. Ôn tập hiện tại hoàn thành, quá khứ đơn và quá khứ tiếp diễn.",
    [
        pronunciation("Ôn: rút gọn và đọc yếu trong câu hỏi", "Have you…? → /həv jə/, Has Dad…? → /həz dæd/, What have you…? → /ˈwʌtəv jə/. "
                      "Câu trả lời ngắn đọc mạnh: Yes, I have. /hæv/", ["contract", "h-drop"], [
            connected_dictation(k + "1", "What have you done this week?", "/ˈwʌtəv jə dʌn ðɪs wiːk/", "h-drop", "what have → /ˈwʌtəv/."),
            heard(k + "1", "Has Dad been to the doctor yet?", ["Has Dad been to the doctor yet?", "Has Dad gone to the doctor yet?", "Is Dad at the doctor yet?"], 0,
                  "been to = đã đi khám (và đã về).", HDROP),
            mc("Trả lời ngắn: Have you eaten yet? — Yes, I ___.", ["have", "did", "eaten"], 0, "Yes, I have. (have đọc mạnh /hæv/)", CONTRACT),
            stress(k + "1", "connection", ["con", "nec", "tion"], 1, "con-NEC-tion: nhấn âm trước -tion.", STRESS),
        ]),
        vocabulary("Gọi video", ["a2-video-call", "a2-can-you-hear-me", "a2-cut-out", "a2-reconnect", "a2-microphone", "a2-connection",
                                 "a2-signal", "a2-freeze", "a2-homesick", "a2-keep-in-touch", "a2-lately", "a2-headphones"], [
            mc("\"You're cutting out\" nghĩa là gì?", ["Tiếng của bạn bị ngắt quãng.", "Bạn đang cắt giấy.", "Bạn đi ra ngoài à?"], 0, "cut out = mất tiếng từng đoạn.", "vocab:calls"),
            mc("\"The picture is frozen\" nghĩa là gì?", ["Hình bị đứng.", "Ảnh bị mờ.", "Trời lạnh quá."], 0, "freeze/frozen = đứng hình.", "vocab:calls"),
            mc("\"I feel homesick\" nghĩa là gì?", ["Tôi nhớ nhà.", "Tôi bị ốm ở nhà.", "Tôi muốn ở nhà."], 0, "homesick = nhớ nhà.", "vocab:calls"),
            mc("\"Let me reconnect\" nghĩa là gì?", ["Để tôi kết nối lại.", "Để tôi gọi người khác.", "Để tôi tắt máy."], 0, "re + connect = kết nối lại.", "vocab:calls"),
        ]),
        grammar("Ôn tập: tuần này, hôm qua, lúc đó",
                "Tuần này / đến giờ: hiện tại hoàn thành (I've finished the project this week). Hôm qua, thời điểm cụ thể: quá khứ đơn "
                "(I went to the gym yesterday). Đang làm gì lúc đó: quá khứ tiếp diễn (I was cooking when you called).",
                "g17-present-perfect", [
            fill("I ___ (finish) my big project this week.", ["have finished", "'ve finished"], "this week (chưa hết) → have finished.", G17),
            fill("Yesterday I ___ (go) to a Vietnamese restaurant here.", ["went"], "Yesterday → quá khứ đơn.", G8),
            fill("Sorry, I ___ (cook) when you called earlier.", ["was cooking"], "Đang làm lúc cuộc gọi đến → was cooking.", G15),
            mc("___ Dad been to the doctor yet?", ["Has", "Have", "Did"], 0, "Dad → Has.", G17),
            error_correction("I have spoke to my manager about a holiday.", 2, ["spoken"], "have + V3: speak → spoken.", G17),
            mc("We ___ to Hoi An last month. Have you ever been there?", ["went", "have gone", "go"], 0, "last month → quá khứ đơn.", G8),
            translate("Mẹ đã ăn tối chưa?", ["Have you had dinner yet, Mum?", "Mum, have you had dinner yet?", "Have you eaten dinner yet, Mum?"], "Have you had … yet?", G17),
        ]),
        listening(k, "Gọi video về nhà", [
            ("A", "Hello? Hello? Can you hear me? The picture is frozen!"),
            ("B", "Mum, you're cutting out. Let me reconnect. One moment."),
            ("A", "OK, I can see you now. How are you? You look thin!"),
            ("B", "I'm fine, Mum. I've been very busy this week. I've just finished a big project."),
            ("A", "Have you eaten properly? Have you cooked anything?"),
            ("B", "Yes! I made pho on Sunday. It wasn't as good as yours, but my colleagues loved it."),
            ("A", "Good. Has your company given you a holiday for Tet yet?"),
            ("B", "Not yet. I've asked my manager, but she hasn't replied. How's Dad? Has he been to the doctor yet?"),
            ("A", "Yes, he went yesterday. His blood pressure is better now."),
            ("B", "That's great news. And has Linh found a job?"),
            ("A", "She's had two interviews this month. She's waiting for an answer."),
            ("B", "Tell her good luck from me. Mum, I've been a bit homesick lately."),
            ("A", "Oh, sweetheart. We miss you too. Your room is ready for Tet."),
            ("B", "I miss your cooking most! Sorry, the signal's bad again. I'll call you on Sunday."),
            ("A", "OK. Love you. Eat well!"),
        ], [
            mc("Vì sao lúc đầu họ không nghe rõ?", ["The connection was bad.", "Mum's microphone was off.", "It was too noisy."], 0, "\"The picture is frozen!\" — \"you're cutting out\"", "listening"),
            mc("Anh ấy đã nấu món gì?", ["pho", "bun cha", "spring rolls"], 0, "\"I made pho on Sunday.\"", "listening"),
            true_false("His manager has already given him a holiday for Tet.", False, "\"I've asked my manager, but she hasn't replied.\"", "listening"),
            mc("Bố đi khám khi nào?", ["yesterday", "last week", "not yet"], 0, "\"he went yesterday\"", "listening"),
            mc("Suy luận: Linh đang ở tình huống nào?", ["She is looking for a job.", "She has just got a new job.", "She is ill."], 0,
               "Suy luận: \"She's had two interviews this month. She's waiting for an answer.\"", "listening"),
            connected_dictation(k + "2", "I've been a bit homesick lately.", "/aɪv bɪn ə bɪt ˈhoʊmsɪk ˈleɪtli/", "contract", "I've been → /aɪv bɪn/."),
        ]),
        reading("Tin nhắn của mẹ", "Hi son! It was so good to see your face yesterday, even with the bad connection. Since we talked, a few "
                "things have happened. Linh has got the job! The company called her this morning. She starts on the first of next month, "
                "and she's already bought new clothes for the office. Your dad has started walking every evening, like the doctor said. "
                "He has lost two kilos already and he's very proud of himself. I've cleaned your room and put new curtains up for Tet. "
                "Your grandmother has asked about you three times this week. Please call her. She doesn't use video calls, so just phone her "
                "normally. Have you asked your manager about the holiday again? Try to book your train ticket early, because the trains "
                "are always full at Tet. And please don't eat instant noodles every night! I've sent you some dried fish and a jar of "
                "chilli sauce by post. Love, Mum", [
            mc("Tin vui về Linh là gì?", ["She has got the job.", "She is getting married.", "She has moved house."], 0, "\"Linh has got the job!\"", "reading"),
            mc("Bố đã giảm bao nhiêu cân?", ["two kilos", "five kilos", "one kilo"], 0, "\"He has lost two kilos already\"", "reading"),
            true_false("The grandmother uses video calls.", False, "\"She doesn't use video calls\"", "reading"),
            mc("Mẹ khuyên điều gì về vé tàu?", ["Book it early.", "Buy it at the station.", "Take a plane instead."], 0, "\"Try to book your train ticket early\"", "reading"),
            mc("Mẹ đã làm gì cho phòng của con?", ["cleaned it and put up new curtains", "painted it", "bought a new bed"], 0, "\"I've cleaned your room and put new curtains up\"", "reading"),
        ]),
        speaking(["You're cutting out. Let me reconnect.", "I've just finished a big project.", "Has Dad been to the doctor yet?"]),
    ]))

# Checkpoint lesson (week review) ----------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a2-w2-review", "title": "Week 2 review", "estimatedMinutes": 30,
    "description": "Ôn tập tuần 2: hiện tại hoàn thành với ever / never, just / already / yet, been / gone; kinh nghiệm, tin mới, khách sạn và hành lý.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 2",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý, có một trục trặc cần xử lý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 3 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a2-w2-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "PRONUNCIATION"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("Have you ever ___ (ride) an elephant?", ["ridden"], "ride → ridden.", G17),
            fill("I've never ___ (fly) business class.", ["flown"], "fly → flown.", G17),
            mc("She's ___ left. You missed her by two minutes.", ["just", "yet", "ever"], 0, "vừa mới → just.", G17),
            mc("Have you finished the report ___?", ["yet", "already", "just"], 0, "Câu hỏi → yet.", G17),
            mc("Where's Nam? — He's ___ to the bank. He'll be back soon.", ["gone", "been", "went"], 0, "Đi và chưa về → gone.", G17),
            mc("I ___ that film last Saturday.", ["saw", "have seen", "have saw"], 0, "last Saturday → quá khứ đơn.", G8),
            error_correction("Have you ever drank coconut coffee?", 3, ["drunk"], "drink → drunk.", G17),
            error_correction("My parents has already booked the tickets.", 2, ["have"], "My parents → have.", G17),
            reorder("I haven't told my manager yet.", "haven't + V3 + … + yet.", G17),
            translate("Tôi vừa mới gửi email cho bạn.", ["I've just sent you an email.", "I have just sent you an email.", "I've just emailed you."], "have + just + sent.", G17),
            contraction(k + "1", "She's already gone home.", "/ʃiːz ɔːlˈredi ɡɔːn hoʊm/", "She's = she has: /ʃiːz/."),
            stress(k + "1", "adventure", ["ad", "ven", "ture"], 1, "ad-VEN-ture: nhấn âm giữa.", STRESS),
        ],
    }],
})

# AI role-play (Task D13): one scenario per situation lesson.
ROLE_PLAYS = {
    "a2-w2-l1-travel-experiences": "a2-w2-travel-experiences",
    "a2-w2-l2-sharing-news": "a2-w2-sharing-news",
    "a2-w2-l3-food-you-have-tried": "a2-w2-food-you-have-tried",
    "a2-w2-l4-films-and-books": "a2-w2-films-and-books",
    "a2-w2-l5-checking-before-a-trip": "a2-w2-checking-before-a-trip",
    "a2-w2-l6-visiting-a-new-home": "a2-w2-visiting-a-new-home",
    "a2-w2-l7-hotel-problems": "a2-w2-hotel-problems",
    "a2-w2-l8-lost-luggage": "a2-w2-lost-luggage",
    "a2-w2-l9-video-call-with-family": "a2-w2-video-call-with-family",
}

finish(lessons, {
    "slug": "a2-week-2", "title": "Week 2 · Experiences", "track": "CORE", "orderIndex": 2,
    "description": "Kinh nghiệm du lịch, chia sẻ tin mới, món ăn đã thử, phim và sách, kiểm tra trước chuyến đi, thăm nhà mới, sự cố khách sạn, "
                   "mất hành lý và gọi video về nhà. Ngữ pháp: hiện tại hoàn thành với ever / never, just / already / yet.",
    "icon": "plane", "emoji": "🧳", "color": "blue",
}, ROLE_PLAYS)
