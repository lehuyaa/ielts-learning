"""Authoring source for A1 Week 5 · Home and Neighbourhood.

Grammar: G10 Wh- questions · G11 object pronouns and possessives (my / mine,
whose) · review G1-G3, G5. Sounds: long and short vowels in sentences
(/iː/–/ɪ/, /uː/–/ʊ/, /e/–/æ/, /ʌ/–/ɑː/) · plural and 3rd person -s ·
2-syllable word stress. Helpers: lesson_kit.py.

Usage (from content/a1):
    python3 build_week5.py [--vocab ../a1-vocabulary/out/a1_rows.json]
Outputs: week-5.json, audio_manifest_week-5.tsv
"""
from lesson_kit import *  # noqa: F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week

start_week(
    5,
    # Speaker genders per dialogue (A, B, C…), for the TTS voices.
    dialogue_voices={"l1": "MF", "l2": "MF", "l3": "MF", "l4": "FM", "l5": "MF",
                     "l6": "FM", "l7": "MF", "l8": "FM", "l9": "MF"},
    reading_genres={"l1": "ARTICLE", "l2": "ARTICLE", "l3": "NOTICE", "l4": "MESSAGE", "l5": "NOTICE",
                    "l6": "EMAIL", "l7": "MESSAGE", "l8": "NOTICE", "l9": "ARTICLE"},
)

G1 = "grammar:g1-to-be"
G2 = "grammar:g2-nouns-articles"
G3 = "grammar:g3-present-simple"
G5 = "grammar:g5-there-is-prepositions"
G10 = "grammar:g10-wh-questions"
G11 = "grammar:g11-pronouns-possessives"
ENDING_S = "sound:ending-s"
STRESS = "stress"
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence / word was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


# L1 Describing your home -------------------------------------------------------
k = lesson("l1")
lessons.append({
    "slug": "a1-w5-l1-describing-your-home", "title": "Describing your home",
    "description": "Tả nhà / căn hộ của bạn: có mấy phòng, phòng nào ở đâu. Câu hỏi Wh-: Where…? How many…?",
    "activities": [
        pronunciation("/iː/ và /ɪ/ trong câu", "/iː/ dài, môi kéo sang hai bên (như 'i' kéo dài); /ɪ/ ngắn, thả lỏng. Trong câu vẫn phải giữ độ dài: I live here ≠ I leave here.", ["iː", "ɪ"], [
            minimal_pair(k + "1", [("live", "/lɪv/"), ("leave", "/liːv/")], 0, "'live' có /ɪ/ ngắn.", "sound:ɪ"),
            minimal_pair(k + "2", [("sit", "/sɪt/"), ("seat", "/siːt/")], 1, "'seat' có /iː/ dài.", "sound:iː"),
            heard(k + "1", "I live near the park.", ["I live near the park.", "I leave near the park."], 0, "live /lɪv/ ngắn: 'I live near the park' = tôi sống gần công viên.", "sound:ɪ"),
            ipa_to_word("/ˈkɪtʃɪn/", ["kitchen", "chicken", "keeping"], 0, "kitchen /ˈkɪtʃɪn/: hai âm /ɪ/ ngắn.", "sound:ɪ"),
        ]),
        vocabulary("Các phòng trong nhà", ["a1-house", "a1-apartment", "a1-room", "a1-bedroom", "a1-bathroom", "a1-kitchen",
                                           "a1-living-room", "a1-dining-room", "a1-garden", "a1-floor", "a1-stairs", "a1-window"], [
            mc("\"Living room\" là phòng nào?", ["phòng khách", "phòng ngủ", "phòng ăn"], 0, "living room = phòng khách.", "vocab:home"),
            mc("\"Upstairs\" nghĩa là gì?", ["trên tầng", "dưới tầng", "ngoài sân"], 0, "up + stairs: ở tầng trên.", "vocab:home"),
            mc("\"A flat\" (Anh) giống từ nào?", ["an apartment", "a garden", "a floor"], 0, "flat (Anh) = apartment (Mỹ) = căn hộ.", "vocab:home"),
        ]),
        grammar("Hỏi về nhà: Where…? How many…?", "Từ để hỏi + is/are + chủ ngữ: Where is the bathroom? Từ để hỏi + do/does + chủ ngữ + động từ: Where do you live? How many + danh từ số nhiều: How many rooms are there?", "g10-wh-questions", [
            fill("___ do you live? — In a flat in Cau Giay.", ["Where"], "Hỏi nơi chốn → Where.", G10),
            fill("How ___ bedrooms are there? — Two.", ["many"], "bedrooms đếm được → How many.", G10),
            mc("___ is the bathroom? — It's next to the kitchen.", ["Where", "What", "Who"], 0, "Hỏi vị trí → Where.", G10),
            error_correction("Where does you live?", 1, ["do"], "you → trợ động từ do: Where do you live?", G10),
            reorder("How many rooms are there in your flat?", "How many + danh từ + are there…?", G10),
        ]),
        listening(k, "Căn hộ mới của Hoa", [
            ("A", "I hear you have a new flat, Hoa. Where is it?"), ("B", "It's in Tay Ho, near the lake."),
            ("A", "Nice! How many rooms are there?"), ("B", "There are two bedrooms, a living room, a kitchen and a bathroom."),
            ("A", "Is it big?"), ("B", "Not very big, but it has a small balcony. I love it."),
            ("A", "Which floor is it on?"), ("B", "The seventh floor. There's a lift, so it's OK."),
        ], [
            mc("Căn hộ của Hoa ở đâu?", ["in Tay Ho, near the lake", "in Cau Giay, near a park", "in the city centre"], 0, "\"It's in Tay Ho, near the lake.\"", "listening"),
            mc("Căn hộ có mấy phòng ngủ?", ["two", "one", "three"], 0, "\"There are two bedrooms…\"", "listening"),
            numbers(k + "1", "The seventh floor.", "Căn hộ ở tầng mấy?", "NUMBER", ["7"], "seventh = thứ bảy."),
            true_false("The flat is very big.", False, "\"Not very big, but it has a small balcony.\"", "listening"),
        ]),
        reading("Nhà tôi", "My home. I live in a small house in Hai Phong with my wife and our two children. Downstairs there is a living room, a kitchen and a small bathroom. Upstairs there are three bedrooms. My favourite room is the kitchen because it's big and bright. We have a small garden in front of the house with some flowers and a mango tree. The house is old, but we love it.", [
            mc("Người viết sống với ai?", ["his wife and two children", "his parents", "his friends"], 0, "\"with my wife and our two children\"", "reading"),
            mc("Trên tầng có gì?", ["three bedrooms", "a kitchen", "a living room"], 0, "\"Upstairs there are three bedrooms.\"", "reading"),
            true_false("His favourite room is the living room.", False, "Phòng thích nhất là bếp (the kitchen).", "reading"),
            true_false("There is a mango tree in the garden.", True, "\"some flowers and a mango tree\"", "reading"),
        ]),
        speaking(["I live in a flat near the lake.", "There are two bedrooms and a kitchen.", "How many rooms are there?"]),
    ],
})

