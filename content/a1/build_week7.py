"""Authoring source for A1 Week 7 · Free Time and Travel.

Grammar: G14 imperatives and Let's · review G6 (comparatives, superlatives),
G7 (can / must / should), G8 (past simple). Sounds: /θ/–/s/, /ð/–/d/ ·
/l/–/r/ · past -ed in sentences. Helpers: lesson_kit.py.

Usage (from content/a1):
    python3 build_week7.py [--vocab ../a1-vocabulary/out/a1_rows.json]
Outputs: week-7.json, audio_manifest_week-7.tsv
"""
from lesson_kit import *  # noqa: F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week

start_week(
    7,
    # Speaker genders per dialogue (A, B, C…), for the TTS voices.
    dialogue_voices={"l1": "MF", "l2": "FM", "l3": "MF", "l4": "FM", "l5": "MF",
                     "l6": "FM", "l7": "MF", "l8": "FM", "l9": "FM"},
    reading_genres={"l1": "NOTICE", "l2": "SCHEDULE", "l3": "MESSAGE", "l4": "NOTICE", "l5": "NOTICE",
                    "l6": "ARTICLE", "l7": "MESSAGE", "l8": "ARTICLE", "l9": "ARTICLE"},
)

G6 = "grammar:g6-adjectives-comparison"
G7 = "grammar:g7-can-must-should"
G8 = "grammar:g8-past-simple"
G12 = "grammar:g12-some-any-quantity"
G14 = "grammar:g14-imperatives-lets"
ED = "sound:ending-ed"
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence / word was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


# L1 Sports you play ------------------------------------------------------------
k = lesson("l1")
lessons.append({
    "slug": "a1-w7-l1-sports-you-play", "title": "Sports you play",
    "description": "Nói về môn thể thao bạn chơi, chơi được hay không, bao lâu một lần. can / can't, play / go / do. Âm /θ/.",
    "activities": [
        pronunciation("/θ/ và /s/", "/θ/: đặt đầu lưỡi giữa hai hàm răng rồi thổi hơi (think, three, thirty). Người Việt hay đọc thành /s/ hoặc /t/: think ≠ sink, thick ≠ sick.", ["θ", "s"], [
            minimal_pair(k + "1", [("think", "/θɪŋk/"), ("sink", "/sɪŋk/")], 0, "'think' có /θ/: lưỡi giữa răng.", "sound:θ"),
            minimal_pair(k + "2", [("thick", "/θɪk/"), ("sick", "/sɪk/")], 1, "'sick' có /s/.", "sound:s"),
            minimal_pair(k + "3", [("mouth", "/maʊθ/"), ("mouse", "/maʊs/")], 0, "'mouth' kết thúc bằng /θ/.", "sound:θ"),
            numbers(k + "1", "I play tennis three times a week.", "Anh ấy chơi tennis mấy lần một tuần?", "NUMBER", ["3"], "three /θriː/ = 3.", "sound:θ"),
        ]),
        vocabulary("Thể thao", ["a1-sport", "a1-football", "a1-tennis", "a1-badminton", "a1-basketball", "a1-volleyball",
                                "a1-swim", "a1-run", "a1-team", "a1-player", "a1-win", "a1-game"], [
            mc("Câu nào đúng?", ["I play football.", "I go football.", "I do football."], 0, "play + môn có bóng: play football, play tennis.", "vocab:sport"),
            mc("Câu nào đúng?", ["I go swimming.", "I play swimming.", "I do swim."], 0, "go + V-ing: go swimming, go running.", "vocab:sport"),
            mc("\"We won the game\" nghĩa là gì?", ["Chúng tôi thắng trận", "Chúng tôi thua trận", "Chúng tôi xem trận"], 0, "win → won (thắng).", "vocab:sport"),
        ]),
        grammar("can / can't: khả năng", "can + động từ nguyên mẫu (không thêm -s, không có to): I can swim. She can't play tennis. Câu hỏi: Can you ride a horse? — Yes, I can. / No, I can't.", "g7-can-must-should", [
            fill("I ___ swim, but I can't dive. (có thể)", ["can"], "Khả năng → can.", G7),
            fill("___ you play the guitar? — No, I can't.", ["Can"], "Câu hỏi → Can you…?", G7),
            mc("My son ___ swim very well. He's only three.", ["can't", "can", "cans"], 0, "Bé mới ba tuổi → can't (chưa bơi được).", G7),
            error_correction("She can plays badminton very well.", 2, ["play"], "can + động từ nguyên mẫu: play.", G7),
            translate("Tôi không biết chơi bóng rổ.", ["I can't play basketball.", "I cannot play basketball.", "I don't know how to play basketball."], "can't + play basketball.", G7),
        ]),
        listening(k, "Bạn chơi môn gì?", [
            ("A", "Do you play any sports, Lan?"), ("B", "Yes, I play badminton with my colleagues every Thursday."),
            ("A", "Are you good?"), ("B", "Not bad! What about you?"),
            ("A", "I go running three times a week, and I play football on Sundays."), ("B", "Wow. Can you swim too?"),
            ("A", "No, I can't. I really want to learn."), ("B", "There's a pool near our office. Let's go together!"),
        ], [
            mc("Lan chơi môn gì?", ["badminton", "football", "tennis"], 0, "\"I play badminton with my colleagues\"", "listening"),
            mc("Anh ấy chơi bóng đá khi nào?", ["on Sundays", "every Thursday", "three times a week"], 0, "\"I play football on Sundays\"", "listening"),
            true_false("He can swim.", False, "\"No, I can't.\"", "listening"),
        ]),
        reading("Câu lạc bộ thể thao công ty", "Sports clubs at ABC Company. Football: Tuesday and Friday, 6 p.m., at Thanh Xuan stadium. Badminton: every Thursday, 7 p.m., 3rd floor. Running club: Saturday 6 a.m. around Hoan Kiem Lake — everyone can join, slow runners too! Swimming lessons: Wednesday 6:30 p.m., for people who can't swim. All clubs are free. Sign up with Hung in HR.", [
            mc("Câu lạc bộ cầu lông chơi khi nào?", ["every Thursday, 7 p.m.", "Tuesday and Friday", "Saturday 6 a.m."], 0, "\"Badminton: every Thursday, 7 p.m.\"", "reading"),
            mc("Lớp học bơi dành cho ai?", ["people who can't swim", "good swimmers", "children"], 0, "\"for people who can't swim\"", "reading"),
            true_false("You have to pay for the clubs.", False, "\"All clubs are free.\"", "reading"),
            true_false("Slow runners can join the running club.", True, "\"slow runners too!\"", "reading"),
        ]),
        speaking(["I play badminton every Thursday.", "I can't swim, but I want to learn.", "Do you play any sports?"]),
    ],
})

