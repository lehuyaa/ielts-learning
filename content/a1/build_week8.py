"""Authoring source for A1 Week 8 · Real Life Review.

No new grammar: every lesson mixes G1-G14 in a real-life situation, with
longer texts. Sounds: sentence stress · weak forms · linking · question
intonation · contractions. The checkpoint is the end-of-A1 test (20 items).
Helpers: lesson_kit.py.

Usage (from content/a1):
    python3 build_week8.py [--vocab ../a1-vocabulary/out/a1_rows.json]
Outputs: week-8.json, audio_manifest_week-8.tsv
"""
from lesson_kit import *  # noqa: F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week

start_week(
    8,
    # Speaker genders per dialogue (A, B, C…), for the TTS voices.
    dialogue_voices={"l1": "FM", "l2": "MF", "l3": "FM", "l4": "FM", "l5": "MF",
                     "l6": "MF", "l7": "FM", "l8": "MF", "l9": "FM"},
    reading_genres={"l1": "MESSAGE", "l2": "ARTICLE", "l3": "MESSAGE", "l4": "MESSAGE", "l5": "EMAIL",
                    "l6": "NOTICE", "l7": "NOTICE", "l8": "SCHEDULE", "l9": "PROFILE"},
)

G1 = "grammar:g1-to-be"
G2 = "grammar:g2-nouns-articles"
G3 = "grammar:g3-present-simple"
G4 = "grammar:g4-present-continuous"
G5 = "grammar:g5-there-is-prepositions"
G6 = "grammar:g6-adjectives-comparison"
G7 = "grammar:g7-can-must-should"
G8 = "grammar:g8-past-simple"
G9 = "grammar:g9-future"
G10 = "grammar:g10-wh-questions"
G11 = "grammar:g11-pronouns-possessives"
G12 = "grammar:g12-some-any-quantity"
G13 = "grammar:g13-like-ing-would-like"
G14 = "grammar:g14-imperatives-lets"
SENTENCE_STRESS = "stress:sentence"
INTONATION = "stress:intonation"
LINKING = "sound:linking"
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence / word was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


def stressed(key, sentence, options, correct, explanation, question="Từ nào được nhấn mạnh nhất?"):
    """Sentence stress: which word is stressed / weak in the sentence heard."""
    return mc(f"{question} — \"{sentence}\"", options, correct, explanation, SENTENCE_STRESS,
              audio_url=audio(f"{key}-stress-s", sentence))


def intonation(key, sentence, rising, explanation):
    """Question intonation: does the voice go up or down at the end?"""
    return mc(f"Cuối câu giọng đi lên hay xuống? — \"{sentence}\"", ["lên ↗", "xuống ↘"], 0 if rising else 1,
              explanation, INTONATION, audio_url=audio(f"{key}-into", sentence))


# L1 Birthday party -------------------------------------------------------------
k = lesson("l1")
lessons.append({
    "slug": "a1-w8-l1-birthday-party", "title": "Birthday party",
    "description": "Chuẩn bị tiệc sinh nhật bất ngờ: ai làm gì, mua quà gì. Ôn will / going to, would like, đại từ.",
    "activities": [
        pronunciation("Trọng âm câu", "Từ mang nghĩa được nhấn (danh từ, động từ chính, tính từ, số); từ nhỏ đọc nhẹ: It's her BIRTHday on SATurday. Nghe từ được nhấn là hiểu ý chính.", [], [
            stressed(k + "1", "It's her birthday on Saturday.", ["her", "birthday", "on"], 1, "'birthday' và 'Saturday' mang nghĩa nên được nhấn."),
            stressed(k + "2", "Let's buy her a cake.", ["her", "a", "cake"], 2, "'buy' và 'cake' được nhấn; 'her', 'a' đọc nhẹ."),
            stressed(k + "3", "I'll bring the drinks.", ["the", "drinks", "I'll"], 0, "'the' đọc nhẹ /ðə/.", "Từ nào được đọc nhẹ (không nhấn)?"),
            stress(k + "1", "birthday", ["birth", "day"], 0, "BIRTH-day: nhấn âm đầu."),
        ]),
        vocabulary("Tiệc sinh nhật", ["a1-birthday", "a1-party", "a1-cake", "a1-present", "a1-gift", "a1-invite",
                                      "a1-celebrate", "a1-surprise", "a1-friend", "a1-song", "a1-dance", "a1-fun"], [
            mc("\"A surprise party\" là gì?", ["tiệc bất ngờ", "tiệc chia tay", "tiệc cưới"], 0, "surprise = bất ngờ.", "vocab:social"),
            mc("\"Happy birthday! Make a wish!\" nghĩa là gì?", ["Chúc mừng sinh nhật! Ước đi!", "Sinh nhật vui! Ăn bánh đi!", "Chúc mừng! Mở quà đi!"], 0, "make a wish = ước một điều.", "vocab:social"),
            mc("\"Keep it a secret\" nghĩa là gì?", ["giữ bí mật", "giữ món quà", "giữ chỗ"], 0, "secret = bí mật.", "vocab:social"),
        ]),
        grammar("Ôn tập: will, going to, would like, đại từ", "Kế hoạch đã có: be going to. Quyết định / đề nghị ngay: will ('ll). Mời: Would you like to…? Tân ngữ sau động từ: buy her a present, invite them.", "g9-future", [
            fill("We ___ (have) a party for Lan on Saturday. (kế hoạch)", ["are going to have", "'re going to have"], "Kế hoạch có sẵn → are going to have.", G9),
            mc("I don't have a present for her. — Don't worry, I ___ buy one.", ["'ll", "'m going", "did"], 0, "Đề nghị ngay lúc nói → I'll.", G9),
            fill("Would you like ___ come to the party?", ["to"], "Would you like + to + V.", G13),
            mc("Lan loves flowers. Let's buy ___ some roses.", ["her", "she", "hers"], 0, "Sau động từ: her.", G11),
            error_correction("Please don't tell she about the party.", 3, ["her"], "Sau động từ tell: her.", G11),
        ]),
        listening(k, "Tiệc sinh nhật bất ngờ", [
            ("A", "It's Lan's birthday on Saturday. Let's have a surprise party for her!"), ("B", "Great idea. Where?"),
            ("A", "At my flat. I'm going to invite everyone from the team."), ("B", "What can I do?"),
            ("A", "Can you order the cake? She loves chocolate."), ("B", "Sure, I'll order it tomorrow. What about a present?"),
            ("A", "Let's buy her a nice bag. Everyone can give fifty thousand."), ("B", "OK. And please don't tell her!"),
        ], [
            mc("Tiệc tổ chức ở đâu?", ["at the woman's flat", "at a restaurant", "at the office"], 0, "\"At my flat.\"", "listening"),
            mc("Lan thích bánh gì?", ["chocolate", "fruit", "cheese"], 0, "\"She loves chocolate.\"", "listening"),
            numbers(k + "1", "Everyone can give fifty thousand.", "Mỗi người góp bao nhiêu nghìn đồng?", "NUMBER", ["50", "50000", "50,000", "50.000"], "FIF-ty = 50."),
        ]),
        reading("Lời mời dự tiệc", "Shhh! It's a surprise! Lan is going to be 30 on Saturday, 23 November. We are having a party for her at Minh's flat (12A, Sun Tower) at 7 p.m. Please come at 6:45 — Lan is arriving at 7! There will be pizza, cake and karaoke. We're buying her a present together: please give 50,000 dong to Hung before Friday. Don't post anything online! Reply to this message if you can come.", [
            mc("Lan bao nhiêu tuổi?", ["30", "23", "12"], 0, "\"Lan is going to be 30\"", "reading"),
            mc("Khách nên đến lúc mấy giờ?", ["6:45", "7:00", "6:30"], 0, "\"Please come at 6:45\"", "reading"),
            true_false("You should post photos online.", False, "\"Don't post anything online!\"", "reading"),
            true_false("Everyone gives money for one present.", True, "\"We're buying her a present together\"", "reading"),
        ]),
        speaking(["Let's have a surprise party for her!", "I'll order the cake.", "Would you like to come?"]),
    ],
})