# L2 Your neighbourhood ---------------------------------------------------------
k = lesson("l2")
lessons.append({
    "slug": "a1-w5-l2-your-neighbourhood", "title": "Your neighbourhood",
    "description": "Giới thiệu khu phố: có gì gần nhà, ở đâu, cách bao xa. Ôn there is / are và Where / How far.",
    "activities": [
        pronunciation("/uː/ và /ʊ/", "/uː/ dài, môi tròn và đẩy ra (food, school); /ʊ/ ngắn, môi thả lỏng (good, look). pool ≠ pull, fool ≠ full.", ["uː", "ʊ"], [
            minimal_pair(k + "1", [("pool", "/puːl/"), ("pull", "/pʊl/")], 0, "'pool' có /uː/ dài.", "sound:uː"),
            minimal_pair(k + "2", [("fool", "/fuːl/"), ("full", "/fʊl/")], 1, "'full' có /ʊ/ ngắn.", "sound:ʊ"),
            minimal_pair(k + "3", [("Luke", "/luːk/"), ("look", "/lʊk/")], 1, "'look' có /ʊ/ ngắn.", "sound:ʊ"),
            ipa_to_word("/skuːl/", ["school", "skill", "scale"], 0, "school /skuːl/: /uː/ dài.", "sound:uː"),
        ]),
        vocabulary("Quanh nhà", ["a1-street", "a1-park", "a1-supermarket", "a1-market", "a1-school", "a1-hospital",
                                 "a1-bank", "a1-near", "a1-far", "a1-quiet", "a1-noisy", "a1-neighbor"], [
            mc("\"My street is noisy\" nghĩa là gì?", ["Phố nhà tôi ồn ào", "Phố nhà tôi yên tĩnh", "Phố nhà tôi rất dài"], 0, "noisy = ồn; quiet = yên tĩnh.", "vocab:neighbourhood"),
            mc("\"It's a five-minute walk\" nghĩa là gì?", ["Đi bộ năm phút", "Năm phút đi xe", "Năm cây số"], 0, "a five-minute walk = đi bộ mất năm phút.", "vocab:neighbourhood"),
            mc("Từ trái nghĩa với 'near'", ["far", "next to", "quiet"], 0, "near (gần) ↔ far (xa).", "vocab:neighbourhood"),
        ]),
        grammar("Is there…? Where is…? How far…?", "Is there a + danh từ số ít…? / Are there any + số nhiều…? Trả lời: Yes, there is. / No, there aren't. Hỏi khoảng cách: How far is it? — It's about 500 metres.", "g10-wh-questions", [
            fill("___ there a supermarket near your house? — Yes, there is.", ["Is"], "a supermarket số ít → Is there…?", G5),
            fill("Are there ___ good restaurants here? — Yes, there are some.", ["any"], "Câu hỏi với số nhiều → any.", G5),
            mc("How ___ is the bank? — About ten minutes on foot.", ["far", "many", "old"], 0, "Hỏi khoảng cách → How far.", G10),
            error_correction("There are a big park near my house.", 1, ["is"], "a big park số ít → There is.", G5),
            translate("Gần nhà tôi có một cái chợ.", ["There is a market near my house.", "There's a market near my house.", "There is a market near my home."], "There is + a market + near my house.", G5),
        ]),
        listening(k, "Khu phố mới", [
            ("A", "How do you like your new neighbourhood?"), ("B", "I really like it. It's quiet, and the people are friendly."),
            ("A", "Is there a supermarket near you?"), ("B", "Yes, there's one on the corner, and there's a market every morning."),
            ("A", "What about schools for your son?"), ("B", "There's a good school about one kilometre away. He walks there."),
            ("A", "And a park?"), ("B", "No, there isn't a park. That's the only problem."),
        ], [
            true_false("The neighbourhood is noisy.", False, "\"It's quiet, and the people are friendly.\"", "listening"),
            mc("Siêu thị ở đâu?", ["on the corner", "next to the school", "one kilometre away"], 0, "\"there's one on the corner\"", "listening"),
            numbers(k + "1", "There's a good school about one kilometre away.", "Trường học cách nhà bao nhiêu km?", "NUMBER", ["1"], "one kilometre = 1 km."),
            mc("Khu phố thiếu cái gì?", ["a park", "a market", "a school"], 0, "\"No, there isn't a park.\"", "listening"),
        ]),
        reading("Khu phố của tôi", "My neighbourhood. I live on Hang Bac Street in the Old Quarter. It's in the centre of Hanoi, so it's very busy and a bit noisy. There are a lot of small shops, cafes and street food stalls. Hoan Kiem Lake is a five-minute walk from my house. I go there every morning to exercise. There isn't a big supermarket near here, but the market is very close. I love my neighbourhood because it's always full of life.", [
            mc("Người viết sống ở đâu?", ["in the Old Quarter", "near a big supermarket", "outside Hanoi"], 0, "\"on Hang Bac Street in the Old Quarter\"", "reading"),
            true_false("The neighbourhood is very quiet.", False, "\"it's very busy and a bit noisy\"", "reading"),
            mc("Đi bộ ra hồ Hoàn Kiếm mất bao lâu?", ["five minutes", "fifteen minutes", "one hour"], 0, "\"a five-minute walk\"", "reading"),
            true_false("There is a big supermarket near the writer's house.", False, "\"There isn't a big supermarket near here\"", "reading"),
        ]),
        speaking(["Is there a supermarket near your house?", "There's a market every morning.", "The park is a five-minute walk from here."]),
    ],
})