# L2 Going to the cinema --------------------------------------------------------
k = lesson("l2")
lessons.append({
    "slug": "a1-w7-l2-going-to-the-cinema", "title": "Going to the cinema",
    "description": "Rủ đi xem phim, chọn phim, mua vé. Let's…, Let's not…, How about…? Âm /ð/.",
    "activities": [
        pronunciation("/ð/ và /d/", "/ð/: lưỡi giữa răng như /θ/ nhưng rung cổ (this, that, they, the). Đừng đọc thành /d/ hay /z/: they ≠ day, then ≠ den.", ["ð", "d"], [
            minimal_pair(k + "1", [("they", "/ðeɪ/"), ("day", "/deɪ/")], 0, "'they' có /ð/: lưỡi giữa răng, rung cổ.", "sound:ð"),
            minimal_pair(k + "2", [("then", "/ðen/"), ("den", "/den/")], 1, "'den' có /d/.", "sound:d"),
            minimal_pair(k + "3", [("though", "/ðoʊ/"), ("dough", "/doʊ/")], 0, "'though' có /ð/.", "sound:ð"),
            heard(k + "1", "Let's see that film.", ["Let's see that film.", "Let's see dat film."], 0, "that /ðæt/: /ð/ ở đầu.", "sound:ð"),
        ]),
        vocabulary("Đi xem phim", ["a1-cinema", "a1-film", "a1-movie", "a1-ticket", "a1-seat", "a1-show-noun",
                                   "a1-actor", "a1-funny", "a1-boring", "a1-exciting", "a1-together", "a1-tonight"], [
            mc("\"What's on at the cinema?\" nghĩa là gì?", ["Rạp đang chiếu phim gì?", "Rạp ở đâu?", "Rạp mở cửa lúc mấy giờ?"], 0, "What's on? = đang chiếu / đang diễn gì?", "vocab:free-time"),
            mc("\"A horror film\" là phim gì?", ["phim kinh dị", "phim hài", "phim hành động"], 0, "horror = kinh dị; comedy = hài; action = hành động.", "vocab:free-time"),
            mc("\"Two seats in the middle, please\" nghĩa là gì?", ["Cho hai ghế ở giữa", "Cho hai vé xem giữa giờ", "Cho hai ghế ở cuối"], 0, "in the middle = ở giữa.", "vocab:free-time"),
        ]),
        grammar("Let's… / Let's not… / How about…?", "Rủ cùng làm: Let's + động từ nguyên mẫu (Let's watch a comedy). Phủ định: Let's not + V. Gợi ý khác: How about / What about + V-ing hoặc danh từ? Trả lời: Good idea! / OK. / Sorry, I can't.", "g14-imperatives-lets", [
            fill("Let's ___ (watch) a comedy tonight.", ["watch"], "Let's + động từ nguyên mẫu.", G14),
            fill("Let's ___ see a horror film. I hate them! (phủ định)", ["not"], "Let's not + V.", G14),
            mc("How about ___ the new Marvel film?", ["seeing", "see", "to see"], 0, "How about + V-ing.", G14),
            error_correction("Let's buys the tickets online.", 1, ["buy"], "Let's + động từ nguyên mẫu: buy.", G14),
            translate("Mình đi xem phim tối nay đi.", ["Let's go to the cinema tonight.", "Let's go to the movies tonight.", "Let's see a film tonight.", "Let's watch a film tonight."], "Let's + go to the cinema.", G14),
        ]),
        listening(k, "Rủ đi xem phim", [
            ("A", "I'm bored. Let's do something tonight."), ("B", "OK. Let's go to the cinema!"),
            ("A", "Good idea. What's on?"), ("B", "There's a new horror film at eight."),
            ("A", "Let's not see a horror film. How about the comedy at seven fifteen?"), ("B", "Fine. Let's buy the tickets online now."),
            ("A", "And let's get some popcorn too!"),
        ], [
            mc("Phim kinh dị chiếu lúc mấy giờ?", ["at eight", "at seven fifteen", "at nine"], 0, "\"a new horror film at eight\"", "listening"),
            numbers(k + "1", "How about the comedy at seven fifteen?", "Phim hài chiếu lúc mấy giờ?", "TIME", ["7:15", "19:15"], "seven fifteen = 7:15."),
            true_false("They decide to watch the horror film.", False, "Họ chọn phim hài (the comedy).", "listening"),
        ]),
        reading("Lịch chiếu phim", "Galaxy Cinema — Saturday. Funny Family (comedy, 95 min): 2:00, 4:30, 7:15. Night House (horror, 110 min, 18+): 8:00, 10:30. Space Race (action, 130 min): 3:00, 6:00, 9:00. Tickets: 90,000 dong; 70,000 dong before 5 p.m. Tuesday is half price. Book online and skip the queue!", [
            mc("Phim hài dài bao nhiêu phút?", ["95 minutes", "110 minutes", "130 minutes"], 0, "\"Funny Family (comedy, 95 min)\"", "reading"),
            mc("Vé trước 5 giờ chiều giá bao nhiêu?", ["70,000 dong", "90,000 dong", "45,000 dong"], 0, "\"70,000 dong before 5 p.m.\"", "reading"),
            true_false("Children can watch Night House.", False, "Phim kinh dị 18+.", "reading"),
            true_false("Tickets are cheaper on Tuesday.", True, "\"Tuesday is half price.\"", "reading"),
        ]),
        speaking(["Let's go to the cinema tonight.", "How about the comedy?", "Let's buy the tickets online."]),
    ],
})