# L2 Tết holiday ----------------------------------------------------------------
k = lesson("l2")
lessons.append({
    "slug": "a1-w8-l2-tet-holiday", "title": "Tết holiday",
    "description": "Giới thiệu Tết với bạn nước ngoài: phong tục, món ăn, hoạt động. Ôn hiện tại đơn và câu hỏi Wh-. Ngữ điệu câu hỏi.",
    "activities": [
        pronunciation("Ngữ điệu câu hỏi", "Câu hỏi Yes/No thường lên giọng ở cuối ↗ (Do you visit your family?). Câu hỏi Wh- thường xuống giọng ↘ (What do you eat at Tết?).", [], [
            intonation(k + "1", "Do you visit your family at Tết?", True, "Câu hỏi Yes/No → lên giọng."),
            intonation(k + "2", "What do you eat at Tết?", False, "Câu hỏi Wh- → xuống giọng."),
            intonation(k + "3", "Is it a long holiday?", True, "Câu hỏi Yes/No → lên giọng."),
            intonation(k + "4", "Where does your family live?", False, "Câu hỏi Wh- → xuống giọng."),
        ]),
        vocabulary("Tết", ["a1-festival", "a1-holiday", "a1-family", "a1-visit", "a1-money", "a1-red",
                           "a1-new", "a1-year", "a1-flower", "a1-clean", "a1-wish", "a1-temple"], [
            mc("\"Lunar New Year\" là gì?", ["Tết Âm lịch", "Năm mới Dương lịch", "Trung thu"], 0, "Lunar = âm lịch.", "vocab:festival"),
            mc("\"Lucky money\" là gì?", ["tiền lì xì", "tiền thưởng", "tiền lương"], 0, "Tiền mừng tuổi trong phong bao đỏ.", "vocab:festival"),
            mc("\"Happy New Year!\" nghĩa là gì?", ["Chúc mừng năm mới!", "Chúc ngủ ngon!", "Chúc may mắn!"], 0, "Lời chúc Tết.", "vocab:festival"),
        ]),
        grammar("Ôn tập: hiện tại đơn và câu hỏi Wh-", "Phong tục, thói quen → hiện tại đơn: We clean the house. Children get lucky money. Hỏi: What do you eat? Where do you go? How long is the holiday?", "g3-present-simple", [
            fill("Before Tết, we always ___ (clean) the house.", ["clean"], "we → clean.", G3),
            fill("Children ___ (get) lucky money in red envelopes.", ["get"], "Children (số nhiều) → get.", G3),
            fill("___ do you eat at Tết? — Banh chung.", ["What"], "Hỏi món ăn → What.", G10),
            mc("How long ___ the Tết holiday? — About a week.", ["is", "does", "are"], 0, "the holiday (số ít) → is.", G10),
            error_correction("My grandmother make banh chung every year.", 2, ["makes"], "She → makes.", G3),
        ]),
        listening(k, "Kể về Tết", [
            ("A", "What's Tết like in Vietnam, Duc?"), ("B", "It's the biggest holiday of the year. Everyone goes home to their family."),
            ("A", "What do you do?"), ("B", "Before Tết we clean the house and buy flowers. On the first day we visit our grandparents."),
            ("A", "Do you eat special food?"), ("B", "Yes, banh chung — it's sticky rice with pork and beans. My mother makes it."),
            ("A", "And how long is the holiday?"), ("B", "Usually about seven days."),
        ], [
            true_false("At Tết, people go home to their family.", True, "\"Everyone goes home to their family.\"", "listening"),
            mc("Ngày mùng một Đức làm gì?", ["visits his grandparents", "cleans the house", "buys flowers"], 0, "\"On the first day we visit our grandparents.\"", "listening"),
            numbers(k + "1", "Usually about seven days.", "Kỳ nghỉ Tết thường bao nhiêu ngày?", "NUMBER", ["7"], "seven = 7."),
        ]),
        reading("Tết là gì?", "Tết is the Vietnamese Lunar New Year. It's usually in late January or February. For many people, it's the most important time of the year. Before Tết, families clean and decorate their homes with peach flowers in the north or yellow apricot flowers in the south. On New Year's Eve, people watch fireworks. During Tết, children wear new clothes and get lucky money in red envelopes. People visit relatives and friends and say 'Chúc mừng năm mới' — Happy New Year!", [
            mc("Tết thường vào tháng nào?", ["late January or February", "December", "March"], 0, "\"in late January or February\"", "reading"),
            mc("Miền Nam trang trí bằng hoa gì?", ["yellow apricot flowers", "peach flowers", "roses"], 0, "\"yellow apricot flowers in the south\"", "reading"),
            true_false("Children get lucky money in red envelopes.", True, "\"get lucky money in red envelopes\"", "reading"),
            true_false("People watch fireworks on the first day of the year.", False, "Xem pháo hoa vào đêm giao thừa (New Year's Eve).", "reading"),
        ]),
        speaking(["Tết is the biggest holiday of the year.", "We visit our grandparents.", "What do you eat at Tết?"]),
    ],
})