# L3 Household chores -----------------------------------------------------------
k = lesson("l3")
lessons.append({
    "slug": "a1-w5-l3-household-chores", "title": "Household chores",
    "description": "Việc nhà: ai làm gì, bao lâu một lần. Ôn hiện tại đơn và trạng từ tần suất; How often…?",
    "activities": [
        pronunciation("Đuôi -s ngôi thứ ba: /s/, /z/ hay /ɪz/", "Giống đuôi số nhiều: sau âm vô thanh /p/ /k/ /t/ /f/ đọc /s/ (cooks); sau âm hữu thanh đọc /z/ (cleans); sau /s/ /z/ /ʃ/ /tʃ/ /dʒ/ đọc /ɪz/ (washes). Đừng bỏ âm cuối.", [], [
            ending(k + "1", "cooks", "/s/", "Sau /k/ vô thanh → /s/.", ENDING_S),
            ending(k + "2", "cleans", "/z/", "Sau /n/ hữu thanh → /z/.", ENDING_S),
            ending(k + "3", "washes", "/ɪz/", "Sau /ʃ/ → /ɪz/: wash-iz.", ENDING_S),
            ending(k + "4", "tidies", "/z/", "Sau nguyên âm → /z/.", ENDING_S),
        ]),
        vocabulary("Việc nhà", ["a1-clean", "a1-wash", "a1-cook-verb", "a1-dish", "a1-clothes", "a1-garbage",
                                "a1-floor", "a1-bed", "a1-help", "a1-share", "a1-usually", "a1-never"], [
            mc("\"Do the washing-up\" nghĩa là gì?", ["rửa bát", "giặt quần áo", "lau nhà"], 0, "do the washing-up = rửa bát đĩa.", "vocab:chores"),
            mc("\"Take out the rubbish\" nghĩa là gì?", ["đổ rác", "dọn giường", "nấu cơm"], 0, "rubbish (Anh) = garbage (Mỹ) = rác.", "vocab:chores"),
            mc("\"How often do you…?\" hỏi về điều gì?", ["bao lâu làm một lần", "làm mất bao lâu", "làm lúc mấy giờ"], 0, "How often = mức độ thường xuyên.", "vocab:chores"),
        ]),
        grammar("How often…? và trạng từ tần suất", "How often do / does + chủ ngữ + động từ? Trả lời: always / usually / often / sometimes / never (đứng trước động từ thường), hoặc every day, once a week, twice a month (cuối câu).", "g10-wh-questions", [
            fill("How ___ do you clean the bathroom? — Once a week.", ["often"], "Hỏi tần suất → How often.", G10),
            fill("My husband ___ (cook) dinner every evening.", ["cooks"], "He → cooks.", G3),
            mc("I ___ do the washing-up after dinner.", ["always", "always do", "am always"], 0, "Trạng từ tần suất đứng trước động từ thường: I always do…", G3),
            error_correction("She wash the clothes on Sunday.", 1, ["washes"], "She → washes (thêm -es).", G3),
            transform("My son makes his bed.", "NEGATIVE", ["My son doesn't make his bed.", "My son does not make his bed."], "makes → doesn't make.", G3),
        ]),
        listening(k, "Ai làm việc nhà?", [
            ("A", "Who does the housework in your family?"), ("B", "We share it. I cook, and my husband does the washing-up."),
            ("A", "That's fair. How often do you clean the house?"), ("B", "We clean the whole house every Saturday morning."),
            ("A", "Do your children help?"), ("B", "Yes. My daughter tidies her room, and my son takes out the rubbish."),
            ("A", "Every day?"), ("B", "Well, he sometimes forgets!"),
        ], [
            mc("Ai rửa bát?", ["her husband", "she does", "her son"], 0, "\"my husband does the washing-up\"", "listening"),
            mc("Cả nhà dọn nhà khi nào?", ["every Saturday morning", "every evening", "on Sunday afternoon"], 0, "\"every Saturday morning\"", "listening"),
            true_false("The son always takes out the rubbish.", False, "\"he sometimes forgets\"", "listening"),
        ]),
        reading("Bảng phân công việc nhà", "Flat 4B — housework. Minh: cooks dinner on Monday, Wednesday and Friday; takes out the rubbish every day. Lan: cooks dinner on Tuesday, Thursday and Saturday; does the shopping. Tuan: cleans the bathroom and the kitchen once a week; waters the plants. Sunday: we eat out! Everyone washes their own dishes. Please don't leave dirty cups in the sink.", [
            mc("Ai đổ rác?", ["Minh", "Lan", "Tuan"], 0, "\"Minh: … takes out the rubbish every day\"", "reading"),
            mc("Ai đi chợ / mua đồ?", ["Lan", "Minh", "Tuan"], 0, "\"Lan: … does the shopping\"", "reading"),
            true_false("They cook at home on Sunday.", False, "\"Sunday: we eat out!\"", "reading"),
            true_false("Tuan cleans the bathroom every day.", False, "Tuấn dọn nhà tắm một lần một tuần (once a week).", "reading"),
        ]),
        speaking(["How often do you clean the house?", "I usually cook dinner.", "My husband does the washing-up."]),
    ],
})