# L3 A day trip -----------------------------------------------------------------
k = lesson("l3")
lessons.append({
    "slug": "a1-w7-l3-a-day-trip", "title": "A day trip",
    "description": "Lên kế hoạch đi chơi trong ngày: mang gì, gặp ở đâu, mấy giờ. Câu mệnh lệnh: Bring…, Don't forget… Âm /l/ và /r/.",
    "activities": [
        pronunciation("/l/ và /r/", "/l/: đầu lưỡi chạm lợi trên (light, long); /r/: cong lưỡi lên, không chạm (right, road). light ≠ right, long ≠ wrong, glass ≠ grass.", ["l", "r"], [
            minimal_pair(k + "1", [("light", "/laɪt/"), ("right", "/raɪt/")], 1, "'right' có /r/: lưỡi cong, không chạm.", "sound:r"),
            minimal_pair(k + "2", [("long", "/lɔːŋ/"), ("wrong", "/rɔːŋ/")], 0, "'long' có /l/.", "sound:l"),
            minimal_pair(k + "3", [("glass", "/ɡlæs/"), ("grass", "/ɡræs/")], 1, "'grass' có /r/.", "sound:r"),
            heard(k + "1", "Turn right at the lake.", ["Turn right at the lake.", "Turn light at the lake."], 0, "right /raɪt/ có /r/; lake /leɪk/ có /l/.", "sound:r"),
        ]),
        vocabulary("Đi chơi trong ngày", ["a1-trip", "a1-bus", "a1-river", "a1-mountain", "a1-lake", "a1-hat",
                                          "a1-water", "a1-bring", "a1-early", "a1-map", "a1-picnic", "a1-careful"], [
            mc("\"A day trip\" là gì?", ["chuyến đi trong ngày", "chuyến đi dài ngày", "chuyến công tác"], 0, "day trip = đi về trong ngày.", "vocab:travel"),
            mc("\"Don't forget sun cream\" nghĩa là gì?", ["Đừng quên kem chống nắng", "Đừng mang kem chống nắng", "Đừng mua kem"], 0, "sun cream = kem chống nắng.", "vocab:travel"),
            mc("\"Meet at the bus stop\" nghĩa là gì?", ["Gặp ở bến xe buýt", "Gặp trên xe buýt", "Đi xe buýt về"], 0, "bus stop = điểm dừng xe buýt.", "vocab:travel"),
        ]),
        grammar("Câu mệnh lệnh: Bring…, Don't forget…", "Động từ nguyên mẫu ở đầu câu, không có chủ ngữ: Bring some water. Wear comfortable shoes. Phủ định: Don't + V: Don't be late. Thêm please cho lịch sự.", "g14-imperatives-lets", [
            fill("___ (bring) a hat. It's very sunny.", ["Bring"], "Mệnh lệnh: động từ nguyên mẫu ở đầu câu.", G14),
            fill("___ forget your umbrella! (phủ định)", ["Don't", "Do not"], "Don't + V.", G14),
            mc("___ late. The bus leaves at 6.", ["Don't be", "Not be", "Don't"], 0, "Don't + be late.", G14),
            error_correction("Wears comfortable shoes, please.", 0, ["Wear"], "Câu mệnh lệnh dùng động từ nguyên mẫu, không thêm -s: Wear…", G14),
            reorder("Don't forget to bring some water.", "Don't + forget + to bring + some water.", G14),
        ]),
        listening(k, "Chuyến đi Ba Vì", [
            ("A", "OK, everyone. Tomorrow we're going to Ba Vi mountain."), ("B", "What time do we meet?"),
            ("A", "Meet at the office at six thirty. Don't be late, the bus leaves at six forty-five."), ("B", "What should we bring?"),
            ("A", "Bring some water, a hat and sun cream. Wear good shoes, we're going to walk a lot."), ("B", "What about lunch?"),
            ("A", "Don't worry, we're having a picnic. The company is buying the food."),
        ], [
            numbers(k + "1", "Meet at the office at six thirty.", "Gặp nhau lúc mấy giờ?", "TIME", ["6:30"], "six thirty = 6:30."),
            mc("Cần mang gì?", ["water, a hat and sun cream", "lunch and a camera", "a tent"], 0, "\"Bring some water, a hat and sun cream.\"", "listening"),
            true_false("Everyone has to bring their own lunch.", False, "\"The company is buying the food.\"", "listening"),
        ]),
        reading("Tin nhắn nhóm", "Hi all! Our trip to Duong Lam village is on Saturday. Meet at the bus stop on Kim Ma Street at 7:00 — please don't be late! It takes about one and a half hours. Bring some cash for drinks and souvenirs: the shops there don't take cards. Wear a hat, it's going to be hot. Don't bring big bags. We're coming back at 5 p.m. See you! Trang", [
            mc("Chuyến đi đến đâu?", ["Duong Lam village", "Ba Vi mountain", "Ha Long Bay"], 0, "\"Our trip to Duong Lam village\"", "reading"),
            mc("Đi mất bao lâu?", ["about one and a half hours", "about three hours", "30 minutes"], 0, "\"about one and a half hours\"", "reading"),
            true_false("You can pay by card in the shops there.", False, "\"the shops there don't take cards\"", "reading"),
            true_false("They are coming back at 5 p.m.", True, "\"We're coming back at 5 p.m.\"", "reading"),
        ]),
        speaking(["Bring some water and a hat.", "Don't be late!", "Meet at the bus stop at seven."]),
    ],
})