# L3 Plans for next month -------------------------------------------------------
k = lesson("l3")
lessons.append({
    "slug": "a1-w8-l3-plans-for-next-month", "title": "Plans for next month",
    "description": "Nói về kế hoạch tháng tới: học, làm, đi đâu. Ôn be going to, will, want to. Nối âm phụ âm – nguyên âm.",
    "activities": [
        pronunciation("Nối âm: phụ âm + nguyên âm", "Phụ âm cuối của từ trước nối với nguyên âm đầu của từ sau: going‿to‿ask, plan‿a‿trip, start‿an‿English course. Nói liền thì tự nhiên và dễ nghe hơn.", [], [
            heard(k + "1", "I'm going to start an English course.", ["I'm going to start an English course.", "I'm going to start English course."], 0, "start‿an‿English: nối liền 'star-ta-nEnglish'.", LINKING),
            heard(k + "2", "We plan a trip in August.", ["We plan a trip in August.", "We plan trip August."], 0, "plan‿a và trip‿in‿August nối liền.", LINKING),
            heard(k + "3", "Let's ask about it.", ["Let's ask about it.", "Let's ask it."], 0, "ask‿about‿it: 'as-ka-bou-tit'.", LINKING),
            dictation(k + "1", "I want to save some money.", "want‿to đọc nhẹ /wɑːnt tə/.", LINKING),
        ]),
        vocabulary("Kế hoạch", ["a1-plan", "a1-future", "a1-learn", "a1-course", "a1-save", "a1-money",
                                "a1-month", "a1-hope", "a1-want", "a1-start", "a1-finish", "a1-try"], [
            mc("\"Next month\" nghĩa là gì?", ["tháng sau", "tháng trước", "tháng này"], 0, "next = tiếp theo; last = trước.", "vocab:plans"),
            mc("\"I hope to…\" nghĩa là gì?", ["Tôi hy vọng sẽ…", "Tôi phải…", "Tôi đã…"], 0, "hope = hy vọng.", "vocab:plans"),
            mc("\"Save money\" nghĩa là gì?", ["tiết kiệm tiền", "tiêu tiền", "đổi tiền"], 0, "save = tiết kiệm.", "vocab:plans"),
        ]),
        grammar("Ôn tập: be going to, will, want to", "Kế hoạch: I'm going to + V. Dự đoán / quyết định ngay: I think I'll… It will be busy. Mong muốn: I want to / I'd like to / I hope to + V.", "g9-future", [
            fill("Next month I ___ (start) a new English course. (kế hoạch)", ["'m going to start", "am going to start"], "Kế hoạch → am going to start.", G9),
            fill("I think it ___ be a busy month. (dự đoán)", ["will", "'ll"], "Dự đoán → will.", G9),
            mc("I want ___ more money this year.", ["to save", "save", "saving"], 0, "want + to + V.", G13),
            error_correction("We are going to visiting Hue in December.", 4, ["visit"], "going to + động từ nguyên mẫu: visit.", G9),
            translate("Tháng sau tôi định học bơi.", ["I'm going to learn to swim next month.", "Next month I'm going to learn to swim.", "I am going to learn to swim next month.", "Next month I'm going to learn swimming."], "be going to + learn to swim.", G9),
        ]),
        listening(k, "Kế hoạch tháng 12", [
            ("A", "Do you have any plans for December?"), ("B", "Yes, lots! I'm going to start a new job on the first."),
            ("A", "Congratulations! What else?"), ("B", "I'm going to visit my parents in Nha Trang for a week. I haven't got much time, so I'll fly."),
            ("A", "Sounds great. Are you going to do anything for Christmas?"), ("B", "My friends want to have a dinner. I think I'll cook!"),
        ], [
            mc("Ngày 1 tháng 12 cô ấy làm gì?", ["start a new job", "fly to Nha Trang", "have a dinner"], 0, "\"I'm going to start a new job on the first.\"", "listening"),
            mc("Cô ấy sẽ ở Nha Trang bao lâu?", ["a week", "a month", "two days"], 0, "\"for a week\"", "listening"),
            true_false("She is going to take the train to Nha Trang.", False, "\"I'll fly.\"", "listening"),
        ]),
        reading("Danh sách mục tiêu", "My goals for next month. 1. I'm going to go to bed before 11 every night. 2. I'm going to practise English for 30 minutes a day with this app. 3. I want to save 2 million dong for a trip in the summer. 4. I'm not going to buy coffee every day — I'll make it at home. 5. I'd like to read one book in English. I'll check this list on the last day of the month!", [
            mc("Người viết muốn đi ngủ trước mấy giờ?", ["11", "10", "12"], 0, "\"go to bed before 11\"", "reading"),
            mc("Mỗi ngày luyện tiếng Anh bao lâu?", ["30 minutes", "one hour", "15 minutes"], 0, "\"for 30 minutes a day\"", "reading"),
            true_false("The writer is going to buy coffee every day.", False, "\"I'm not going to buy coffee every day\"", "reading"),
            true_false("The writer wants to save money for a summer trip.", True, "\"save 2 million dong for a trip in the summer\"", "reading"),
        ]),
        speaking(["I'm going to start a new course.", "I think I'll cook.", "I want to save some money."]),
    ],
})