# L4 Meeting a new neighbour ----------------------------------------------------
k = lesson("l4")
lessons.append({
    "slug": "a1-w5-l4-meeting-a-new-neighbour", "title": "Meeting a new neighbour",
    "description": "Chào hỏi hàng xóm mới, giới thiệu gia đình, nhờ giúp. Đại từ tân ngữ: me, him, her, us, them.",
    "activities": [
        pronunciation("/e/ và /æ/", "/e/: miệng mở vừa (như 'e'); /æ/: miệng mở rộng, hàm hạ thấp (giữa 'a' và 'e'). men ≠ man, pen ≠ pan, bed ≠ bad.", ["e", "æ"], [
            minimal_pair(k + "1", [("men", "/men/"), ("man", "/mæn/")], 1, "'man' có /æ/: mở rộng miệng.", "sound:æ"),
            minimal_pair(k + "2", [("bed", "/bed/"), ("bad", "/bæd/")], 0, "'bed' có /e/.", "sound:e"),
            minimal_pair(k + "3", [("said", "/sed/"), ("sad", "/sæd/")], 1, "'sad' có /æ/.", "sound:æ"),
            ipa_to_word("/ˈfæmli/", ["family", "female", "feeling"], 0, "family /ˈfæmli/ có /æ/.", "sound:æ"),
        ]),
        vocabulary("Hàng xóm", ["a1-neighbor", "a1-welcome", "a1-meet", "a1-introduce", "a1-family", "a1-husband",
                                "a1-wife", "a1-son", "a1-daughter", "a1-friendly", "a1-help", "a1-next-to"], [
            mc("\"Welcome to the building!\" nghĩa là gì?", ["Chào mừng đến tòa nhà!", "Tòa nhà này đẹp quá!", "Bạn ở tòa nào?"], 0, "welcome = chào mừng.", "vocab:neighbours"),
            mc("\"Next door\" nghĩa là gì?", ["nhà bên cạnh", "cửa sau", "tầng trên"], 0, "live next door = ở nhà bên cạnh.", "vocab:neighbours"),
            mc("\"Let me know if you need anything\" nghĩa là gì?", ["Cần gì cứ báo tôi nhé", "Tôi không biết gì cả", "Bạn cần gì vậy?"], 0, "Câu lịch sự khi mới quen hàng xóm.", "vocab:neighbours"),
        ]),
        grammar("Đại từ tân ngữ: me, him, her, us, them", "Sau động từ hoặc giới từ dùng tân ngữ: me, you, him, her, it, us, them. Can you help me? I know him. Come with us.", "g11-pronouns-possessives", [
            fill("This is my wife. Do you know ___? (cô ấy)", ["her"], "Sau động từ: her.", G11),
            fill("Can you help ___? I can't open this door. (tôi)", ["me"], "help + me.", G11),
            mc("Our children are at school. You can meet ___ later.", ["them", "they", "their"], 0, "Sau động từ: them.", G11),
            error_correction("Come and have dinner with we on Sunday.", 5, ["us"], "Sau giới từ with: us.", G11),
            translate("Rất vui được gặp anh ấy.", ["Nice to meet him.", "It's nice to meet him.", "It is nice to meet him."], "meet + him.", G11),
        ]),
        listening(k, "Hàng xóm mới", [
            ("A", "Hi! Are you the new family in 302?"), ("B", "Yes, we moved in on Monday. I'm Duc."),
            ("A", "Nice to meet you, Duc. I'm Mai. I live next door, in 304."), ("B", "Nice to meet you too. This is my son, Bao."),
            ("A", "Hello, Bao! My daughter is about the same age. You can play with her."), ("B", "Great. He doesn't know anyone here yet."),
            ("A", "Let me know if you need anything."), ("B", "Thank you, that's very kind."),
        ], [
            numbers(k + "1", "I live next door, in three oh four.", "Mai sống ở phòng số mấy?", "NUMBER", ["304"], "three oh four = 304."),
            mc("Gia đình Đức chuyển đến khi nào?", ["on Monday", "last month", "yesterday"], 0, "\"we moved in on Monday\"", "listening"),
            true_false("Bao knows a lot of children in the building.", False, "\"He doesn't know anyone here yet.\"", "listening"),
        ]),
        reading("Tin nhắn cho hàng xóm", "Hi, I'm Lan from flat 501. Welcome to our building! My husband and I live upstairs with our two cats. If you need help with anything, just call us. The building manager is Mr Hai. You can find him in the office on the ground floor from 8 a.m. to 5 p.m. The rubbish room is next to the lift. Have a great first week! Lan", [
            mc("Lan sống ở đâu?", ["flat 501, upstairs", "the ground floor", "next to the lift"], 0, "\"I'm Lan from flat 501… we live upstairs\"", "reading"),
            mc("Gặp quản lý tòa nhà ở đâu?", ["in the office on the ground floor", "in flat 501", "next to the lift"], 0, "\"in the office on the ground floor\"", "reading"),
            true_false("Lan has two dogs.", False, "\"with our two cats\"", "reading"),
            true_false("The rubbish room is next to the lift.", True, "\"The rubbish room is next to the lift.\"", "reading"),
        ]),
        speaking(["Hi, I'm your new neighbour.", "Nice to meet you. This is my son.", "Let me know if you need anything."]),
    ],
})

# L5 At the supermarket ---------------------------------------------------------
k = lesson("l5")
lessons.append({
    "slug": "a1-w5-l5-at-the-supermarket", "title": "At the supermarket",
    "description": "Tìm hàng trong siêu thị, hỏi nhân viên: Where can I find…? Đại từ it / them. Đuôi số nhiều -s.",
    "activities": [
        pronunciation("Đuôi số nhiều trong câu", "Đọc rõ đuôi -s/-es khi nói nhanh: two apples /z/, three grapes /s/, some oranges /ɪz/. Nghe đuôi để biết là một hay nhiều.", [], [
            ending(k + "1", "oranges", "/ɪz/", "Sau /dʒ/ → /ɪz/: or-in-jiz.", ENDING_S),
            ending(k + "2", "grapes", "/s/", "Sau /p/ vô thanh → /s/.", ENDING_S),
            ending(k + "3", "eggs", "/z/", "Sau /ɡ/ hữu thanh → /z/.", ENDING_S),
            heard(k + "1", "I need two bottles of water.", ["I need two bottles of water.", "I need two bottle of water."], 0, "bottles có đuôi /z/: hai chai.", ENDING_S),
        ]),
        vocabulary("Trong siêu thị", ["a1-supermarket", "a1-fruit", "a1-vegetable", "a1-milk", "a1-bread", "a1-egg",
                                      "a1-rice", "a1-meat", "a1-bottle", "a1-bag", "a1-look-for", "a1-find"], [
            mc("\"I'm looking for the rice\" nghĩa là gì?", ["Tôi đang tìm gạo", "Tôi đang nhìn gạo", "Tôi muốn nấu cơm"], 0, "look for = tìm.", "vocab:shopping"),
            mc("\"Aisle 5\" ở siêu thị là gì?", ["dãy kệ số 5", "quầy thu ngân số 5", "tầng 5"], 0, "aisle /aɪl/ = lối đi giữa các kệ hàng.", "vocab:shopping"),
            mc("\"Do you need a bag?\" nghĩa là gì?", ["Bạn có cần túi không?", "Bạn có mang túi không?", "Túi này của bạn à?"], 0, "Câu thu ngân hay hỏi.", "vocab:shopping"),
        ]),
        grammar("it / them thay cho đồ vật", "Dùng it cho một vật, them cho nhiều vật, đứng sau động từ hoặc giới từ: Where are the eggs? — I can't find them. The milk? It's in the fridge — take it from there.", "g11-pronouns-possessives", [
            fill("I love these biscuits. I buy ___ every week.", ["them"], "these biscuits (số nhiều) → them.", G11),
            fill("Where's the bread? I can't find ___.", ["it"], "the bread → it.", G11),
            mc("The eggs are in aisle 3. You can find ___ next to the milk.", ["them", "it", "they"], 0, "the eggs → them (sau động từ).", G11),
            fill("Excuse me, ___ can I find the coffee?", ["where", "Where"], "Hỏi vị trí → Where.", G10),
            error_correction("Where are the eggs? I can't find it.", 8, ["them"], "the eggs (số nhiều) → them.", G11),
        ]),
        listening(k, "Tìm hàng trong siêu thị", [
            ("A", "Excuse me, where can I find the rice?"), ("B", "It's in aisle four, next to the noodles."),
            ("A", "Thanks. And do you have brown bread?"), ("B", "Yes, we do. You can find it in the bakery, at the back."),
            ("A", "Great. What about eggs?"), ("B", "They're in the fridge near the checkout."),
            ("A", "Thank you so much."), ("B", "You're welcome."),
        ], [
            numbers(k + "1", "It's in aisle four, next to the noodles.", "Gạo ở dãy kệ số mấy?", "NUMBER", ["4"], "aisle four = dãy 4."),
            mc("Bánh mì nâu ở đâu?", ["in the bakery, at the back", "next to the noodles", "near the checkout"], 0, "\"in the bakery, at the back\"", "listening"),
            mc("Trứng ở đâu?", ["in the fridge near the checkout", "in aisle four", "in the bakery"], 0, "\"in the fridge near the checkout\"", "listening"),
        ]),
        reading("Thông báo siêu thị", "Green Mart — weekend offers. Fruit and vegetables: buy 2 kilos, get 10% off. Fresh bread: 2 for 1 after 7 p.m. Eggs: 30,000 dong for 10. Milk: 25,000 dong a bottle. We are open from 7 a.m. to 10 p.m. every day. Bring your own bag and get 500 dong off. Ask our staff if you can't find something!", [
            mc("Bánh mì có ưu đãi gì?", ["2 for 1 after 7 p.m.", "10% off", "free in the morning"], 0, "\"Fresh bread: 2 for 1 after 7 p.m.\"", "reading"),
            mc("10 quả trứng giá bao nhiêu?", ["30,000 dong", "25,000 dong", "10,000 dong"], 0, "\"Eggs: 30,000 dong for 10.\"", "reading"),
            true_false("The supermarket closes at 9 p.m.", False, "Mở cửa đến 10 giờ tối (10 p.m.).", "reading"),
            true_false("You get money off if you bring your own bag.", True, "\"Bring your own bag and get 500 dong off.\"", "reading"),
        ]),
        speaking(["Excuse me, where can I find the rice?", "I can't find them.", "Do you have brown bread?"]),
    ],
})