# L4 At the museum --------------------------------------------------------------
k = lesson("l4")
lessons.append({
    "slug": "a1-w7-l4-at-the-museum", "title": "At the museum",
    "description": "Tham quan bảo tàng: mua vé, đọc nội quy. Don't…, Please…, must / mustn't. Đuôi -ed /ɪd/.",
    "activities": [
        pronunciation("Đuôi -ed /ɪd/ trong câu", "Động từ tận cùng /t/ hoặc /d/ thêm -ed đọc thành một âm tiết mới /ɪd/: visited, started, wanted, needed. Các động từ khác KHÔNG thêm âm tiết: opened /d/, looked /t/.", [], [
            ending(k + "1", "visited", "/ɪd/", "Sau /t/ → /ɪd/: vi-zi-tid.", ED),
            ending(k + "2", "opened", "/d/", "Sau /n/ → /d/: không thêm âm tiết.", ED),
            ending(k + "3", "looked", "/t/", "Sau /k/ vô thanh → /t/: lookt.", ED),
            heard(k + "1", "We visited the museum yesterday.", ["We visited the museum yesterday.", "We visit the museum yesterday."], 0, "visited có thêm âm tiết /ɪd/.", ED),
        ]),
        vocabulary("Ở bảo tàng", ["a1-museum", "a1-history", "a1-art", "a1-photo", "a1-picture", "a1-rule",
                                  "a1-quiet", "a1-open", "a1-closed", "a1-ticket", "a1-floor", "a1-tourist"], [
            mc("\"No photos\" nghĩa là gì?", ["Cấm chụp ảnh", "Không có ảnh", "Ảnh miễn phí"], 0, "No + danh từ trên biển báo = cấm.", "vocab:travel"),
            mc("\"An audio guide\" là gì?", ["máy thuyết minh tự động", "hướng dẫn viên", "bản đồ"], 0, "audio guide = thiết bị nghe thuyết minh.", "vocab:travel"),
            mc("\"Admission\" trên bảng giá là gì?", ["vé vào cửa", "giờ mở cửa", "lối vào"], 0, "admission = (giá) vé vào cửa.", "vocab:travel"),
        ]),
        grammar("Nội quy: Don't…, Please…, must / mustn't", "Biển báo và nội quy dùng câu mệnh lệnh: Please keep quiet. Don't touch the paintings. Cũng có thể nói: You must leave your bag here. You mustn't take photos.", "g14-imperatives-lets", [
            fill("___ touch the paintings, please. (phủ định)", ["Don't", "Do not"], "Cấm → Don't + V.", G14),
            fill("Please ___ (keep) quiet in the museum.", ["keep"], "Please + động từ nguyên mẫu.", G14),
            mc("You ___ take photos here. It's not allowed.", ["mustn't", "must", "can"], 0, "Không được phép → mustn't.", G7),
            error_correction("Please don't eating in the museum.", 2, ["eat"], "don't + động từ nguyên mẫu: eat.", G14),
            translate("Đừng chạm vào đây.", ["Don't touch this.", "Do not touch this.", "Don't touch it.", "Please don't touch this."], "Don't + touch.", G14),
        ]),
        listening(k, "Mua vé bảo tàng", [
            ("A", "Hello. Two adults, please."), ("B", "That's forty thousand dong each. Would you like an audio guide?"),
            ("A", "Yes, please. Is it in English?"), ("B", "Yes, it's in English, French and Vietnamese. It's thirty thousand."),
            ("A", "Can we take photos?"), ("B", "Yes, but don't use the flash. And please leave your big bags here."),
            ("A", "OK. What time do you close?"), ("B", "At five. The last ticket is at four thirty."),
        ], [
            numbers(k + "1", "That's forty thousand dong each.", "Vé người lớn bao nhiêu nghìn đồng?", "NUMBER", ["40", "40000", "40,000", "40.000"], "FOR-ty = 40."),
            true_false("They can't take photos.", False, "Được chụp ảnh nhưng không dùng đèn flash.", "listening"),
            numbers(k + "2", "The last ticket is at four thirty.", "Vé cuối bán lúc mấy giờ?", "TIME", ["4:30", "16:30"], "four thirty = 4:30."),
        ]),
        reading("Nội quy bảo tàng", "Welcome to the Museum of Ethnology. Opening hours: 8:30 a.m. – 5:30 p.m., Tuesday to Sunday. Closed on Mondays. Admission: adults 40,000 dong, students 15,000 dong, children under 6 free. Museum rules: Please leave large bags at the entrance. Don't eat or drink inside. You can take photos, but don't use a flash. Don't touch the objects. Please keep your children with you.", [
            mc("Bảo tàng đóng cửa ngày nào?", ["Monday", "Sunday", "Tuesday"], 0, "\"Closed on Mondays.\"", "reading"),
            mc("Vé sinh viên giá bao nhiêu?", ["15,000 dong", "40,000 dong", "free"], 0, "\"students 15,000 dong\"", "reading"),
            true_false("You can drink coffee inside the museum.", False, "\"Don't eat or drink inside.\"", "reading"),
            true_false("Children under 6 don't pay.", True, "\"children under 6 free\"", "reading"),
        ]),
        speaking(["Two adults, please.", "Can we take photos?", "Please don't use the flash."]),
    ],
})

# L5 Renting a bike -------------------------------------------------------------
k = lesson("l5")
lessons.append({
    "slug": "a1-w7-l5-renting-a-bike", "title": "Renting a bike",
    "description": "Thuê xe đạp / xe máy: giá theo giờ, hướng dẫn và lưu ý. Câu mệnh lệnh để hướng dẫn. Cụm /pr/, /pl/, /kl/, /kr/.",
    "activities": [
        pronunciation("Cụm có /l/ và /r/: pl/pr, cl/cr, fl/fr", "Đọc liền, phân biệt rõ /l/ và /r/ sau phụ âm: play ≠ pray, cloud ≠ crowd, fly ≠ fry.", ["l", "r"], [
            minimal_pair(k + "1", [("play", "/pleɪ/"), ("pray", "/preɪ/")], 0, "'play' có /pl/.", "sound:l"),
            minimal_pair(k + "2", [("cloud", "/klaʊd/"), ("crowd", "/kraʊd/")], 1, "'crowd' có /kr/.", "sound:r"),
            minimal_pair(k + "3", [("fly", "/flaɪ/"), ("fry", "/fraɪ/")], 0, "'fly' có /fl/.", "sound:l"),
            ipa_to_word("/raɪd/", ["ride", "light", "lied"], 0, "ride /raɪd/: bắt đầu bằng /r/.", "sound:r"),
        ]),
        vocabulary("Thuê xe", ["a1-bike", "a1-bicycle", "a1-motorbike", "a1-ride", "a1-hour", "a1-price",
                               "a1-return", "a1-road", "a1-careful", "a1-key", "a1-passport", "a1-map"], [
            mc("\"Rent a bike\" nghĩa là gì?", ["thuê xe đạp", "mua xe đạp", "sửa xe đạp"], 0, "rent = thuê.", "vocab:travel"),
            mc("\"Per hour\" nghĩa là gì?", ["mỗi giờ", "trong một giờ", "sau một giờ"], 0, "20,000 per hour = 20.000 một giờ.", "vocab:travel"),
            mc("\"Leave your passport as a deposit\" nghĩa là gì?", ["Để lại hộ chiếu làm tiền / vật đặt cọc", "Mang hộ chiếu theo", "Làm hộ chiếu mới"], 0, "deposit = tiền / vật đặt cọc.", "vocab:travel"),
        ]),
        grammar("Câu mệnh lệnh để hướng dẫn", "Hướng dẫn dùng câu mệnh lệnh: Lock the bike when you stop. Return it before six. Don't ride on the pavement. Ride carefully (trạng từ sau động từ).", "g14-imperatives-lets", [
            fill("___ (return) the bike before 6 p.m., please.", ["Return"], "Hướng dẫn: động từ ở đầu câu.", G14),
            fill("Don't ___ (ride) too fast.", ["ride"], "Don't + động từ nguyên mẫu.", G14),
            mc("How ___ is it per hour? — 20,000 dong.", ["much", "many", "long"], 0, "Hỏi giá → How much.", G12),
            error_correction("Rides carefully on the main road.", 0, ["Ride"], "Câu mệnh lệnh dùng động từ nguyên mẫu: Ride.", G14),
            translate("Đừng để xe ở đây.", ["Don't leave the bike here.", "Don't park the bike here.", "Do not leave the bike here.", "Don't leave your bike here."], "Don't + leave the bike + here.", G14),
        ]),
        listening(k, "Thuê xe đạp ở Hội An", [
            ("A", "Hi. I'd like to rent a bike for the day."), ("B", "Sure. It's twenty thousand per hour or sixty thousand for the whole day."),
            ("A", "The whole day, please."), ("B", "OK. Please leave your passport or ID card here."),
            ("A", "No problem. Is there a lock?"), ("B", "Yes, here's the key. Always lock the bike when you stop, and return it before eight p.m."),
            ("A", "Thanks. Any tips?"), ("B", "Ride to An Bang beach. It's only four kilometres. But don't ride in the Old Town in the evening, it's for walking only."),
        ], [
            numbers(k + "1", "It's sixty thousand for the whole day.", "Thuê cả ngày bao nhiêu nghìn đồng?", "NUMBER", ["60", "60000", "60,000", "60.000"], "SIX-ty = 60."),
            numbers(k + "2", "Return it before eight p.m.", "Phải trả xe trước mấy giờ?", "TIME", ["8:00", "20:00"], "eight p.m. = 8 giờ tối."),
            true_false("You can ride in the Old Town in the evening.", False, "\"don't ride in the Old Town in the evening\"", "listening"),
        ]),
        reading("Bảng giá thuê xe", "Green Wheels — bike and motorbike rental. Bicycle: 20,000/hour, 60,000/day. Electric bike: 40,000/hour, 150,000/day. Motorbike: 150,000/day (driving licence needed). Price includes a helmet and a lock. Rules: Leave your ID or passport. Return before 8 p.m. Wear your helmet. Don't ride on the beach. If you have a problem, call us — we come to you!", [
            mc("Thuê xe đạp điện một ngày bao nhiêu?", ["150,000", "60,000", "40,000"], 0, "\"Electric bike: … 150,000/day\"", "reading"),
            mc("Thuê xe máy cần gì?", ["a driving licence", "a student card", "a credit card"], 0, "\"driving licence needed\"", "reading"),
            true_false("You have to pay extra for a helmet.", False, "\"Price includes a helmet and a lock.\"", "reading"),
            true_false("You can't ride on the beach.", True, "\"Don't ride on the beach.\"", "reading"),
        ]),
        speaking(["I'd like to rent a bike for the day.", "How much is it per hour?", "Return it before eight p.m."]),
    ],
})