# L4 Writing a postcard ---------------------------------------------------------
k = lesson("l4")
lessons.append({
    "slug": "a1-w8-l4-writing-a-postcard", "title": "Writing a postcard",
    "description": "Viết bưu thiếp / tin nhắn khi đi du lịch: đang ở đâu, đang làm gì, hôm qua làm gì. Ôn hiện tại tiếp diễn và quá khứ đơn. Từ đọc yếu.",
    "activities": [
        pronunciation("Từ đọc yếu: to, for, and, at, of", "Các từ nhỏ đọc rất nhẹ và ngắn: to /tə/, for /fər/, and /ən/, at /ət/, of /əv/. Wish you were here‿and see you soon!", [], [
            stressed(k + "1", "We're having a great time.", ["a", "great", "time"], 0, "'a' đọc nhẹ /ə/.", "Từ nào được đọc nhẹ (không nhấn)?"),
            stressed(k + "2", "I'm sitting at a cafe by the sea.", ["at", "sitting", "sea"], 0, "'at' đọc nhẹ /ət/.", "Từ nào được đọc nhẹ (không nhấn)?"),
            heard(k + "1", "It's sunny and hot.", ["It's sunny and hot.", "It's sunny in hot."], 0, "and đọc nhẹ /ən/ — nghe như 'sunny‿n‿hot'.", SENTENCE_STRESS),
            heard(k + "2", "Lots of love.", ["Lots of love.", "Lots off love."], 0, "of đọc nhẹ /əv/.", SENTENCE_STRESS),
        ]),
        vocabulary("Bưu thiếp du lịch", ["a1-beach", "a1-sea", "a1-hotel", "a1-sunny", "a1-swim", "a1-send",
                                         "a1-wish", "a1-weather", "a1-food", "a1-delicious", "a1-relax", "a1-miss-verb"], [
            mc("\"Wish you were here!\" nghĩa là gì?", ["Ước gì bạn ở đây!", "Bạn ở đâu vậy?", "Mong bạn đến!"], 0, "Câu quen thuộc cuối bưu thiếp.", "vocab:travel"),
            mc("\"Lots of love\" ở cuối thư nghĩa là gì?", ["thân thương (lời chào cuối thư)", "rất nhiều tình yêu đang đến", "tôi yêu bạn nhiều"], 0, "Lời chào thân mật cuối thư.", "vocab:travel"),
            mc("\"I miss you\" nghĩa là gì?", ["Tôi nhớ bạn", "Tôi lỡ chuyến", "Tôi mất bạn"], 0, "miss = nhớ (người).", "vocab:travel"),
        ]),
        grammar("Ôn tập: hiện tại tiếp diễn và quá khứ đơn", "Việc đang làm lúc viết: I'm sitting on the beach. We're staying in a small hotel. Việc đã làm: Yesterday we visited… / We went…. Cảm nhận: It was amazing.", "g4-present-continuous", [
            fill("I ___ (write) this card at a cafe by the sea. (đang)", ["'m writing", "am writing"], "Đang làm → am writing.", G4),
            fill("Yesterday we ___ (go) to an island.", ["went"], "go → went.", G8),
            mc("We ___ in a small hotel near the beach this week.", ["are staying", "stay", "stayed"], 0, "Tạm thời trong tuần này → are staying.", G4),
            error_correction("The food is delicious and we eats a lot.", 6, ["eat"], "we → eat.", G3),
            transform("We are swimming every day.", "QUESTION", ["Are you swimming every day?", "Are we swimming every day?"], "Đưa are lên trước chủ ngữ.", G4),
        ]),
        listening(k, "Gọi điện từ Côn Đảo", [
            ("A", "Hi Mum! I'm calling from Con Dao."), ("B", "Hello! How is it?"),
            ("A", "It's beautiful. I'm sitting on the beach right now. The sea is so blue."), ("B", "Lucky you! What did you do yesterday?"),
            ("A", "We took a boat to a small island and saw some turtles."), ("B", "Wow. Is the weather good?"),
            ("A", "It's sunny and hot every day. I'm sending you some photos now."), ("B", "Have fun, and don't forget sun cream!"),
        ], [
            mc("Cô ấy đang ở đâu?", ["on the beach", "in the hotel", "on a boat"], 0, "\"I'm sitting on the beach right now.\"", "listening"),
            mc("Hôm qua họ thấy gì?", ["turtles", "dolphins", "whales"], 0, "\"saw some turtles\"", "listening"),
            true_false("It rained yesterday.", False, "\"It's sunny and hot every day.\"", "listening"),
        ]),
        reading("Bưu thiếp từ Sa Pa", "Dear Linh, greetings from Sa Pa! We arrived on Monday after a long night bus. Right now I'm sitting in a cafe and looking at the mountains — they're amazing. It's cold here, about 10°C, so I'm wearing two jackets! Yesterday we walked to Cat Cat village and ate grilled corn. Tomorrow we're going to climb Fansipan by cable car. I miss you — wish you were here! Lots of love, Thu", [
            mc("Họ đến Sa Pa bằng gì?", ["night bus", "train", "plane"], 0, "\"after a long night bus\"", "reading"),
            mc("Thu đang làm gì?", ["sitting in a cafe, looking at the mountains", "walking to a village", "climbing Fansipan"], 0, "\"Right now I'm sitting in a cafe…\"", "reading"),
            true_false("It's hot in Sa Pa.", False, "\"It's cold here, about 10°C\"", "reading"),
            true_false("They are going to Fansipan tomorrow.", True, "\"Tomorrow we're going to climb Fansipan\"", "reading"),
        ]),
        speaking(["I'm sitting on the beach right now.", "Yesterday we took a boat to an island.", "Wish you were here!"]),
    ],
})

# L5 Shopping online ------------------------------------------------------------
k = lesson("l5")
lessons.append({
    "slug": "a1-w8-l5-shopping-online", "title": "Shopping online",
    "description": "Mua hàng online: so sánh giá, hỏi giao hàng, phàn nàn khi giao sai. Ôn so sánh, How much / How many, some / any. Số 13 hay 30?",
    "activities": [
        pronunciation("Nghe số: thirteen hay thirty?", "Số -teen nhấn âm sau và có /n/: thirTEEN (13), fifTEEN (15). Số -ty nhấn âm đầu: THIRty (30), FIFty (50). Nghe trọng âm là biết.", [], [
            numbers(k + "1", "It's thirteen dollars.", "Giá bao nhiêu đô?", "NUMBER", ["13"], "thir-TEEN = 13: nhấn âm sau.", "stress"),
            numbers(k + "2", "It's thirty dollars.", "Giá bao nhiêu đô?", "NUMBER", ["30"], "THIR-ty = 30: nhấn âm đầu.", "stress"),
            numbers(k + "3", "Delivery takes fifteen days.", "Giao hàng mất bao nhiêu ngày?", "NUMBER", ["15"], "fif-TEEN = 15.", "stress"),
            stress(k + "1", "fifty", ["fif", "ty"], 0, "FIF-ty = 50: nhấn âm đầu."),
        ]),
        vocabulary("Mua sắm online", ["a1-online", "a1-order", "a1-price", "a1-cheap", "a1-expensive", "a1-website",
                                      "a1-internet", "a1-item", "a1-size", "a1-return", "a1-pay", "a1-credit-card"], [
            mc("\"Add to cart\" nghĩa là gì?", ["thêm vào giỏ hàng", "thanh toán", "xóa khỏi giỏ"], 0, "cart = giỏ hàng.", "vocab:shopping"),
            mc("\"Free delivery\" nghĩa là gì?", ["miễn phí giao hàng", "giao hàng nhanh", "trả tiền khi nhận"], 0, "delivery = giao hàng.", "vocab:shopping"),
            mc("\"The wrong item\" nghĩa là gì?", ["sai món hàng", "món hàng hỏng", "món hàng đắt"], 0, "wrong = sai; item = món hàng.", "vocab:shopping"),
        ]),
        grammar("Ôn tập: so sánh, How much / How many, some / any", "So sánh: This shop is cheaper than that one. It's the best price. Hỏi: How much is the delivery? How many items did you order? Câu phủ định: I didn't get any shoes.", "g6-adjectives-comparison", [
            fill("This phone is ___ (cheap) on Shopee than on Lazada.", ["cheaper"], "cheap → cheaper.", G6),
            fill("How ___ is the delivery? — It's free.", ["much"], "Hỏi giá → How much.", G12),
            mc("How ___ T-shirts did you order?", ["many", "much", "long"], 0, "T-shirts đếm được → How many.", G12),
            error_correction("I ordered some shoes, but I didn't get some shoes.", 9, ["any"], "Câu phủ định → any.", G12),
            fill("This is ___ (good) price online.", ["the best"], "good → the best.", G6),
        ]),
        listening(k, "Gọi cho cửa hàng online", [
            ("A", "Hello, Fast Shop customer service."), ("B", "Hi. I ordered a blue jacket last week, but you sent me a black one."),
            ("A", "I'm sorry about that. What's your order number?"), ("B", "It's three oh two four five."),
            ("A", "Thank you. Would you like a new blue jacket or your money back?"), ("B", "A new one, please. How long does it take?"),
            ("A", "Two or three days. And please send the black one back. It's free."),
        ], [
            mc("Cô ấy nhận được gì?", ["a black jacket", "a blue jacket", "nothing"], 0, "\"you sent me a black one\"", "listening"),
            numbers(k + "4", "It's three oh two four five.", "Mã đơn hàng là gì?", "NUMBER", ["30245"], "three oh two four five = 30245."),
            mc("Cô ấy muốn gì?", ["a new blue jacket", "her money back", "a bigger size"], 0, "\"A new one, please.\"", "listening"),
        ]),
        reading("Email xác nhận đơn hàng", "Thank you for your order! Order #30245. Items: 1 blue jacket (size M) — 450,000 dong; 2 T-shirts (white, size L) — 2 × 120,000 dong. Delivery: free. Total: 690,000 dong. Payment: cash on delivery. Your order will arrive in 3–5 days. You can return items within 7 days if they are new and have the labels on. Track your order on our website.", [
            mc("Đơn hàng có mấy áo phông?", ["2", "1", "3"], 0, "\"2 T-shirts\"", "reading"),
            mc("Tổng tiền là bao nhiêu?", ["690,000 dong", "450,000 dong", "570,000 dong"], 0, "\"Total: 690,000 dong.\"", "reading"),
            true_false("You pay for delivery.", False, "\"Delivery: free.\"", "reading"),
            true_false("You pay when the order arrives.", True, "\"Payment: cash on delivery.\"", "reading"),
        ]),
        speaking(["I ordered a blue jacket last week.", "You sent me the wrong item.", "How long does it take?"]),
    ],
})