# L6 Paying bills ---------------------------------------------------------------
k = lesson("l6")
lessons.append({
    "slug": "a1-w5-l6-paying-bills", "title": "Paying bills",
    "description": "Trả tiền điện, nước, internet: bao nhiêu, khi nào, trả thế nào. Sở hữu: my / your / our bill, Whose…? Trọng âm từ hai âm tiết.",
    "activities": [
        pronunciation("Trọng âm từ hai âm tiết", "Đa số danh từ hai âm tiết nhấn âm đầu (MON-ey, WA-ter, PAY-ment); nhiều động từ nhấn âm sau (re-PAIR, pre-FER). Nhấn đúng âm thì người nghe mới hiểu.", [], [
            stress(k + "1", "money", ["mon", "ey"], 0, "MON-ey: nhấn âm đầu."),
            stress(k + "2", "water", ["wa", "ter"], 0, "WA-ter: nhấn âm đầu."),
            stress(k + "3", "receipt", ["re", "ceipt"], 1, "re-CEIPT: nhấn âm sau (chữ p câm)."),
            stress(k + "4", "account", ["ac", "count"], 1, "ac-COUNT: nhấn âm sau."),
        ]),
        vocabulary("Hóa đơn", ["a1-bill", "a1-pay", "a1-money", "a1-cash", "a1-credit-card", "a1-internet",
                               "a1-water", "a1-light", "a1-month", "a1-online", "a1-price", "a1-cost"], [
            mc("\"Electricity bill\" là gì?", ["hóa đơn tiền điện", "hóa đơn tiền nước", "hóa đơn internet"], 0, "electricity = điện.", "vocab:bills"),
            mc("\"Pay online\" nghĩa là gì?", ["trả tiền trực tuyến", "trả tiền mặt", "trả sau"], 0, "online = trên mạng.", "vocab:bills"),
            mc("\"Due date\" của hóa đơn là gì?", ["hạn thanh toán", "ngày nhận", "ngày in"], 0, "due date = hạn phải trả.", "vocab:bills"),
        ]),
        grammar("my bill, ours, Whose…?", "Tính từ sở hữu đi với danh từ: my / your / his / her / our / their bill. Đại từ sở hữu đứng một mình: mine / yours / his / hers / ours / theirs. Hỏi chủ sở hữu: Whose bill is this? — It's ours.", "g11-pronouns-possessives", [
            fill("___ bill is this? — It's the landlord's.", ["Whose"], "Hỏi chủ sở hữu → Whose.", G11),
            fill("This is not my bill. It's ___. (của bạn)", ["yours"], "Đứng một mình → yours.", G11),
            mc("We pay ___ internet bill online.", ["our", "ours", "us"], 0, "Trước danh từ → our.", G11),
            error_correction("Is this receipt your?", 3, ["yours"], "Đứng một mình (không có danh từ) → yours.", G11),
            fill("How ___ is the water bill this month? — 120,000 dong.", ["much"], "Hỏi số tiền → How much.", G10),
        ]),
        listening(k, "Hỏi về hóa đơn", [
            ("A", "Hi, I live in flat 6A. I have a question about my electricity bill."), ("B", "Sure. What's the problem?"),
            ("A", "It's eight hundred thousand dong this month. Usually it's about four hundred."), ("B", "Let me check. Oh, this is the bill for two months, July and August."),
            ("A", "I see. When do I have to pay it?"), ("B", "Before the fifteenth. You can pay online or here in the office."),
        ], [
            numbers(k + "1", "It's eight hundred thousand dong this month.", "Hóa đơn tháng này bao nhiêu nghìn đồng?", "NUMBER", ["800", "800000", "800,000", "800.000"], "eight hundred thousand = 800.000."),
            mc("Vì sao hóa đơn cao?", ["It's for two months.", "The price went up.", "It's the wrong flat."], 0, "\"this is the bill for two months\"", "listening"),
            mc("Phải trả trước ngày nào?", ["the fifteenth", "the fifth", "the fiftieth"], 0, "\"Before the fifteenth.\"", "listening"),
        ]),
        reading("Email nhắc trả tiền", "Dear residents, this is a reminder about your bills for October. Water: 85,000 dong. Internet: 220,000 dong. Building service fee: 300,000 dong. Please pay before 10 November. You can pay by bank transfer or in cash at the office on the ground floor. Please write your flat number on the transfer. If you have any questions, call us on 024 3567 8899. Thank you, Building Management", [
            mc("Tiền internet bao nhiêu?", ["220,000 dong", "85,000 dong", "300,000 dong"], 0, "\"Internet: 220,000 dong.\"", "reading"),
            mc("Hạn trả là ngày nào?", ["10 November", "10 October", "1 November"], 0, "\"Please pay before 10 November.\"", "reading"),
            true_false("You can only pay in cash.", False, "\"by bank transfer or in cash\"", "reading"),
            true_false("You should write your flat number on the transfer.", True, "\"Please write your flat number on the transfer.\"", "reading"),
        ]),
        speaking(["I have a question about my bill.", "When do I have to pay it?", "Can I pay online?"]),
    ],
})