# L6 Asking a stranger to take a photo ------------------------------------------
k = lesson("l6")
lessons.append({
    "slug": "a1-w7-l6-taking-a-photo", "title": "Asking a stranger to take a photo",
    "description": "Nhờ người lạ chụp ảnh, hướng dẫn cách chụp, cảm ơn. Could you…?, Just press…, Can I…? Ôn /θ/ và /ð/.",
    "activities": [
        pronunciation("Ôn /θ/ và /ð/: thanks, this, that", "/θ/ (thanks, thing) không rung cổ; /ð/ (this, that, the) rung cổ. Cả hai: đầu lưỡi giữa hai hàm răng.", ["θ", "ð"], [
            heard(k + "1", "Thank you so much.", ["Thank you so much.", "Tank you so much."], 0, "thank /θæŋk/: lưỡi giữa răng, không phải /t/.", "sound:θ"),
            heard(k + "2", "Could you take one more, with the tower?", ["Could you take one more, with the tower?", "Could you take one more, wit da tower?"], 0, "with /wɪð/ và the /ðə/: lưỡi giữa răng.", "sound:ð"),
            minimal_pair(k + "1", [("thin", "/θɪn/"), ("tin", "/tɪn/")], 0, "'thin' có /θ/.", "sound:θ"),
            minimal_pair(k + "2", [("those", "/ðoʊz/"), ("doze", "/doʊz/")], 0, "'those' có /ð/.", "sound:ð"),
        ]),
        vocabulary("Chụp ảnh", ["a1-photo", "a1-camera", "a1-picture", "a1-smile", "a1-ready", "a1-button",
                                "a1-take", "a1-stand", "a1-tourist", "a1-tower", "a1-temple", "a1-beautiful"], [
            mc("\"Could you take a photo of us?\" nghĩa là gì?", ["Bạn chụp giúp chúng tôi một tấm được không?", "Chúng tôi chụp ảnh bạn nhé?", "Bạn có máy ảnh không?"], 0, "take a photo of + người.", "vocab:travel"),
            mc("\"Say cheese!\" khi chụp ảnh nghĩa là gì?", ["Cười lên nào!", "Nói tên đi!", "Đứng yên!"], 0, "Câu bảo mọi người cười khi chụp.", "vocab:travel"),
            mc("\"Just press this button\" nghĩa là gì?", ["Chỉ cần bấm nút này", "Đừng bấm nút này", "Bấm giữ nút này"], 0, "press = bấm.", "vocab:travel"),
        ]),
        grammar("Could you…? và câu mệnh lệnh ngắn", "Nhờ lịch sự: Could you / Can you + V…? Hướng dẫn: Just press here. Stand a bit to the left. Trả lời: Sure! / Of course.", "g14-imperatives-lets", [
            fill("___ you take a photo of us, please?", ["Could", "Can"], "Nhờ lịch sự → Could / Can you…?", G7),
            fill("Just ___ (press) the red button.", ["press"], "Hướng dẫn: động từ nguyên mẫu.", G14),
            mc("___ a bit to the left. — Like this?", ["Move", "Moving", "You moves"], 0, "Câu mệnh lệnh: Move.", G14),
            error_correction("Could you takes one more, please?", 2, ["take"], "Could you + động từ nguyên mẫu: take.", G7),
            reorder("Could you take a photo of us?", "Could you + take + a photo + of us?", G7),
        ]),
        listening(k, "Nhờ chụp ảnh ở Hồ Gươm", [
            ("A", "Excuse me, could you take a photo of us?"), ("B", "Sure! What do I press?"),
            ("A", "Just press the big white button."), ("B", "OK. Move a bit to the right. I want the bridge in the photo."),
            ("A", "Like this?"), ("B", "Perfect. Ready? Say cheese! … Let me take one more."),
            ("A", "Thank you so much! Would you like me to take one of you?"), ("B", "That's kind, but I'm OK. Enjoy your trip!"),
        ], [
            mc("Phải bấm nút nào?", ["the big white button", "the small red button", "the screen"], 0, "\"Just press the big white button.\"", "listening"),
            mc("Người chụp muốn có gì trong ảnh?", ["the bridge", "the lake", "the temple"], 0, "\"I want the bridge in the photo.\"", "listening"),
            true_false("The woman takes a photo of the man too.", False, "Anh ấy từ chối: \"That's kind, but I'm OK.\"", "listening"),
        ]),
        reading("5 mẹo chụp ảnh du lịch", "Five tips for travel photos. 1. Go early: the light is soft and there are fewer tourists. 2. Don't put your friend in the middle — stand them a little to one side. 3. Ask people before you take their photo. 4. When you ask a stranger to take a photo, show them the button first and say what you want in the picture. 5. Don't just take photos — put your phone away and enjoy the place too!", [
            mc("Vì sao nên đi sớm?", ["soft light and fewer tourists", "cheaper tickets", "it's cooler"], 0, "\"the light is soft and there are fewer tourists\"", "reading"),
            true_false("You should always put your friend in the middle.", False, "\"Don't put your friend in the middle\"", "reading"),
            true_false("Ask people before you take their photo.", True, "Mẹo số 3.", "reading"),
            mc("Mẹo số 5 khuyên gì?", ["put your phone away and enjoy the place", "take a lot of photos", "buy a new camera"], 0, "\"put your phone away and enjoy the place too!\"", "reading"),
        ]),
        speaking(["Excuse me, could you take a photo of us?", "Just press this button.", "Thank you so much!"]),
    ],
})