# L6 A job fair -----------------------------------------------------------------
k = lesson("l6")
lessons.append({
    "slug": "a1-w8-l6-a-job-fair", "title": "A job fair",
    "description": "Ở hội chợ việc làm: giới thiệu bản thân, kinh nghiệm, kỹ năng. Ôn to be, can, quá khứ đơn, would like to. Trọng âm từ.",
    "activities": [
        pronunciation("Trọng âm từ nghề nghiệp", "Nghe và nhấn đúng âm tiết: MAN-a-ger, en-gi-NEER, ac-COUNT-ant, de-VEL-op-er, com-PU-ter. Sai trọng âm thì người nghe khó hiểu dù phát âm đúng từng âm.", [], [
            stress(k + "1", "engineer", ["en", "gi", "neer"], 2, "en-gi-NEER: nhấn âm cuối."),
            stress(k + "2", "manager", ["man", "a", "ger"], 0, "MAN-a-ger: nhấn âm đầu."),
            stress(k + "3", "computer", ["com", "pu", "ter"], 1, "com-PU-ter: nhấn âm giữa."),
            stress(k + "4", "accountant", ["ac", "count", "ant"], 1, "ac-COUNT-ant: nhấn âm giữa."),
        ]),
        vocabulary("Hội chợ việc làm", ["a1-job", "a1-interview", "a1-company", "a1-speak", "a1-english", "a1-computer",
                    "a1-engineer", "a1-manager", "a1-accountant", "a1-work", "a1-team", "a1-salesperson"], [
            mc("\"Full-time job\" là gì?", ["việc làm toàn thời gian", "việc làm bán thời gian", "việc làm tạm thời"], 0, "full-time ↔ part-time.", "vocab:work"),
            mc("\"CV\" là gì?", ["sơ yếu lý lịch", "thư mời", "hợp đồng"], 0, "CV = sơ yếu lý lịch (Mỹ: résumé).", "vocab:work"),
            mc("\"I have three years of experience\" nghĩa là gì?", ["Tôi có ba năm kinh nghiệm", "Tôi đã làm ba công việc", "Tôi học ba năm"], 0, "experience = kinh nghiệm.", "vocab:work"),
        ]),
        grammar("Ôn tập: giới thiệu bản thân khi xin việc", "to be: I'm an accountant. Quá khứ: I worked at… for three years. can: I can speak English and use Excel. would like to: I'd like to apply for this job.", "g7-can-must-should", [
            fill("I ___ an IT student at Bach Khoa University.", ["am", "'m"], "I → am.", G1),
            fill("I ___ (work) at a bank for two years. (đã, nay không còn)", ["worked"], "Quá khứ: worked.", G8),
            mc("I ___ speak English and Japanese.", ["can", "am", "do"], 0, "Khả năng → can.", G7),
            fill("I'd like ___ apply for the sales job.", ["to"], "would like + to + V.", G13),
            error_correction("I can uses Excel and Photoshop.", 2, ["use"], "can + động từ nguyên mẫu: use.", G7),
        ]),
        listening(k, "Nói chuyện ở quầy tuyển dụng", [
            ("A", "Hi! Are you interested in working for us?"), ("B", "Yes. I'd like to apply for the marketing job."),
            ("A", "Great. Tell me about yourself."), ("B", "I'm Mai. I studied business, and I worked at a travel company for two years."),
            ("A", "Can you speak English?"), ("B", "Yes, I can. I use it every day. I can also make videos and design posters."),
            ("A", "Perfect. Please send your CV to this email. We're doing interviews next week."),
        ], [
            mc("Mai muốn ứng tuyển vị trí nào?", ["marketing", "sales", "accountant"], 0, "\"the marketing job\"", "listening"),
            numbers(k + "1", "I worked at a travel company for two years.", "Mai làm ở công ty du lịch mấy năm?", "NUMBER", ["2"], "two years = 2 năm."),
            true_false("Mai can't speak English.", False, "\"Yes, I can. I use it every day.\"", "listening"),
        ]),
        reading("Thông báo tuyển dụng", "We're hiring! Green Travel is looking for a Customer Service Assistant. Full-time, Monday to Friday, 8:30 a.m. – 5:30 p.m. You must speak good English. You should be friendly and patient. Experience in tourism is good, but not necessary — we can train you. Salary: 10–12 million dong a month, plus a bonus at Tết. Send your CV to jobs@greentravel.vn before 30 November.", [
            mc("Công việc làm những ngày nào?", ["Monday to Friday", "every day", "weekends"], 0, "\"Monday to Friday\"", "reading"),
            true_false("You must have experience in tourism.", False, "\"good, but not necessary\"", "reading"),
            mc("Lương bao nhiêu?", ["10–12 million dong a month", "5 million dong", "20 million dong"], 0, "\"Salary: 10–12 million dong a month\"", "reading"),
            true_false("You must speak good English.", True, "\"You must speak good English.\"", "reading"),
        ]),
        speaking(["I'd like to apply for this job.", "I worked at a bank for two years.", "I can speak English."]),
    ],
})