# L7 Calling a repair service ---------------------------------------------------
k = lesson("l7")
lessons.append({
    "slug": "a1-w5-l7-calling-a-repair-service", "title": "Calling a repair service",
    "description": "Gọi thợ sửa: cái gì hỏng, ở đâu, khi nào đến, giá bao nhiêu. Câu hỏi Wh- với do / does và Who / What làm chủ ngữ.",
    "activities": [
        pronunciation("/ʌ/ và /ɑː/", "/ʌ/ ngắn, miệng mở vừa (cut, come, much); /ɑː/ dài, miệng mở rộng (hot, stop, problem). luck ≠ lock, cup ≠ cop.", ["ʌ", "ɑː"], [
            minimal_pair(k + "1", [("luck", "/lʌk/"), ("lock", "/lɑːk/")], 1, "'lock' có /ɑː/ dài, mở rộng miệng.", "sound:ɑː"),
            minimal_pair(k + "2", [("cup", "/kʌp/"), ("cop", "/kɑːp/")], 0, "'cup' có /ʌ/ ngắn.", "sound:ʌ"),
            minimal_pair(k + "3", [("duck", "/dʌk/"), ("dock", "/dɑːk/")], 0, "'duck' có /ʌ/.", "sound:ʌ"),
            ipa_to_word("/ˈprɑːbləm/", ["problem", "probably", "program"], 0, "problem /ˈprɑːbləm/: /ɑː/ ở âm đầu.", "sound:ɑː"),
        ]),
        vocabulary("Sửa chữa", ["a1-broken", "a1-problem", "a1-machine", "a1-fridge", "a1-air-conditioner", "a1-light",
                                "a1-door", "a1-water", "a1-check", "a1-come", "a1-cost", "a1-tomorrow"], [
            mc("\"The fridge is broken\" nghĩa là gì?", ["Tủ lạnh bị hỏng", "Tủ lạnh bị bẩn", "Tủ lạnh mới mua"], 0, "broken = hỏng.", "vocab:repairs"),
            mc("\"There's a leak\" nghĩa là gì?", ["Bị rò rỉ nước", "Bị mất điện", "Bị khóa cửa"], 0, "leak = chỗ rò, rỉ.", "vocab:repairs"),
            mc("\"Can you fix it?\" nghĩa là gì?", ["Bạn sửa được không?", "Bạn mua được không?", "Bạn mở được không?"], 0, "fix = sửa.", "vocab:repairs"),
        ]),
        grammar("What's wrong? When can you come?", "Hỏi thông tin: What's the problem? When can you come? How much does it cost? Khi Who / What làm chủ ngữ thì không dùng do / does: What happened? Who fixes the lights?", "g10-wh-questions", [
            fill("___ can you come? — Tomorrow morning at nine.", ["When"], "Hỏi thời gian → When.", G10),
            fill("How much ___ it cost? — About 200,000 dong.", ["does"], "it → How much does it cost?", G10),
            mc("___ is the problem? — The air conditioner doesn't work.", ["What", "Who", "Where"], 0, "Hỏi vấn đề → What.", G10),
            mc("___ fixes the lights in your building? — Mr Hai does.", ["Who", "Who does", "Where"], 0, "Who làm chủ ngữ: Who fixes…? (không dùng does).", G10),
            reorder("What time can the repairman come?", "What time + can + chủ ngữ + động từ?", G10),
        ]),
        listening(k, "Gọi thợ sửa máy giặt", [
            ("A", "Hello, Quick Fix. How can I help you?"), ("B", "Hi. My washing machine is broken. It doesn't turn on."),
            ("A", "OK. What's your address?"), ("B", "Twenty-five Kim Ma Street, flat 12."),
            ("A", "Our repairman can come tomorrow at two p.m. Is that OK?"), ("B", "Yes, that's fine. How much does it cost to check it?"),
            ("A", "The visit is one hundred and fifty thousand dong."),
        ], [
            mc("Cái gì bị hỏng?", ["the washing machine", "the fridge", "the air conditioner"], 0, "\"My washing machine is broken.\"", "listening"),
            numbers(k + "1", "Our repairman can come tomorrow at two p.m.", "Thợ đến lúc mấy giờ?", "TIME", ["2:00", "14:00"], "two p.m. = 2 giờ chiều."),
            numbers(k + "2", "The visit is one hundred and fifty thousand dong.", "Phí đến kiểm tra bao nhiêu nghìn đồng?", "NUMBER", ["150", "150000", "150,000", "150.000"], "one hundred and fifty thousand = 150.000."),
        ]),
        reading("Tin nhắn cho chủ nhà", "Hi Mr Long, this is Thu from flat 3C. I'm sorry to bother you. There is a problem with the bathroom. Water comes out under the sink and the floor is always wet. I think there's a leak. When can someone come to fix it? I'm at home every evening after 6, and all day on Saturday. Thank you! Thu", [
            mc("Vấn đề ở đâu?", ["in the bathroom", "in the kitchen", "in the bedroom"], 0, "\"a problem with the bathroom\"", "reading"),
            mc("Chuyện gì xảy ra?", ["Water comes out under the sink.", "The light doesn't work.", "The door is broken."], 0, "\"Water comes out under the sink\"", "reading"),
            true_false("Thu is at home every morning.", False, "Thu ở nhà mỗi tối sau 6 giờ và cả ngày thứ Bảy.", "reading"),
            true_false("Thu writes to her landlord.", True, "Tin nhắn gửi Mr Long, chủ nhà.", "reading"),
        ]),
        speaking(["My washing machine is broken.", "When can you come?", "How much does it cost?"]),
    ],
})