# L7 Camping weekend ------------------------------------------------------------
k = lesson("l7")
lessons.append({
    "slug": "a1-w7-l7-camping-weekend", "title": "Camping weekend",
    "description": "Rủ đi cắm trại, chọn chỗ, chuẩn bị đồ. So sánh nhất: the best, the most beautiful; Let's… Đuôi -ed /t/ và /d/.",
    "activities": [
        pronunciation("Đuôi -ed /t/ và /d/ trong câu", "Sau âm vô thanh (/p/ /k/ /s/ /ʃ/ /tʃ/ /f/) đọc /t/: walked, cooked, washed. Sau âm hữu thanh đọc /d/: stayed, played, cleaned. Không thêm âm tiết.", [], [
            ending(k + "1", "walked", "/t/", "Sau /k/ → /t/.", ED),
            ending(k + "2", "stayed", "/d/", "Sau nguyên âm → /d/.", ED),
            ending(k + "3", "washed", "/t/", "Sau /ʃ/ → /t/.", ED),
            heard(k + "1", "We cooked dinner by the river.", ["We cooked dinner by the river.", "We cook dinner by the river."], 0, "cooked /kʊkt/: nghe /t/ cuối nối với 'dinner'.", ED),
        ]),
        vocabulary("Cắm trại", ["a1-camping", "a1-forest", "a1-tree", "a1-fire", "a1-river", "a1-sleep",
                                "a1-cold", "a1-star", "a1-sky", "a1-bag", "a1-cook-verb", "a1-fishing"], [
            mc("\"A tent\" là gì?", ["cái lều", "cái túi ngủ", "đống lửa"], 0, "tent = lều; sleeping bag = túi ngủ.", "vocab:travel"),
            mc("\"Campsite\" là gì?", ["khu cắm trại", "lều trại", "bãi đỗ xe"], 0, "campsite = khu cắm trại.", "vocab:travel"),
            mc("\"It gets cold at night\" nghĩa là gì?", ["Ban đêm trời trở lạnh", "Ban đêm trời nóng", "Ban đêm có gió"], 0, "get cold = trở lạnh.", "vocab:travel"),
        ]),
        grammar("So sánh nhất khi chọn chỗ", "So sánh nhất: the + tính từ ngắn + -est (the cheapest, the biggest); the most + tính từ dài (the most beautiful); bất quy tắc: good → the best, bad → the worst. Rủ: Let's go to the best one!", "g6-adjectives-comparison", [
            fill("This is ___ (cheap) campsite in the area.", ["the cheapest"], "the + cheap + -est.", G6),
            fill("Moc Chau is ___ (beautiful) place in the north. (nhất)", ["the most beautiful"], "Tính từ dài → the most beautiful.", G6),
            mc("Which campsite is ___? — The one by the lake.", ["the best", "the goodest", "better"], 0, "good → the best.", G6),
            error_correction("It's the colder month of the year.", 2, ["coldest"], "So sánh nhất (of the year): the coldest.", G6),
            fill("Let's ___ (book) the campsite by the lake.", ["book"], "Let's + động từ nguyên mẫu.", G14),
        ]),
        listening(k, "Lên kế hoạch cắm trại", [
            ("A", "Let's go camping this weekend!"), ("B", "Good idea. Where?"),
            ("A", "There are three campsites near Hanoi. Dong Mo is the closest, but Ba Vi is the most beautiful."), ("B", "Let's go to Ba Vi, then. Is it expensive?"),
            ("A", "No, it's the cheapest one: one hundred thousand per tent."), ("B", "Great. Don't forget warm clothes. It gets cold at night in the mountains."),
            ("A", "OK. I'll bring the tent. You bring the food!"),
        ], [
            mc("Khu cắm trại nào gần nhất?", ["Dong Mo", "Ba Vi", "Soc Son"], 0, "\"Dong Mo is the closest\"", "listening"),
            numbers(k + "1", "It's the cheapest one: one hundred thousand per tent.", "Một lều giá bao nhiêu nghìn đồng?", "NUMBER", ["100", "100000", "100,000", "100.000"], "one hundred thousand = 100.000."),
            true_false("It is hot at night in the mountains.", False, "\"It gets cold at night in the mountains.\"", "listening"),
        ]),
        reading("Tin nhắn sau chuyến cắm trại", "Hi Nam, thanks for a great weekend! The campsite was the most beautiful place I know. I loved the night by the fire — the sky was so clear and we saw hundreds of stars. The worst thing was the rain on Sunday morning, but we cooked noodles in the tent and laughed a lot. Let's go again next month. This time, let's bring a bigger tent! Minh", [
            mc("Minh thích nhất điều gì?", ["the night by the fire", "the rain", "the food"], 0, "\"I loved the night by the fire\"", "reading"),
            mc("Điều tệ nhất là gì?", ["the rain on Sunday morning", "the cold", "the long trip"], 0, "\"The worst thing was the rain on Sunday morning\"", "reading"),
            true_false("They saw a lot of stars.", True, "\"we saw hundreds of stars\"", "reading"),
            true_false("Minh wants a smaller tent next time.", False, "\"let's bring a bigger tent!\"", "reading"),
        ]),
        speaking(["Let's go camping this weekend!", "Ba Vi is the most beautiful place.", "Don't forget warm clothes."]),
    ],
})