# L7 Helping a tourist ----------------------------------------------------------
k = lesson("l7")
lessons.append({
    "slug": "a1-w8-l7-helping-a-tourist", "title": "Helping a tourist",
    "description": "Giúp khách du lịch hỏi đường, gợi ý chỗ ăn chơi. Ôn câu mệnh lệnh, there is / are, giới từ, should. Ngữ điệu câu hỏi.",
    "activities": [
        pronunciation("Ngữ điệu: hỏi lại và lời đề nghị", "Hỏi lại khi chưa nghe rõ: Sorry? ↗ Excuse me? ↗. Câu hỏi lựa chọn (A or B?) lên giọng ở A ↗, xuống ở B ↘. Câu hỏi Wh- xuống ↘.", [], [
            intonation(k + "1", "Sorry?", True, "Hỏi lại → lên giọng."),
            intonation(k + "2", "Where are you going?", False, "Câu hỏi Wh- → xuống giọng."),
            intonation(k + "3", "Can I help you?", True, "Câu hỏi Yes/No → lên giọng."),
            intonation(k + "4", "How long are you staying in Hanoi?", False, "Câu hỏi Wh- → xuống giọng."),
        ]),
        vocabulary("Giúp khách du lịch", ["a1-tourist", "a1-map", "a1-street", "a1-station", "a1-help", "a1-way",
                                          "a1-left", "a1-right", "a1-straight", "a1-near", "a1-far", "a1-corner"], [
            mc("\"Are you lost?\" nghĩa là gì?", ["Bạn bị lạc à?", "Bạn mất đồ à?", "Bạn mệt à?"], 0, "lost = bị lạc.", "vocab:directions"),
            mc("\"It's on your left\" nghĩa là gì?", ["Nó ở bên trái bạn", "Rẽ trái", "Nó bên phải bạn"], 0, "on your left = phía bên trái.", "vocab:directions"),
            mc("\"You can't miss it\" nghĩa là gì?", ["Dễ thấy lắm, không lỡ được đâu", "Bạn không được bỏ qua", "Bạn không thể đến"], 0, "Câu nói khi chỉ đường đến chỗ dễ tìm.", "vocab:directions"),
        ]),
        grammar("Ôn tập: chỉ đường và gợi ý", "Chỉ đường bằng câu mệnh lệnh: Go straight, turn left, cross the road. Vị trí: There's a bank on the corner. It's next to / opposite / between… Gợi ý: You should try… Let's…", "g14-imperatives-lets", [
            fill("___ (go) straight and turn right at the lights.", ["Go"], "Chỉ đường: động từ ở đầu câu.", G14),
            fill("There ___ a good pho restaurant near here.", ["is", "'s"], "a restaurant số ít → There is.", G5),
            mc("The museum is ___ the bank and the post office.", ["between", "next", "on"], 0, "Ở giữa hai chỗ → between… and….", G5),
            fill("You ___ try egg coffee. It's delicious. (lời khuyên)", ["should"], "Lời khuyên → should.", G7),
            error_correction("Crossing the road at the traffic lights.", 0, ["Cross"], "Câu mệnh lệnh: động từ nguyên mẫu, Cross.", G14),
        ]),
        listening(k, "Chỉ đường cho khách", [
            ("A", "Excuse me, are you lost? Can I help you?"), ("B", "Yes, please. I'm looking for the Temple of Literature."),
            ("A", "It's not far. Go straight on this street and turn left at the second traffic light."), ("B", "The second light, then left."),
            ("A", "Yes. Then walk for about five minutes. It's on your right, opposite a big hotel."), ("B", "Thank you! Is there a good place to eat near there?"),
            ("A", "Yes, there's a nice bun cha restaurant on the corner. You should try it!"),
        ], [
            mc("Khách tìm chỗ nào?", ["the Temple of Literature", "a big hotel", "a bun cha restaurant"], 0, "\"the Temple of Literature\"", "listening"),
            mc("Rẽ trái ở đâu?", ["at the second traffic light", "at the first traffic light", "at the corner"], 0, "\"turn left at the second traffic light\"", "listening"),
            true_false("The temple is next to a big hotel.", False, "Đối diện (opposite) khách sạn lớn.", "listening"),
        ]),
        reading("Bản đồ hướng dẫn du khách", "Welcome to the Old Quarter! You are here: Hoan Kiem Lake (north side). Dong Xuan Market: walk north on Hang Dao Street for 15 minutes. Water puppet theatre: on the corner, opposite the lake — shows at 4 p.m., 5:30 p.m. and 8 p.m. Night market: Friday to Sunday, 6 p.m. – 11 p.m., on Hang Dao Street. Please be careful with motorbikes and keep your bag in front of you.", [
            mc("Đi bộ đến chợ Đồng Xuân mất bao lâu?", ["15 minutes", "5 minutes", "30 minutes"], 0, "\"for 15 minutes\"", "reading"),
            mc("Nhà hát múa rối ở đâu?", ["on the corner, opposite the lake", "next to the market", "on Hang Dao Street"], 0, "\"on the corner, opposite the lake\"", "reading"),
            true_false("The night market is open every day.", False, "Chợ đêm mở thứ Sáu đến Chủ nhật.", "reading"),
            true_false("You should keep your bag in front of you.", True, "\"keep your bag in front of you\"", "reading"),
        ]),
        speaking(["Excuse me, can I help you?", "Go straight and turn left at the lights.", "You should try bun cha!"]),
    ],
})