# L8 Lost keys ------------------------------------------------------------------
k = lesson("l8")
lessons.append({
    "slug": "a1-w5-l8-lost-keys", "title": "Lost keys",
    "description": "Làm mất chìa khóa, hỏi đồ của ai: Whose keys are these? They're mine. Đại từ sở hữu mine / yours / his / hers.",
    "activities": [
        pronunciation("Ôn /iː/–/ɪ/ và đuôi -s", "keys /kiːz/: /iː/ dài và đuôi /z/; this /ðɪs/: /ɪ/ ngắn. Đọc rõ để phân biệt: These are his keys.", ["iː", "ɪ"], [
            minimal_pair(k + "1", [("these", "/ðiːz/"), ("this", "/ðɪs/")], 0, "'these' có /iː/ dài và kết thúc bằng /z/.", "sound:iː"),
            minimal_pair(k + "2", [("he's", "/hiːz/"), ("his", "/hɪz/")], 1, "'his' có /ɪ/ ngắn.", "sound:ɪ"),
            ending(k + "1", "keys", "/z/", "Sau nguyên âm → /z/: keez.", ENDING_S),
            heard(k + "1", "These are his keys.", ["These are his keys.", "This is his key."], 0, "these /ðiːz/ + keys /kiːz/: số nhiều.", "sound:iː"),
        ]),
        vocabulary("Đồ thất lạc", ["a1-key", "a1-lose", "a1-find", "a1-look-for", "a1-bag", "a1-pocket",
                                   "a1-remember", "a1-forget", "a1-mine", "a1-yours", "a1-hers", "a1-whose"], [
            mc("\"I lost my keys\" nghĩa là gì?", ["Tôi làm mất chìa khóa", "Tôi tìm thấy chìa khóa", "Tôi quên mang chìa khóa"], 0, "lose → lost (mất).", "vocab:lost"),
            mc("\"I'm locked out\" nghĩa là gì?", ["Tôi bị khóa ngoài cửa", "Tôi khóa cửa rồi", "Tôi ở trong nhà"], 0, "locked out = không vào nhà được.", "vocab:lost"),
            mc("\"A spare key\" là gì?", ["chìa khóa dự phòng", "chìa khóa xe", "chìa khóa hỏng"], 0, "spare = dự phòng.", "vocab:lost"),
        ]),
        grammar("mine, yours, his, hers, ours, theirs", "Đại từ sở hữu đứng một mình, thay cho 'tính từ sở hữu + danh từ': It's my key → It's mine. Hỏi: Whose is this? / Whose keys are these? Tên người + 's: It's Lan's.", "g11-pronouns-possessives", [
            fill("Whose keys are these? — They're ___. (của tôi)", ["mine"], "của tôi, đứng một mình → mine.", G11),
            fill("Is this bag ___? (của cô ấy)", ["hers"], "của cô ấy → hers.", G11),
            mc("That's not my umbrella. Mine is black. This one is ___.", ["his", "him", "he"], 0, "của anh ấy, đứng một mình → his.", G11),
            error_correction("Those keys are not my.", 4, ["mine"], "Đứng một mình → mine.", G11),
            translate("Đây là chìa khóa của bạn à?", ["Is this your key?", "Are these your keys?", "Is this key yours?", "Are these keys yours?"], "your key / yours.", G11),
        ]),
        listening(k, "Mất chìa khóa", [
            ("A", "Oh no! I can't find my keys. I think I'm locked out."), ("B", "Did you check your bag?"),
            ("A", "Yes, and my pockets. They aren't there."), ("B", "Where did you have them last?"),
            ("A", "At the cafe downstairs, I think."), ("B", "Let's ask there. And don't worry, I have a spare key. Your mother gave it to me."),
            ("A", "Really? You're a star!"),
        ], [
            mc("Cô ấy đã tìm ở đâu?", ["in her bag and pockets", "at the cafe", "in the car"], 0, "\"Did you check your bag?\" — \"Yes, and my pockets.\"", "listening"),
            mc("Lần cuối cô ấy cầm chìa khóa ở đâu?", ["at the cafe downstairs", "at work", "at her mother's house"], 0, "\"At the cafe downstairs, I think.\"", "listening"),
            true_false("The man has a spare key.", True, "\"I have a spare key.\"", "listening"),
        ]),
        reading("Thông báo đồ thất lạc", "Found! A set of keys with a small red bear on it. I found them on the stairs between the second and third floors on Tuesday evening. There are three keys: two door keys and one motorbike key. If they're yours, please come to flat 208 after 6 p.m. or call me on 0903 456 789. Please tell me what's on the keyring. Hung", [
            mc("Chùm chìa khóa có gì đặc biệt?", ["a small red bear", "a blue card", "a big black bag"], 0, "\"with a small red bear on it\"", "reading"),
            mc("Có mấy chìa?", ["three", "two", "four"], 0, "\"There are three keys\"", "reading"),
            true_false("Hung found the keys in the lift.", False, "Hùng nhặt được ở cầu thang (on the stairs).", "reading"),
            true_false("You should come to flat 208 after 6 p.m.", True, "\"come to flat 208 after 6 p.m.\"", "reading"),
        ]),
        speaking(["I can't find my keys.", "Whose keys are these?", "They're mine. Thank you!"]),
    ],
})