# L8 Talking about a trip you took ----------------------------------------------
k = lesson("l8")
lessons.append({
    "slug": "a1-w7-l8-a-trip-you-took", "title": "Talking about a trip you took",
    "description": "Kể về một chuyến đi đã qua: đi đâu, với ai, làm gì, thế nào. Ôn quá khứ đơn: went, saw, took, was.",
    "activities": [
        pronunciation("Nối âm với đuôi -ed", "Đuôi -ed nối với nguyên âm của từ sau: walked‿along nghe như 'walk-ta-long', visited‿a nghe như 'visi-ti-da'. Nghe kỹ để biết câu ở quá khứ.", [], [
            heard(k + "1", "We stayed in a small hotel.", ["We stayed in a small hotel.", "We stay in a small hotel."], 0, "stayed‿in nối: 'stay-din'.", ED),
            heard(k + "2", "I visited a lot of temples.", ["I visited a lot of temples.", "I visit a lot of temples."], 0, "visited‿a: /ɪd/ nối với 'a'.", ED),
            heard(k + "3", "We walked along the beach.", ["We walked along the beach.", "We walk along the beach."], 0, "walked‿along: /t/ nối với 'along'.", ED),
            ending(k + "1", "travelled", "/d/", "Sau /l/ → /d/.", ED),
        ]),
        vocabulary("Chuyến đi", ["a1-travel", "a1-trip", "a1-holiday", "a1-vacation", "a1-plane", "a1-hotel",
                                 "a1-visit", "a1-beautiful", "a1-boat", "a1-island", "a1-city", "a1-enjoy"], [
            mc("Quá khứ của 'see' là gì?", ["saw", "seed", "seen"], 0, "see → saw.", G8),
            mc("Quá khứ của 'take' là gì?", ["took", "taked", "taken"], 0, "take → took.", G8),
            mc("\"How was your trip?\" nghĩa là gì?", ["Chuyến đi thế nào?", "Bạn đi bằng gì?", "Chuyến đi bao lâu?"], 0, "How was…? hỏi cảm nhận về việc đã qua.", "vocab:travel"),
        ]),
        grammar("Ôn quá khứ đơn: kể chuyến đi", "Có quy tắc: visit → visited, stay → stayed. Bất quy tắc: go → went, see → saw, take → took, eat → ate, fly → flew, swim → swam. was / were cho cảm nhận: It was amazing.", "g8-past-simple", [
            fill("Last summer we ___ (fly) to Phu Quoc.", ["flew"], "fly → flew.", G8),
            fill("We ___ (stay) in a hotel near the beach.", ["stayed"], "stay → stayed.", G8),
            mc("We ___ a boat trip to the islands.", ["took", "taked", "take"], 0, "take → took.", G8),
            error_correction("The food were delicious.", 2, ["was"], "The food (không đếm được, số ít) → was.", G8),
            transform("We swam in the sea.", "QUESTION", ["Did you swim in the sea?", "Did we swim in the sea?"], "Câu hỏi quá khứ: Did + chủ ngữ + swim?", G8),
        ]),
        listening(k, "Chuyến đi Phú Quốc", [
            ("A", "How was your holiday, Hoa?"), ("B", "It was amazing! We went to Phu Quoc for five days."),
            ("A", "Lucky you! How did you get there?"), ("B", "We flew from Hanoi. It took two hours."),
            ("A", "What did you do?"), ("B", "We swam every day and took a boat trip to the small islands. And we ate a lot of seafood!"),
            ("A", "Was the weather good?"), ("B", "Yes, except one day. It rained all afternoon, so we stayed in the hotel."),
        ], [
            numbers(k + "1", "We went to Phu Quoc for five days.", "Chuyến đi kéo dài mấy ngày?", "NUMBER", ["5"], "five = 5."),
            mc("Họ đến Phú Quốc bằng gì?", ["by plane", "by bus", "by train"], 0, "\"We flew from Hanoi.\"", "listening"),
            true_false("It was sunny every day.", False, "\"except one day. It rained all afternoon\"", "listening"),
        ]),
        reading("Chuyến đi Đà Lạt", "My trip to Da Lat. Last month my wife and I went to Da Lat for a long weekend. We took the night bus from Ho Chi Minh City. It was cheap, but we didn't sleep much! Da Lat was cool and green. We visited the flower gardens, walked around Xuan Huong Lake and drank coffee in small cafes. On the last day we rented a motorbike and rode to a waterfall. It was the best trip of the year.", [
            mc("Họ đến Đà Lạt bằng gì?", ["by night bus", "by plane", "by car"], 0, "\"We took the night bus\"", "reading"),
            true_false("They slept well on the bus.", False, "\"we didn't sleep much!\"", "reading"),
            mc("Ngày cuối họ làm gì?", ["rode a motorbike to a waterfall", "went shopping", "visited a museum"], 0, "\"we rented a motorbike and rode to a waterfall\"", "reading"),
            true_false("It was the best trip of the year.", True, "\"It was the best trip of the year.\"", "reading"),
        ]),
        speaking(["We went to Phu Quoc for five days.", "We took a boat trip to the islands.", "It was amazing!"]),
    ],
})