# L8 A busy day at work ---------------------------------------------------------
k = lesson("l8")
lessons.append({
    "slug": "a1-w8-l8-a-busy-day-at-work", "title": "A busy day at work",
    "description": "Một ngày bận rộn: thường ngày làm gì, hôm nay đang làm gì, đã xong việc gì. Ôn hiện tại đơn, hiện tại tiếp diễn, quá khứ đơn. Dạng rút gọn.",
    "activities": [
        pronunciation("Dạng rút gọn khi nói", "Người bản xứ hầu như luôn rút gọn: I am → I'm, she is → she's, I will → I'll, do not → don't, did not → didn't. Nghe được dạng rút gọn là hiểu nhanh hơn.", [], [
            heard(k + "1", "I'm working on the report.", ["I'm working on the report.", "I working on the report."], 0, "I'm = I am: /aɪm/.", SENTENCE_STRESS),
            heard(k + "2", "She's in a meeting.", ["She's in a meeting.", "She in a meeting."], 0, "She's = She is.", SENTENCE_STRESS),
            heard(k + "3", "I'll call you back.", ["I'll call you back.", "I call you back."], 0, "I'll = I will: /aɪl/.", SENTENCE_STRESS),
            heard(k + "4", "We didn't finish it.", ["We didn't finish it.", "We did finish it."], 0, "didn't được nhấn: /ˈdɪdnt/.", SENTENCE_STRESS),
        ]),
        vocabulary("Ngày làm việc bận rộn", ["a1-busy", "a1-meeting", "a1-email", "a1-report", "a1-office", "a1-boss",
                                             "a1-late", "a1-early", "a1-lunch", "a1-tired", "a1-finish", "a1-project"], [
            mc("\"I'm snowed under\" nghĩa là gì?", ["Tôi ngập đầu trong công việc", "Tôi bị lạnh", "Tôi đang nghỉ"], 0, "Thành ngữ: rất nhiều việc.", "vocab:work"),
            mc("\"Deadline\" là gì?", ["hạn chót", "giờ nghỉ trưa", "cuộc họp"], 0, "deadline = hạn phải xong.", "vocab:work"),
            mc("\"I'm working late tonight\" nghĩa là gì?", ["Tối nay tôi làm muộn", "Tối nay tôi đến muộn", "Tôi hay làm muộn"], 0, "work late = làm đến muộn.", "vocab:work"),
        ]),
        grammar("Ôn tập: thường ngày, hôm nay, hôm qua", "Thói quen: I usually start at 8. Hôm nay đang khác: Today I'm working from home. Đã làm: This morning I finished the report. Hỏi: What are you doing? What did you do?", "g4-present-continuous", [
            fill("I usually ___ (have) lunch at 12, but today I'm eating at my desk.", ["have"], "Thói quen → have.", G3),
            fill("Sorry, I can't talk now. I ___ (write) an important email.", ["'m writing", "am writing"], "Đang làm → am writing.", G4),
            fill("This morning I ___ (finish) the sales report.", ["finished"], "Đã xong → finished.", G8),
            mc("What ___ you doing right now? — I'm in a meeting.", ["are", "do", "did"], 0, "Đang làm → are you doing?", G4),
            error_correction("Yesterday I work until nine p.m.", 2, ["worked"], "Yesterday → worked.", G8),
        ]),
        listening(k, "Một ngày bận rộn", [
            ("A", "You look tired, Nam. Are you OK?"), ("B", "It's a crazy day. I usually finish at five, but today I'm working late."),
            ("A", "Why?"), ("B", "The deadline for the big project is tomorrow. This morning I had three meetings."),
            ("A", "Did you have lunch?"), ("B", "No, I didn't. I'm eating a sandwich now."),
            ("A", "Can I help you with anything?"), ("B", "Yes, please! Can you check these numbers?"),
        ], [
            mc("Nam thường tan làm lúc mấy giờ?", ["at five", "at six", "at nine"], 0, "\"I usually finish at five\"", "listening"),
            numbers(k + "1", "This morning I had three meetings.", "Sáng nay Nam có mấy cuộc họp?", "NUMBER", ["3"], "three = 3."),
            true_false("Nam had lunch at a restaurant.", False, "\"No, I didn't. I'm eating a sandwich now.\"", "listening"),
        ]),
        reading("Lịch làm việc hôm nay", "Tuesday — Hieu's schedule. 8:00 Check emails. 9:00 Team meeting (Room 3). 10:30 Call with the customer in Singapore — in English! 12:00 Lunch with the new colleague, Lan. 1:30 Finish the sales report (deadline: 5 p.m. today!). 3:00 Interview a new designer. 4:30 Send the report to Ms Phuong. 6:00 Gym — don't forget the sports bag!", [
            mc("Cuộc gọi với khách hàng Singapore lúc mấy giờ?", ["10:30", "9:00", "3:00"], 0, "\"10:30 Call with the customer in Singapore\"", "reading"),
            mc("Hạn chót của báo cáo là khi nào?", ["5 p.m. today", "tomorrow", "4:30 p.m."], 0, "\"deadline: 5 p.m. today!\"", "reading"),
            true_false("Hieu is having lunch alone.", False, "Ăn trưa với đồng nghiệp mới Lan.", "reading"),
            true_false("Hieu is going to the gym after work.", True, "\"6:00 Gym\"", "reading"),
        ]),
        speaking(["I usually finish at five.", "Today I'm working late.", "This morning I had three meetings."]),
    ],
})

# L9 About me: then and now -----------------------------------------------------
k = lesson("l9")
lessons.append({
    "slug": "a1-w8-l9-then-and-now", "title": "About me: then and now",
    "description": "Bài cuối A1: kể về bản thân ngày xưa và bây giờ, ước mơ tương lai. Ôn tất cả: quá khứ, hiện tại, tương lai, so sánh.",
    "activities": [
        pronunciation("Tổng ôn âm A1", "Ôn các cặp âm quan trọng nhất của A1.", ["iː", "ɪ", "θ", "l", "r"], [
            minimal_pair(k + "1", [("live", "/lɪv/"), ("leave", "/liːv/")], 0, "'live' có /ɪ/ ngắn.", "sound:ɪ"),
            minimal_pair(k + "2", [("think", "/θɪŋk/"), ("sink", "/sɪŋk/")], 0, "'think' có /θ/.", "sound:θ"),
            minimal_pair(k + "3", [("lead", "/liːd/"), ("read", "/riːd/")], 1, "'read' có /r/.", "sound:r"),
            ending(k + "1", "changed", "/d/", "Sau /dʒ/ hữu thanh → /d/.", "sound:ending-ed"),
        ]),
        vocabulary("Ngày xưa và bây giờ", ["a1-child", "a1-young", "a1-old", "a1-then", "a1-now", "a1-live",
                                           "a1-school", "a1-student", "a1-dream", "a1-change", "a1-different", "a1-remember"], [
            mc("\"When I was a child…\" nghĩa là gì?", ["Khi tôi còn nhỏ…", "Khi tôi có con…", "Khi tôi đi học…"], 0, "child = đứa trẻ.", "vocab:life"),
            mc("\"My life is very different now\" nghĩa là gì?", ["Cuộc sống của tôi bây giờ rất khác", "Cuộc sống của tôi rất khó", "Tôi muốn thay đổi cuộc sống"], 0, "different = khác.", "vocab:life"),
            mc("\"My dream is to…\" nghĩa là gì?", ["Ước mơ của tôi là…", "Tôi mơ thấy…", "Tôi nhớ…"], 0, "dream = ước mơ.", "vocab:life"),
        ]),
        grammar("Tổng ôn: quá khứ, hiện tại, tương lai", "Ngày xưa: I lived in Nam Dinh. I was shy. Bây giờ: I live in Hanoi. I'm more confident. Tương lai: I'm going to… / I'd like to… So sánh: My life is busier than before.", "g8-past-simple", [
            fill("When I was a child, I ___ (live) in a small village.", ["lived"], "Ngày xưa → lived.", G8),
            fill("Now I ___ (live) in Ho Chi Minh City.", ["live"], "Bây giờ → live.", G3),
            fill("My life now is ___ (busy) than before.", ["busier"], "busy → busier (y → i).", G6),
            mc("In five years, I ___ have my own business. (dự định)", ["am going to", "went to", "am"], 0, "Kế hoạch → am going to.", G9),
            error_correction("When I was young, I don't like English.", 6, ["didn't"], "Chuyện ngày xưa → didn't like.", G8),
        ]),
        listening(k, "Ngày xưa và bây giờ", [
            ("A", "Where did you grow up, Huong?"), ("B", "In a small village in Thanh Hoa. My parents were farmers."),
            ("A", "What were you like as a child?"), ("B", "I was very shy. I didn't talk much at school."),
            ("A", "And now? You're a teacher!"), ("B", "Yes! Now I talk all day. I'm much more confident than before."),
            ("A", "What are your plans for the future?"), ("B", "I'm going to study for a master's degree, and I'd like to work abroad one day."),
        ], [
            mc("Hương lớn lên ở đâu?", ["a small village in Thanh Hoa", "Hanoi", "a big city"], 0, "\"In a small village in Thanh Hoa.\"", "listening"),
            true_false("Huong was very talkative as a child.", False, "\"I was very shy.\"", "listening"),
            mc("Bây giờ Hương làm nghề gì?", ["a teacher", "a farmer", "a student"], 0, "\"You're a teacher!\"", "listening"),
        ]),
        reading("Tôi: ngày ấy và bây giờ", "Me: then and now. Ten years ago, I was a student in Hue. I lived with three friends in a small room, and I rode an old bike everywhere. I didn't have much money, but I was happy. I couldn't speak English — I was too shy! Now I live in Da Nang with my wife and our son. I work for a software company, and I use English every day in meetings. My life is busier, but it's more interesting. Next year, I'm going to take an English test, and one day I'd like to travel around Europe with my family.", [
            mc("Mười năm trước người viết sống ở đâu?", ["in Hue", "in Da Nang", "in Europe"], 0, "\"I was a student in Hue\"", "reading"),
            true_false("Ten years ago, the writer could speak English well.", False, "\"I couldn't speak English\"", "reading"),
            mc("Bây giờ anh ấy dùng tiếng Anh khi nào?", ["every day in meetings", "only on holiday", "never"], 0, "\"I use English every day in meetings\"", "reading"),
            true_false("He is going to take an English test next year.", True, "\"Next year, I'm going to take an English test\"", "reading"),
        ]),
        speaking(["When I was a child, I lived in a small village.", "Now I live in the city.", "I'm going to study English every day."]),
    ],
})