# L9 A typical Sunday -----------------------------------------------------------
k = lesson("l9")
lessons.append({
    "slug": "a1-w5-l9-a-typical-sunday", "title": "A typical Sunday",
    "description": "Kể một ngày Chủ nhật bình thường ở nhà. Ôn tập tuần 5: câu hỏi Wh-, đại từ, hiện tại đơn.",
    "activities": [
        pronunciation("Ôn tập âm tuần 5", "Ôn nguyên âm dài / ngắn và trọng âm hai âm tiết.", ["uː", "ʊ", "æ"], [
            minimal_pair(k + "1", [("food", "/fuːd/"), ("foot", "/fʊt/")], 0, "'food' có /uː/ dài.", "sound:uː"),
            minimal_pair(k + "2", [("pen", "/pen/"), ("pan", "/pæn/")], 1, "'pan' có /æ/.", "sound:æ"),
            stress(k + "1", "Sunday", ["Sun", "day"], 0, "SUN-day: nhấn âm đầu."),
            stress(k + "2", "relax", ["re", "lax"], 1, "re-LAX: động từ, nhấn âm sau."),
        ]),
        vocabulary("Chủ nhật ở nhà", ["a1-sunday", "a1-relax", "a1-sleep", "a1-get-up", "a1-breakfast", "a1-cook-verb",
                                      "a1-visit", "a1-park", "a1-tv", "a1-together", "a1-usually", "a1-often"], [
            mc("\"I have a lie-in on Sunday\" nghĩa là gì?", ["Chủ nhật tôi ngủ nướng", "Chủ nhật tôi nằm đọc sách", "Chủ nhật tôi đi làm"], 0, "have a lie-in = ngủ dậy muộn.", "vocab:free-time"),
            mc("\"We spend time together\" nghĩa là gì?", ["Chúng tôi dành thời gian bên nhau", "Chúng tôi tiêu tiền cùng nhau", "Chúng tôi không có thời gian"], 0, "spend time = dành thời gian.", "vocab:free-time"),
            mc("Từ trái nghĩa với 'busy'", ["free", "tired", "early"], 0, "busy (bận) ↔ free (rảnh).", "vocab:free-time"),
        ]),
        grammar("Ôn tập: hỏi và kể về Chủ nhật", "Ôn hiện tại đơn (I get up late, she visits…), câu hỏi Wh- (What do you do on Sunday?) và đại từ (I call them, we visit her).", "g10-wh-questions", [
            fill("What ___ you usually do on Sunday?", ["do"], "Câu hỏi với you → do.", G10),
            fill("My wife ___ (go) to the market on Sunday morning.", ["goes"], "She → goes.", G3),
            mc("My parents live near us. We visit ___ every Sunday.", ["them", "they", "their"], 0, "Sau động từ: them.", G11),
            mc("___ do you have lunch with? — With my family.", ["Who", "Where", "What time"], 0, "Hỏi người → Who.", G10),
            error_correction("On Sunday I don't gets up early.", 4, ["get"], "don't + động từ nguyên mẫu: get.", G3),
        ]),
        listening(k, "Chủ nhật của bạn thế nào?", [
            ("A", "What do you usually do on Sundays?"), ("B", "I have a lie-in. I get up at about nine."),
            ("A", "Lucky you! And then?"), ("B", "My husband makes pancakes for breakfast. Then we take the kids to the park."),
            ("A", "What about the afternoon?"), ("B", "We visit my parents. My mother cooks a big lunch for us."),
            ("A", "And in the evening?"), ("B", "We watch a film together. It's my favourite day of the week."),
        ], [
            numbers(k + "1", "I get up at about nine.", "Chủ nhật cô ấy dậy lúc mấy giờ?", "TIME", ["9:00"], "about nine = khoảng 9 giờ."),
            mc("Ai làm bữa sáng?", ["her husband", "her mother", "she does"], 0, "\"My husband makes pancakes for breakfast.\"", "listening"),
            true_false("They visit her parents in the morning.", False, "Họ thăm bố mẹ vào buổi chiều (the afternoon).", "listening"),
        ]),
        reading("Chủ nhật của tôi", "My Sundays. I work hard from Monday to Saturday, so Sunday is my day to relax. I don't set an alarm. I usually get up at nine and have a long breakfast with my family. In the morning, my son and I play badminton in the park near our house. My wife reads or talks to her sister on the phone. We have lunch at home, and in the afternoon we sometimes visit my grandparents. In the evening I prepare my clothes for Monday and go to bed early.", [
            mc("Vì sao Chủ nhật là ngày nghỉ của người viết?", ["He works from Monday to Saturday.", "He doesn't have a job.", "His son is at school."], 0, "\"I work hard from Monday to Saturday\"", "reading"),
            mc("Buổi sáng anh ấy làm gì với con trai?", ["play badminton in the park", "go to the market", "visit the grandparents"], 0, "\"my son and I play badminton in the park\"", "reading"),
            true_false("He sets an alarm on Sunday.", False, "\"I don't set an alarm.\"", "reading"),
            true_false("He goes to bed early on Sunday evening.", True, "\"…and go to bed early.\"", "reading"),
        ]),
        speaking(["What do you usually do on Sundays?", "I get up late and have a long breakfast.", "We visit my parents in the afternoon."]),
    ],
})

# Checkpoint lesson (week review) -------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a1-w5-review", "title": "Week 5 review",
    "description": "Ôn tập tuần 5: câu hỏi Wh-, đại từ tân ngữ và sở hữu, nhà cửa, khu phố, việc nhà, hóa đơn và sửa chữa.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 5",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 6 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a1-w5-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "READING"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("___ does your brother live? — In Da Nang.", ["Where"], "Hỏi nơi chốn → Where.", G10),
            fill("How ___ do you go to the supermarket? — Twice a week.", ["often"], "Hỏi tần suất → How often.", G10),
            mc("___ is your birthday? — In May.", ["When", "Who", "How many"], 0, "Hỏi thời gian → When.", G10),
            fill("Our neighbours are very kind. We often help ___.", ["them"], "Sau động từ: them.", G11),
            fill("Is this phone ___? (của bạn)", ["yours"], "Đứng một mình → yours.", G11),
            mc("___ car is this? — It's my boss's.", ["Whose", "Who's", "Who"], 0, "Hỏi chủ sở hữu → Whose.", G11),
            error_correction("What time does the bank opens?", 5, ["open"], "Có does thì động từ chính bỏ -s: open.", G10),
            error_correction("Please call I tomorrow.", 2, ["me"], "Sau động từ: me.", G11),
            reorder("How many bedrooms does your house have?", "How many + danh từ + does + chủ ngữ + have?", G10),
            translate("Chìa khóa của tôi ở đâu?", ["Where are my keys?", "Where is my key?"], "Where + are + my keys?", G10),
            dictation(k + "1", "Where can I find the milk?", ""),
            numbers(k + "2", "My flat is on the twelfth floor.", "Căn hộ ở tầng mấy?", "NUMBER", ["12"], "twelfth = thứ mười hai."),
            ending(k + "1", "washes", "/ɪz/", "Sau /ʃ/ → /ɪz/.", ENDING_S),
            minimal_pair(k + "1", [("full", "/fʊl/"), ("fool", "/fuːl/")], 0, "'full' có /ʊ/ ngắn.", "sound:ʊ"),
        ],
    }],
})

# AI role-play (Tasks 67-70, D10): one scenario per situation lesson.
ROLE_PLAYS = {
    "a1-w5-l1-describing-your-home": "a1-w5-describing-your-home",
    "a1-w5-l2-your-neighbourhood": "a1-w5-your-neighbourhood",
    "a1-w5-l3-household-chores": "a1-w5-household-chores",
    "a1-w5-l4-meeting-a-new-neighbour": "a1-w5-meeting-a-new-neighbour",
    "a1-w5-l5-at-the-supermarket": "a1-w5-at-the-supermarket",
    "a1-w5-l6-paying-bills": "a1-w5-paying-bills",
    "a1-w5-l7-calling-a-repair-service": "a1-w5-calling-a-repair-service",
    "a1-w5-l8-lost-keys": "a1-w5-lost-keys",
    "a1-w5-l9-a-typical-sunday": "a1-w5-a-typical-sunday",
}

finish(lessons, {
    "slug": "a1-week-5", "title": "Week 5 · Home and Neighbourhood", "track": "CORE", "orderIndex": 5,
    "description": "Nhà cửa, khu phố, việc nhà, hàng xóm, siêu thị, hóa đơn, gọi thợ sửa, mất chìa khóa và ngày Chủ nhật. Ngữ pháp: câu hỏi Wh-, đại từ tân ngữ và sở hữu.",
    "icon": "home", "emoji": "🏠", "color": "teal",
}, ROLE_PLAYS)