# L9 Buying souvenirs -----------------------------------------------------------
k = lesson("l9")
lessons.append({
    "slug": "a1-w7-l9-buying-souvenirs", "title": "Buying souvenirs",
    "description": "Mua quà lưu niệm, so sánh, mặc cả nhẹ nhàng. Ôn tập tuần 7: so sánh, How much, câu mệnh lệnh, quá khứ đơn.",
    "activities": [
        pronunciation("Ôn tập âm tuần 7", "Ôn /θ/, /ð/, /l/, /r/.", ["θ", "ð", "l", "r"], [
            minimal_pair(k + "1", [("three", "/θriː/"), ("tree", "/triː/")], 0, "'three' có /θ/.", "sound:θ"),
            minimal_pair(k + "2", [("lice", "/laɪs/"), ("rice", "/raɪs/")], 1, "'rice' có /r/.", "sound:r"),
            minimal_pair(k + "3", [("they", "/ðeɪ/"), ("day", "/deɪ/")], 1, "'day' có /d/.", "sound:d"),
            heard(k + "1", "This one is the cheapest.", ["This one is the cheapest.", "Dis one is the cheapest."], 0, "this /ðɪs/: lưỡi giữa răng.", "sound:ð"),
        ]),
        vocabulary("Quà lưu niệm", ["a1-gift", "a1-present", "a1-shop", "a1-buy", "a1-cheap", "a1-expensive",
                                    "a1-price", "a1-market", "a1-bag", "a1-color", "a1-hat", "a1-picture"], [
            mc("\"Souvenir\" là gì?", ["quà lưu niệm", "đồ ăn vặt", "bưu thiếp"], 0, "souvenir = quà lưu niệm.", "vocab:shopping"),
            mc("\"Can you give me a discount?\" nghĩa là gì?", ["Bạn giảm giá cho tôi được không?", "Bạn gói giúp tôi được không?", "Bạn đổi giúp tôi được không?"], 0, "discount = giảm giá.", "vocab:shopping"),
            mc("\"It's handmade\" nghĩa là gì?", ["Nó được làm thủ công", "Nó làm bằng máy", "Nó vừa tay"], 0, "handmade = làm bằng tay.", "vocab:shopping"),
        ]),
        grammar("Ôn tập: so sánh, How much, Let's", "So sánh hơn và nhất: This bag is cheaper than that one. It's the most beautiful. Hỏi giá: How much is it / are they? Rủ: Let's buy… Mệnh lệnh: Wrap it, please.", "g6-adjectives-comparison", [
            fill("The silk scarf is ___ (expensive) than the cotton one.", ["more expensive"], "Tính từ dài: more expensive than.", G6),
            mc("How much ___ these hats? — 50,000 each.", ["are", "is", "does"], 0, "these hats (số nhiều) → are.", G12),
            fill("Let's ___ (buy) some coffee for our colleagues.", ["buy"], "Let's + động từ nguyên mẫu.", G14),
            error_correction("This one is cheapest than that one.", 3, ["cheaper"], "So sánh hai thứ với than → cheaper.", G6),
            translate("Cái này rẻ nhất.", ["This one is the cheapest.", "This is the cheapest.", "This is the cheapest one."], "the cheapest.", G6),
        ]),
        listening(k, "Mua quà ở chợ Hội An", [
            ("A", "How much is this lantern?"), ("B", "One hundred and twenty thousand."),
            ("A", "Hmm, that's a bit expensive. What about the small one?"), ("B", "The small one is eighty thousand."),
            ("A", "I'd like three small ones. Can you give me a discount?"), ("B", "OK, three for two hundred thousand."),
            ("A", "Great. Can you wrap them, please? They're presents."), ("B", "Of course."),
        ], [
            numbers(k + "1", "The small one is eighty thousand.", "Đèn lồng nhỏ giá bao nhiêu nghìn đồng?", "NUMBER", ["80", "80000", "80,000", "80.000"], "EIGH-ty = 80."),
            mc("Cô ấy mua mấy cái đèn lồng?", ["three", "two", "one"], 0, "\"I'd like three small ones.\"", "listening"),
            numbers(k + "2", "OK, three for two hundred thousand.", "Ba cái giá bao nhiêu nghìn đồng?", "NUMBER", ["200", "200000", "200,000", "200.000"], "two hundred thousand = 200.000."),
        ]),
        reading("Mua gì làm quà ở Việt Nam?", "What to buy in Vietnam. Coffee is the most popular souvenir: it's cheap, light and easy to carry. Silk scarves from Hoi An are more expensive, but they're beautiful and handmade. Lanterns are fun, but they're bigger and not easy to put in a suitcase. At markets, ask the price first and smile when you ask for a discount. Don't buy things made from wild animals — it's bad for nature and it's illegal.", [
            mc("Quà phổ biến nhất là gì?", ["coffee", "silk scarves", "lanterns"], 0, "\"Coffee is the most popular souvenir\"", "reading"),
            true_false("Silk scarves are cheaper than coffee.", False, "\"Silk scarves… are more expensive\"", "reading"),
            mc("Vì sao đèn lồng khó mang?", ["They're bigger.", "They're expensive.", "They're heavy."], 0, "\"they're bigger and not easy to put in a suitcase\"", "reading"),
            true_false("You shouldn't buy things made from wild animals.", True, "\"Don't buy things made from wild animals\"", "reading"),
        ]),
        speaking(["How much is this lantern?", "Can you give me a discount?", "This one is the cheapest."]),
    ],
})

# Checkpoint lesson (week review) -------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a1-w7-review", "title": "Week 7 review",
    "description": "Ôn tập tuần 7: câu mệnh lệnh, Let's, can, so sánh, quá khứ đơn; thể thao, phim, du lịch và mua quà.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 7",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 8 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a1-w7-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "READING"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("___ (turn) left at the next street.", ["Turn"], "Câu mệnh lệnh: động từ ở đầu câu.", G14),
            fill("___ park here. It's not allowed. (phủ định)", ["Don't", "Do not"], "Don't + V.", G14),
            fill("Let's ___ (go) to the beach!", ["go"], "Let's + động từ nguyên mẫu.", G14),
            mc("How about ___ a film tonight?", ["watching", "watch", "to watch"], 0, "How about + V-ing.", G14),
            fill("My brother ___ play the guitar. He's very good. (có thể)", ["can"], "Khả năng → can.", G7),
            fill("This is ___ (good) hotel in the town.", ["the best"], "good → the best.", G6),
            fill("Last year we ___ (go) to Sa Pa.", ["went"], "go → went.", G8),
            error_correction("Don't touches the paintings.", 1, ["touch"], "Don't + động từ nguyên mẫu: touch.", G14),
            error_correction("We seed a lot of stars.", 1, ["saw"], "see → saw (bất quy tắc).", G8),
            translate("Đừng quên vé của bạn.", ["Don't forget your ticket.", "Do not forget your ticket.", "Don't forget your tickets."], "Don't + forget + your ticket.", G14),
            dictation(k + "1", "Let's meet at the bus stop.", ""),
            numbers(k + "2", "The museum opens at eight thirty.", "Bảo tàng mở cửa lúc mấy giờ?", "TIME", ["8:30"], "eight thirty = 8:30."),
            minimal_pair(k + "1", [("right", "/raɪt/"), ("light", "/laɪt/")], 0, "'right' có /r/.", "sound:r"),
            ending(k + "1", "visited", "/ɪd/", "Sau /t/ → /ɪd/.", ED),
        ],
    }],
})

# AI role-play (Tasks 67-70, D10): one scenario per situation lesson.
ROLE_PLAYS = {
    "a1-w7-l1-sports-you-play": "a1-w7-sports-you-play",
    "a1-w7-l2-going-to-the-cinema": "a1-w7-going-to-the-cinema",
    "a1-w7-l3-a-day-trip": "a1-w7-a-day-trip",
    "a1-w7-l4-at-the-museum": "a1-w7-at-the-museum",
    "a1-w7-l5-renting-a-bike": "a1-w7-renting-a-bike",
    "a1-w7-l6-taking-a-photo": "a1-w7-taking-a-photo",
    "a1-w7-l7-camping-weekend": "a1-w7-camping-weekend",
    "a1-w7-l8-a-trip-you-took": "a1-w7-a-trip-you-took",
    "a1-w7-l9-buying-souvenirs": "a1-w7-buying-souvenirs",
}

finish(lessons, {
    "slug": "a1-week-7", "title": "Week 7 · Free Time and Travel", "track": "CORE", "orderIndex": 7,
    "description": "Thể thao, xem phim, đi chơi trong ngày, bảo tàng, thuê xe, nhờ chụp ảnh, cắm trại, kể chuyến đi và mua quà. Ngữ pháp: câu mệnh lệnh, Let's; ôn so sánh, can, quá khứ đơn.",
    "icon": "map", "emoji": "🏕️", "color": "green",
}, ROLE_PLAYS)