# Checkpoint lesson (end of A1) ----------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a1-w8-review", "title": "Week 8 review · A1 final test",
    "description": "Bài kiểm tra cuối A1: 20 câu ngẫu nhiên từ tuần 8 về tất cả 14 chủ điểm ngữ pháp, nghe, phát âm và một cuộc hội thoại không gợi ý.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối A1",
        "instructionsVi": "20 câu ngẫu nhiên ôn toàn bộ A1, rồi một cuộc hội thoại với AI (không có gợi ý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để hoàn thành cấp A1 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a1-w8-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "READING"], "itemCount": 20, "speaking": True},
        "exercises": [
            fill("My parents ___ teachers. (to be)", ["are"], "They → are.", G1),
            mc("She is ___ engineer.", ["an", "a", "the"], 0, "engineer bắt đầu bằng âm nguyên âm → an.", G2),
            fill("He ___ (go) to work by bus every day.", ["goes"], "He → goes.", G3),
            fill("Be quiet! The baby ___ (sleep).", ["is sleeping", "'s sleeping"], "Đang ngủ → is sleeping.", G4),
            fill("There ___ two cafes on my street.", ["are"], "two cafes → There are.", G5),
            fill("Hanoi is ___ (big) than Hue.", ["bigger"], "big → bigger.", G6),
            mc("You ___ smoke in the hospital.", ["mustn't", "must", "should"], 0, "Cấm → mustn't.", G7),
            fill("Last night we ___ (eat) at a Korean restaurant.", ["ate"], "eat → ate.", G8),
            fill("Look at the sky. It ___ rain. (dấu hiệu)", ["is going to", "'s going to"], "Có dấu hiệu → is going to.", G9),
            fill("___ do you live? — In Hai Phong.", ["Where"], "Hỏi nơi chốn → Where.", G10),
            fill("Is this phone ___? (của bạn)", ["yours"], "Đứng một mình → yours.", G11),
            mc("We don't have ___ milk.", ["any", "some", "a"], 0, "Câu phủ định → any.", G12),
            fill("I'd like ___ (book) a room for two nights.", ["to book"], "would like + to + V.", G13),
            fill("___ (not / forget) your passport!", ["Don't forget", "Do not forget"], "Don't + V.", G14),
            error_correction("She don't like coffee.", 1, ["doesn't"], "She → doesn't.", G3),
            error_correction("I buyed a new phone yesterday.", 1, ["bought"], "buy → bought.", G8),
            translate("Bạn có muốn uống cà phê không?", ["Would you like a coffee?", "Would you like some coffee?", "Would you like to drink coffee?", "Would you like a cup of coffee?"], "Lời mời → Would you like…?", G13),
            dictation(k + "1", "I'm going to visit my parents next weekend.", ""),
            numbers(k + "2", "The train leaves at seven fifteen.", "Tàu chạy lúc mấy giờ?", "TIME", ["7:15", "19:15"], "seven fifteen = 7:15."),
            intonation(k + "1", "Are you ready?", True, "Câu hỏi Yes/No → lên giọng."),
        ],
    }],
})

# AI role-play (Tasks 67-70, D10): one scenario per situation lesson.
ROLE_PLAYS = {
    "a1-w8-l1-birthday-party": "a1-w8-birthday-party",
    "a1-w8-l2-tet-holiday": "a1-w8-tet-holiday",
    "a1-w8-l3-plans-for-next-month": "a1-w8-plans-for-next-month",
    "a1-w8-l4-writing-a-postcard": "a1-w8-writing-a-postcard",
    "a1-w8-l5-shopping-online": "a1-w8-shopping-online",
    "a1-w8-l6-a-job-fair": "a1-w8-a-job-fair",
    "a1-w8-l7-helping-a-tourist": "a1-w8-helping-a-tourist",
    "a1-w8-l8-a-busy-day-at-work": "a1-w8-a-busy-day-at-work",
    "a1-w8-l9-then-and-now": "a1-w8-then-and-now",
}

finish(lessons, {
    "slug": "a1-week-8", "title": "Week 8 · Real Life Review", "track": "CORE", "orderIndex": 8,
    "description": "Tuần tổng ôn A1: tiệc sinh nhật, Tết, kế hoạch, bưu thiếp, mua hàng online, hội chợ việc làm, giúp khách du lịch, ngày bận rộn và bản thân ngày ấy – bây giờ. Ôn tất cả 14 chủ điểm ngữ pháp.",
    "icon": "trophy", "emoji": "🏆", "color": "violet",
}, ROLE_PLAYS)
