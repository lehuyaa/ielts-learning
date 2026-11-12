"""Authoring source for A2 Week 4 · Review 1 (Task D17).

Review week: G15-G18 mixed in longer texts (past continuous, used to, present
perfect with ever / already / yet, present perfect or past simple with for /
since). Sounds: /ɔː/–/ɑː/ · -ed endings in fast speech · review of weak forms,
contractions and linking. The checkpoint is the mid-A2 test: 20 items drawn
from weeks 1-4 (spec §2.4). Helpers: content/a1/lesson_kit.py (level A2).

Usage (from content/a2):
    python3 build_week4.py [--vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json]
Outputs: week-4.json, audio_manifest_week-4.tsv
"""
import os
import sys

sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: E402,F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week  # noqa: E402

start_week(
    4,
    dialogue_voices={"l1": "MF", "l2": "FM", "l3": "FM", "l4": "MF", "l5": "FM",
                     "l6": "FM", "l7": "FM", "l8": "MF", "l9": "FF"},
    reading_genres={"l1": "NOTICE", "l2": "RULES", "l3": "ARTICLE", "l4": "EMAIL", "l5": "AD",
                    "l6": "RULES", "l7": "MESSAGE", "l8": "SCHEDULE", "l9": "ARTICLE"},
    level="A2",
)

G8 = "grammar:g8-past-simple"
G15 = "grammar:g15-past-continuous"
G16 = "grammar:g16-used-to"
G17 = "grammar:g17-present-perfect"
G18 = "grammar:g18-perfect-vs-past"
ED = "sound:ending-ed"
STRESS = "stress"
LESSON_MINUTES = 75
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


def a2_lesson(slug, title, description, activities):
    return {"slug": slug, "title": title, "description": description,
            "estimatedMinutes": LESSON_MINUTES, "activities": activities}


# L1 Reporting a stolen phone ---------------------------------------------------------------
k = lesson("l1")
lessons.append(a2_lesson(
    "a2-w4-l1-reporting-a-stolen-phone", "Reporting a stolen phone",
    "Trình báo mất điện thoại: đang làm gì thì bị lấy, điện thoại trông thế nào, đã làm gì từ lúc đó. Ôn G15 (was ...ing when) và G17 (have already…).",
    [
        pronunciation("/ɔː/ và /ɑː/", "/ɔː/: môi tròn, hơi đưa ra (caught, talk, saw); /ɑː/: miệng mở rộng, môi không tròn (cot, stop, hot). "
                      "caught ≠ cot, stalk ≠ stock. Nhiều động từ quá khứ có /ɔː/: bought, thought, caught, brought.", ["ɔː", "ɑː"], [
            minimal_pair(k + "1", [("caught", "/kɔːt/"), ("cot", "/kɑːt/")], 0, "'caught' có /ɔː/ tròn môi.", "sound:ɔː"),
            minimal_pair(k + "2", [("dawn", "/dɔːn/"), ("Don", "/dɑːn/")], 1, "'Don' có /ɑː/ mở rộng.", "sound:ɑː"),
            minimal_pair(k + "3", [("stalk", "/stɔːk/"), ("stock", "/stɑːk/")], 0, "'stalk' có /ɔː/.", "sound:ɔː"),
            ipa_to_word("/bɔːt/", ["bought", "bot", "boat"], 0, "bought /bɔːt/: quá khứ có /ɔː/ tròn môi.", "sound:ɔː"),
        ]),
        vocabulary("Báo mất điện thoại", ["a2-stolen", "a2-thief", "a2-police-station", "a2-statement", "a2-steal", "a2-in-a-hurry",
                                          "a2-notice", "a2-wallet", "a2-lock", "a2-screen", "a2-crowded", "a2-by-mistake"], [
            mc("\"The police took my statement\" nghĩa là gì?", ["Công an đã lấy lời khai của tôi.", "Công an lấy điện thoại của tôi.", "Công an đưa tôi về nhà."], 0, "statement = lời khai.", "vocab:crime"),
            mc("\"A crowded bus\" là xe buýt thế nào?", ["đông người", "vắng người", "bị hỏng"], 0, "crowded = đông đúc.", "vocab:crime"),
            mc("Quá khứ của 'steal'?", ["stole", "stealed", "stolen"], 0, "steal → stole → stolen.", G16),
            mc("\"I didn't notice\" nghĩa là gì?", ["Tôi không để ý.", "Tôi không biết.", "Tôi không ghi chép."], 0, "notice = để ý thấy.", "vocab:crime"),
        ]),
        grammar("Ôn: đang làm gì khi bị mất; đã làm gì từ đó",
                "Kể lúc mất: I was getting off the bus when someone took it (G15). "
                "Đã làm gì đến giờ: I've already blocked my SIM, but I haven't called the bank yet (G17). "
                "Thời điểm cụ thể: It happened at about six (G8).",
                "g15-past-continuous", [
            fill("I ___ (stand) on the bus when somebody took my phone.", ["was standing"], "Bối cảnh → was standing.", G15),
            fill("I ___ already ___ my SIM card. (block)", ["have blocked"], "already → have … blocked.", G17),
            mc("It ___ at about six o'clock yesterday evening.", ["happened", "has happened", "was happening"], 0, "Thời điểm cụ thể → happened.", G18),
            mc("I ___ the bank yet.", ["haven't called", "didn't call", "don't call"], 0, "yet → haven't called.", G17),
            error_correction("While I was look at the map, a man grabbed my bag.", 3, ["looking"], "was + V-ing: looking.", G15),
            error_correction("Somebody has stole my phone.", 2, ["stolen"], "has + V3: stolen.", G17),
            translate("Tôi đang xuống xe buýt thì bị lấy mất điện thoại.", ["I was getting off the bus when someone took my phone.", "I was getting off the bus when somebody stole my phone.", "Someone took my phone when I was getting off the bus."], "was getting off + when + took.", G15),
        ]),
        listening(k, "Ở đồn công an", [
            ("A", "Good afternoon. What's the problem?"),
            ("B", "Someone stole my phone about an hour ago."),
            ("A", "I'm sorry to hear that. Where did it happen?"),
            ("B", "On the number 32 bus. It was very crowded. I was standing near the door, and I was looking at my map."),
            ("A", "Then what happened?"),
            ("B", "The bus stopped, and a young man pushed past me. When I looked down, my phone wasn't in my hand anymore."),
            ("A", "Did you see his face?"),
            ("B", "Not really. He was wearing a black cap and a grey jacket. He got off very quickly."),
            ("A", "Can you describe the phone?"),
            ("B", "It's a white iPhone with a green case. There's a crack in the top corner of the screen."),
            ("A", "Do you know the serial number?"),
            ("B", "No, I don't. But the box is at home, and I think the number is on it. I can bring it tomorrow."),
            ("A", "Good. Have you blocked your SIM card yet?"),
            ("B", "Yes, I've already called the phone company. And I've changed my email password."),
            ("A", "Well done. Have you called your bank?"),
            ("B", "Not yet. I'll do it now. Thank you."),
        ], [
            mc("Điện thoại bị lấy ở đâu?", ["on the number 32 bus", "at the bus stop", "in a café"], 0, "\"On the number 32 bus.\"", "listening"),
            mc("Lúc đó chị ấy đang làm gì?", ["standing near the door and looking at a map", "sitting and sleeping", "getting on the bus"], 0, "\"I was standing near the door, and I was looking at my map.\"", "listening"),
            mc("Điện thoại trông thế nào?", ["white with a green case and a cracked screen", "black with a grey case", "green with a white case"], 0, "\"a white iPhone with a green case… a crack…\"", "listening"),
            true_false("She has already called her bank.", False, "\"Have you called your bank?\" — \"Not yet.\"", "listening"),
            mc("Suy luận: làm sao chị ấy có số serial?", ["It's on the phone box at home.", "The phone company will send it.", "She remembers it."], 0,
               "Suy luận: \"the box is at home, and I think the number is on it\".", "listening"),
            connected_dictation(k + "1", "I've already called the phone company.", "/aɪvɔːlˈredi kɔːld ðə foʊn ˈkʌmpəni/", "contract", "I've already → /aɪvɔːlˈredi/; called /kɔːld/ có /ɔː/."),
        ]),
        reading("Thông báo: cẩn thận móc túi", "Warning: pickpockets on city buses. In the last two months, police have received more than 120 "
                "reports of stolen phones and wallets on buses 32, 09 and 18. Most thefts have happened between 5 p.m. and 7 p.m., when the buses "
                "are crowded. In many cases, the victim was standing near the door and was using their phone. The thief usually pushes past "
                "at a stop and gets off quickly. Police have already caught four people, but they believe others are still working on these "
                "routes. How to protect yourself: keep your phone in a front pocket or a closed bag; don't use your phone near the door; "
                "be careful when someone pushes you. If your phone has been stolen: block your SIM card at once, change your passwords, "
                "call your bank, and report the theft at the nearest police station. Bring the phone's box or receipt if you can.", [
            numbers(k + "2", "Police have received more than one hundred and twenty reports.", "Công an đã nhận hơn bao nhiêu tin báo?", "NUMBER", ["120"], "more than 120."),
            mc("Phần lớn các vụ xảy ra khi nào?", ["between 5 p.m. and 7 p.m.", "in the morning", "late at night"], 0, "\"between 5 p.m. and 7 p.m.\"", "reading"),
            mc("Nạn nhân thường đang làm gì?", ["standing near the door and using their phone", "sleeping on the bus", "buying a ticket"], 0, "Theo thông báo.", "reading"),
            true_false("Police have caught all the thieves.", False, "\"they believe others are still working on these routes\"", "reading"),
            mc("Việc đầu tiên nên làm khi mất điện thoại?", ["block your SIM card", "buy a new phone", "go home"], 0, "\"block your SIM card at once\"", "reading"),
        ]),
        speaking(["Someone stole my phone on the bus.", "I was standing near the door when it happened.", "I've already blocked my SIM card."]),
    ]))

# L2 An insurance claim ------------------------------------------------------------------------
k = lesson("l2")
lessons.append(a2_lesson(
    "a2-w4-l2-an-insurance-claim", "An insurance claim",
    "Gọi công ty bảo hiểm sau chuyến đi: chuyện gì đã xảy ra, đồ gì bị hỏng, đã mua khi nào, thiếu giấy tờ thì làm sao. Ôn G15, G18.",
    [
        pronunciation("Đuôi -ed khi nói nhanh", "Đuôi -ed: /t/ sau âm vô thanh (dropped /drɑːpt/), /d/ sau âm hữu thanh (damaged /ˈdæmɪdʒd/), "
                      "/ɪd/ sau t, d (repaired /rɪˈperd/ nhưng reported /rɪˈpɔːrtɪd/). Khi nói nhanh, /t/ /d/ nối sang từ sau: dropped it → /drɑːp tɪt/.", ["linking"], [
            ending(k + "1", "dropped", "/t/", "Sau /p/ vô thanh → /t/.", ED),
            ending(k + "2", "damaged", "/d/", "Sau /dʒ/ hữu thanh → /d/.", ED),
            ending(k + "3", "reported", "/ɪd/", "Sau /t/ → /ɪd/.", ED),
            connected_dictation(k + "1", "I dropped it on the floor.", "/aɪ ˈdrɑːp tɪ tɑːn ðə flɔːr/", "linking", "dropped it on → /t/ nối sang 'it', 'it' nối sang 'on'."),
        ]),
        vocabulary("Bảo hiểm", ["a2-insurance", "a2-claim", "a2-damage", "a2-cover", "a2-receipt", "a2-proof",
                                "a2-policy", "a2-refund", "a2-amount", "a2-pay-back", "a2-faulty", "a2-repair"], [
            mc("\"Make a claim\" nghĩa là gì?", ["làm hồ sơ yêu cầu bồi thường", "mua bảo hiểm", "khiếu nại khách sạn"], 0, "claim = yêu cầu bồi thường.", "vocab:insurance"),
            mc("\"Does the insurance cover it?\" nghĩa là gì?", ["Bảo hiểm có chi trả cho việc này không?", "Bảo hiểm có che nó không?", "Bảo hiểm có đắt không?"], 0, "cover = chi trả.", "vocab:insurance"),
            mc("\"Proof\" là gì?", ["bằng chứng", "hóa đơn", "hợp đồng"], 0, "proof = thứ chứng minh điều gì đó là thật.", "vocab:insurance"),
            mc("\"Policy number\" là gì?", ["số hợp đồng bảo hiểm", "số điện thoại", "mã giảm giá"], 0, "policy = hợp đồng bảo hiểm.", "vocab:insurance"),
        ]),
        grammar("Ôn: chuyện xảy ra và tình trạng hiện tại",
                "Chuyện xảy ra (G15 + G8): I was taking a photo when I dropped my camera. Mua khi nào (G18): I bought it in 2022. "
                "Tình trạng bây giờ (G17): It hasn't worked since then. I've lost the receipt.",
                "g18-perfect-vs-past", [
            fill("I ___ (take) a photo on the boat when I dropped the camera.", ["was taking"], "Bối cảnh → was taking.", G15),
            fill("I ___ (buy) it in Singapore in 2022.", ["bought"], "in 2022 → bought.", G18),
            mc("It ___ since then.", ["hasn't worked", "didn't work", "doesn't work"], 0, "since then → hasn't worked.", G18),
            mc("I ___ the receipt, but I have a bank statement.", ["'ve lost", "lose", "was losing"], 0, "Kết quả hiện tại → I've lost.", G17),
            error_correction("The screen was break when I picked it up.", 3, ["broken"], "was + broken (bị vỡ).", G15),
            reorder("How long have you had the camera?", "How long + have you had…?", G18),
            translate("Tôi làm mất hóa đơn rồi.", ["I've lost the receipt.", "I have lost the receipt."], "have lost.", G17),
        ]),
        listening(k, "Gọi công ty bảo hiểm", [
            ("A", "Hello, SafeTravel Insurance. Do you want to make a claim?"),
            ("B", "Yes, please. My camera was damaged on a trip to Ha Long last week."),
            ("A", "I'm sorry. Can I have your policy number?"),
            ("B", "It's ST 5508 213."),
            ("A", "Thank you. What happened exactly?"),
            ("B", "I was taking photos on the boat when a big wave hit us. I fell, and the camera dropped on the floor."),
            ("A", "Was anyone hurt?"),
            ("B", "No, luckily. But the lens is broken, and the camera hasn't turned on since then."),
            ("A", "When did you buy the camera?"),
            ("B", "In 2022, in Singapore. It cost about twenty million dong."),
            ("A", "Do you have the receipt?"),
            ("B", "That's the problem. I've lost it. I've looked everywhere."),
            ("A", "Did you pay by card?"),
            ("B", "Yes, I think so."),
            ("A", "Then a bank statement is enough proof. And we need a report from a repair shop."),
            ("B", "I've already taken it to a shop. They said the repair costs more than a new lens."),
            ("A", "OK. Send us the shop's report and the bank statement, and we'll check your claim within ten days."),
        ], [
            mc("Máy ảnh bị hỏng khi nào?", ["on a trip to Ha Long last week", "at the airport", "last year in Singapore"], 0, "\"on a trip to Ha Long last week\"", "listening"),
            mc("Chuyện gì đã xảy ra?", ["A wave hit the boat and he fell.", "Someone stole it.", "It fell into the water."], 0, "\"a big wave hit us. I fell…\"", "listening"),
            true_false("The camera has worked since the accident.", False, "\"the camera hasn't turned on since then\"", "listening"),
            mc("Thay cho hóa đơn, anh ấy có thể gửi gì?", ["a bank statement", "a photo of the camera", "his passport"], 0, "\"a bank statement is enough proof\"", "listening"),
            mc("Suy luận: tiệm sửa nói gì có nghĩa là gì?", ["Repairing it isn't worth the money.", "It's cheap to repair.", "They can't open it."], 0,
               "Suy luận: \"the repair costs more than a new lens\".", "listening"),
            numbers(k + "1", "We'll check your claim within ten days.", "Công ty kiểm tra hồ sơ trong bao nhiêu ngày?", "NUMBER", ["10"], "within ten days."),
        ]),
        reading("Điều khoản bảo hiểm du lịch", "SafeTravel Insurance: what we cover. Lost or damaged items: we pay for items that were lost, stolen "
                "or damaged during your trip, up to 30 million dong in total and 10 million for one item. You must report a theft to the police "
                "within 24 hours and send us the police report. For damaged items, send a report from a repair shop. Proof: send the receipt. "
                "If you have lost it, a bank statement or a photo of the item with its box is enough. We do not pay for: items you left "
                "somewhere and forgot, damage from normal use, or cash. Medical costs: we cover doctor and hospital costs up to 500 million "
                "dong. Keep all receipts. How to claim: fill in the online form within 30 days of your return. We will reply within 10 working days. "
                "If we have accepted your claim, we will pay into your bank account within one week.", [
            numbers(k + "2", "Up to ten million for one item.", "Một món đồ được trả tối đa bao nhiêu?", "NUMBER", ["10000000", "10,000,000"], "10 million."),
            mc("Nếu bị trộm, phải báo công an trong bao lâu?", ["within 24 hours", "within 30 days", "within one week"], 0, "\"within 24 hours\"", "reading"),
            mc("Nếu mất hóa đơn thì sao?", ["a bank statement or a photo with the box is enough", "you can't claim", "pay a fee"], 0, "Theo điều khoản.", "reading"),
            true_false("The insurance pays for cash you lost.", False, "\"We do not pay for … cash.\"", "reading"),
            mc("Phải nộp hồ sơ trong bao lâu sau khi về?", ["30 days", "10 days", "one week"], 0, "\"within 30 days of your return\"", "reading"),
        ]),
        speaking(["I was taking photos when a wave hit the boat.", "The camera hasn't turned on since then.", "I've lost the receipt, but I have a bank statement."]),
    ]))

# L3 Telling a travel story at work --------------------------------------------------------------
k = lesson("l3")
lessons.append(a2_lesson(
    "a2-w4-l3-a-travel-story-at-work", "Telling a travel story at work",
    "Kể chuyến đi cuối tuần cho đồng nghiệp: hồi trước thế nào, chuyện gì xảy ra, giờ đã từng làm gì; khuyên đồng nghiệp sắp đi. Ôn G15-G17.",
    [
        pronunciation("Ôn: was / were yếu và nối âm khi kể chuyện", "Kể chuyện nhanh: We were driving up the hill → /wi wər ˈdraɪvɪŋ ʌp ðə hɪl/. "
                      "We used to go → /wi ˈjuːstə ɡoʊ/. Have you ever been → /həv jə ˈevər bɪn/.", ["weak", "linking"], [
            connected_dictation(k + "1", "We were driving up the hill when it started to rain.", "/wi wər ˈdraɪvɪ ŋʌp ðə hɪl wen ɪt ˈstɑːrtɪd tə reɪn/", "weak", "were → /wər/; driving up → nối /ŋ/ sang 'up'."),
            heard(k + "1", "Have you ever been to Mai Chau?", ["Have you ever been to Mai Chau?", "Have you been to Mai Chau?", "Did you ever go to Mai Chau?"], 0, "Have you ever → /həv jə ˈevər/.", "sound:weak"),
            heard(k + "2", "We used to go there every summer.", ["We used to go there every summer.", "We use to go there every summer.", "We used to go there in summer."], 0, "used to → /ˈjuːstə/.", "sound:weak"),
            minimal_pair(k + "1", [("walk", "/wɔːk/"), ("wok", "/wɑːk/")], 0, "'walk' có /ɔː/ (chữ l câm).", "sound:ɔː"),
        ]),
        vocabulary("Kể chuyện du lịch", ["a2-journey", "a2-explore", "a2-adventure", "a2-exhausted", "a2-amazing", "a2-memorable",
                                         "a2-at-first", "a2-in-the-end", "a2-suddenly", "a2-luckily", "a2-local", "a2-recommend"], [
            mc("\"We were exhausted\" nghĩa là gì?", ["Chúng tôi kiệt sức.", "Chúng tôi phấn khích.", "Chúng tôi bị lạc."], 0, "exhausted = rất mệt.", "vocab:story"),
            mc("Từ nào dùng để mở đầu chuyện bất ngờ?", ["Suddenly", "Finally", "Usually"], 0, "Suddenly, … = đột nhiên.", "vocab:story"),
            mc("\"I recommend the homestay\" nghĩa là gì?", ["Tôi gợi ý chỗ homestay đó.", "Tôi đã đặt homestay.", "Tôi không thích homestay."], 0, "recommend = khuyên, gợi ý.", "vocab:story"),
            mc("\"Local food\" là gì?", ["đồ ăn địa phương", "đồ ăn nhanh", "đồ ăn nước ngoài"], 0, "local = của nơi đó.", "vocab:story"),
        ]),
        grammar("Ôn tổng hợp G15-G17 trong một câu chuyện",
                "Mở đầu bằng kinh nghiệm (G17): Have you ever been to…? I've been there twice. Hồi trước (G16): We used to go every summer. "
                "Kể sự việc (G8 + G15): Last Saturday we were driving when the car broke down.",
                "g17-present-perfect", [
            fill("Have you ever ___ (stay) in a homestay?", ["stayed"], "Have + V3: stayed.", G17),
            fill("My family ___ ___ go to the beach every summer. (từng)", ["used to"], "used to.", G16),
            fill("We ___ (drive) up the mountain when the fog came.", ["were driving"], "Bối cảnh → were driving.", G15),
            mc("Last Saturday we ___ in Mai Chau.", ["arrived", "have arrived", "were arriving"], 0, "Last Saturday → arrived.", G8),
            mc("I ___ to Sa Pa in 2019.", ["went", "have been", "have gone"], 0, "Có năm 2019 → quá khứ đơn: went.", G18),
            error_correction("While we was walking, it started to rain.", 2, ["were"], "we → were.", G15),
            translate("Tôi đã đến đó hai lần.", ["I've been there twice.", "I have been there twice.", "I've been there two times."], "have been + twice.", G17),
        ]),
        listening(k, "Sáng thứ Hai ở văn phòng", [
            ("A", "You look tanned, Hanh! Where did you go at the weekend?"),
            ("B", "Mai Chau. Have you ever been there?"),
            ("A", "No, I haven't. But I'm going next month with my family. How was it?"),
            ("B", "Beautiful, but the first day was a bit of an adventure."),
            ("A", "Why? What happened?"),
            ("B", "We were driving over the mountain pass when a thick fog came down. We couldn't see anything."),
            ("A", "That sounds scary. What did you do?"),
            ("B", "We stopped at a small café and waited for an hour. The owner made us ginger tea."),
            ("A", "Nice. And after that?"),
            ("B", "The fog cleared, and we arrived at the homestay just before dark. The family cooked a huge dinner for us."),
            ("A", "Did you do any cycling? I've heard the bike rides are great."),
            ("B", "Yes, on Sunday we cycled through the rice fields for three hours. We were exhausted but happy."),
            ("A", "Any advice for my trip?"),
            ("B", "Leave Hanoi early in the morning. And don't drive over the pass in the late afternoon."),
            ("A", "Got it. Can you send me the homestay's number?"),
            ("B", "Sure. I'll send it now."),
        ], [
            mc("Hạnh đi đâu cuối tuần?", ["Mai Chau", "Sa Pa", "Ha Long"], 0, "\"Mai Chau.\"", "listening"),
            true_false("The man has been to Mai Chau before.", False, "\"No, I haven't.\"", "listening"),
            mc("Chuyện gì xảy ra trên đèo?", ["A thick fog came down.", "The car broke down.", "It started to snow."], 0, "\"a thick fog came down\"", "listening"),
            numbers(k + "1", "We cycled through the rice fields for three hours.", "Họ đạp xe bao lâu?", "NUMBER", ["3"], "three hours."),
            mc("Suy luận: vì sao Hạnh khuyên không qua đèo buổi chiều muộn?", ["Fog is more likely then.", "The road is closed.", "There is too much traffic."], 0,
               "Suy luận từ chuyện sương mù và lời khuyên đi sớm.", "listening"),
        ]),
        reading("Bài viết: chuyến đi đáng nhớ", "My weekend in Mai Chau. I have lived in Hanoi for ten years, but last weekend was my first trip to "
                "Mai Chau. When I was a child, my family used to spend every summer at the beach in Sam Son, so the mountains were new for me. "
                "We left Hanoi on Saturday at noon. That was our first mistake. We were driving over the Thung Khe pass at about four o'clock when "
                "a thick fog came down, and we had to stop. A kind woman at a roadside café gave us ginger tea while we were waiting. "
                "We finally arrived at our homestay at six. The house was on stilts, and the family had prepared chicken, bamboo shoots and sticky rice. "
                "On Sunday we rented bikes and explored the villages. I have travelled a lot in Vietnam, but this was one of my favourite trips. "
                "My advice: leave early, bring a jacket, and stay at least two nights.", [
            mc("Hạnh sống ở Hà Nội bao lâu?", ["ten years", "two years", "since childhood"], 0, "\"I have lived in Hanoi for ten years\"", "reading"),
            mc("Hồi nhỏ gia đình Hạnh thường đi đâu mùa hè?", ["the beach in Sam Son", "the mountains", "Mai Chau"], 0, "\"used to spend every summer at the beach in Sam Son\"", "reading"),
            mc("\"Sai lầm đầu tiên\" của họ là gì?", ["leaving Hanoi at noon", "staying in a homestay", "renting bikes"], 0, "\"We left Hanoi… at noon. That was our first mistake.\"", "reading"),
            true_false("They arrived at the homestay at four o'clock.", False, "Họ đến lúc sáu giờ.", "reading"),
            mc("Lời khuyên KHÔNG có trong bài?", ["book a hotel", "leave early", "bring a jacket"], 0, "Bài khuyên: leave early, bring a jacket, stay two nights.", "reading"),
        ]),
        speaking(["Have you ever been to Mai Chau?", "We were driving over the pass when the fog came down.", "My family used to go to the beach every summer."]),
    ]))

# L4 Customer service follow-up ---------------------------------------------------------------------
k = lesson("l4")
lessons.append(a2_lesson(
    "a2-w4-l4-customer-service-follow-up", "Customer service follow-up",
    "Gọi lại tổng đài lần hai: lần trước đã gọi khi nào, từ đó đến nay chuyện gì (chưa) xảy ra, đề nghị giảm giá. Ôn G17, G18.",
    [
        pronunciation("Ôn: rút gọn phủ định và nối âm khi phàn nàn", "Nobody has come → /ˈnoʊbɑːdi həz kʌm/. I haven't heard anything → /aɪ ˈhævən hɜːr də ˈniθɪŋ/. "
                      "Nhấn số ngày và từ phủ định để người nghe hiểu vấn đề.", ["contract", "linking"], [
            connected_dictation(k + "1", "I haven't heard anything since then.", "/aɪ ˈhævən hɜːr də ˈneniθɪŋ sɪns ðen/", "linking", "heard anything → /hɜːr də ˈneniθɪŋ/."),
            heard(k + "1", "Nobody has come yet.", ["Nobody has come yet.", "Nobody came yet.", "Nobody has come yesterday."], 0, "has đọc yếu /həz/.", "sound:weak"),
            heard(k + "2", "I called on the third.", ["I called on the third.", "I call on the third.", "I called on the first."], 0, "called on → /kɔːl dɑːn/; third /θɜːrd/.", "sound:linking"),
            ending(k + "1", "promised", "/t/", "Sau /s/ vô thanh → /t/: /ˈprɑːmɪst/.", ED),
        ]),
        vocabulary("Gọi lại tổng đài", ["a2-follow-up", "a2-complaint", "a2-customer-service", "a2-apologize", "a2-solution", "a2-hold-on",
                                        "a2-put-through", "a2-satisfied", "a2-connection", "a2-router", "a2-speed", "a2-discount"], [
            mc("\"I'm calling to follow up on my complaint\" nghĩa là gì?", ["Tôi gọi để hỏi lại về khiếu nại.", "Tôi gọi để khiếu nại mới.", "Tôi gọi để cảm ơn."], 0, "follow up = liên hệ tiếp.", "vocab:service"),
            mc("\"Are you satisfied with the solution?\" nghĩa là gì?", ["Bạn có hài lòng với giải pháp không?", "Bạn có hiểu giải pháp không?", "Bạn có muốn giải pháp khác không?"], 0, "satisfied = hài lòng.", "vocab:service"),
            mc("\"Router\" là gì?", ["bộ phát wifi", "dây sạc", "điện thoại bàn"], 0, "router = bộ phát mạng.", "vocab:service"),
            mc("\"The speed is very slow\" nói về gì?", ["tốc độ mạng", "tốc độ xe", "tốc độ nói"], 0, "speed = tốc độ.", "vocab:service"),
        ]),
        grammar("Ôn: lần trước và từ đó đến nay",
                "Lần trước (thời điểm cụ thể) → quá khứ đơn: I called you last Tuesday. You promised a technician on Friday. "
                "Từ đó đến nay → hiện tại hoàn thành: Nobody has come. I've waited for a week. I haven't had internet since Monday.",
                "g18-perfect-vs-past", [
            fill("I ___ (call) you last Tuesday about the same problem.", ["called"], "last Tuesday → called.", G18),
            fill("Since then, nobody ___ (contact) me.", ["has contacted"], "Since then → has contacted.", G18),
            mc("We ___ internet since Monday.", ["haven't had", "didn't have", "don't have"], 0, "since Monday → haven't had.", G18),
            mc("Your colleague ___ me a technician would come on Friday.", ["promised", "has promised", "promises"], 0, "Lời hứa lần trước → promised.", G18),
            error_correction("I have waited since a week.", 3, ["for"], "Khoảng → for.", G18),
            error_correction("The technician hasn't came yet.", 3, ["come"], "hasn't + V3: come.", G17),
            translate("Tôi đã gọi ba lần rồi.", ["I've called three times.", "I have called three times.", "I've already called three times."], "have called.", G17),
        ]),
        listening(k, "Gọi lại lần thứ hai", [
            ("A", "Thank you for calling NetFast. My name is Tuan. How can I help?"),
            ("B", "Hi, Tuan. I'm calling to follow up on a complaint. I called last Tuesday."),
            ("A", "Can I have your customer number?"),
            ("B", "It's 66 0791. The problem is our internet has been very slow for two weeks."),
            ("A", "I can see your first call. My colleague promised a technician on Friday."),
            ("B", "Yes, but nobody came. I stayed at home all morning and waited."),
            ("A", "I'm very sorry about that. Have you restarted the router?"),
            ("B", "Many times. I've also changed the cable. Nothing has worked."),
            ("A", "OK. I've just checked the system. There's a problem with the line in your street."),
            ("B", "So it isn't our router?"),
            ("A", "No. Our team is working on it. We think they'll fix it by Thursday."),
            ("B", "Thursday? I work from home. I've lost two days of work already."),
            ("A", "I understand. I can give you a free month of internet for the problem."),
            ("B", "That's fair. Can you send me a message when it's fixed?"),
            ("A", "Of course. Is there anything else I can help you with?"),
            ("B", "No, that's all. Thank you."),
        ], [
            mc("Chị ấy gọi lần đầu khi nào?", ["last Tuesday", "last Friday", "two weeks ago"], 0, "\"I called last Tuesday.\"", "listening"),
            mc("Mạng chậm bao lâu rồi?", ["two weeks", "two days", "since Friday"], 0, "\"for two weeks\"", "listening"),
            true_false("The technician came on Friday.", False, "\"nobody came\"", "listening"),
            mc("Nguyên nhân thật là gì?", ["a problem with the line in her street", "her old router", "a broken cable"], 0, "\"There's a problem with the line in your street.\"", "listening"),
            mc("Công ty đề nghị gì?", ["a free month of internet", "a new router", "a refund of two days"], 0, "\"a free month of internet\"", "listening"),
            mc("Suy luận: vì sao chị ấy rất cần mạng?", ["She works from home.", "Her children study online.", "She watches films."], 0, "Suy luận: \"I work from home.\"", "listening"),
        ]),
        reading("Email trả lời khách hàng", "Subject: Your complaint — slow internet (customer 66 0791). Dear Ms Ha, thank you for calling us again "
                "today, and I am very sorry that our technician did not come on Friday. I have checked what happened: the technician was sent "
                "to a different address because of a mistake in our system. We have corrected your address. Our engineers have found a "
                "problem with the cable in your street, which has affected twelve customers since the start of the month. They started the "
                "repair this morning, and we expect the service to return to normal by Thursday evening. As we agreed on the phone, we have "
                "added one free month to your account; you will see it on your next bill. If the speed has not improved by Friday, please "
                "reply to this email, and a manager will call you. Thank you for your patience. Kind regards, Nguyen Van Tuan, Customer Service", [
            mc("Vì sao thợ không đến hôm thứ Sáu?", ["He went to a different address.", "He was ill.", "It was raining."], 0, "\"sent to a different address because of a mistake\"", "reading"),
            numbers(k + "2", "It has affected twelve customers.", "Sự cố ảnh hưởng bao nhiêu khách hàng?", "NUMBER", ["12"], "twelve customers."),
            mc("Khi nào việc sửa bắt đầu?", ["this morning", "on Friday", "on Thursday"], 0, "\"They started the repair this morning\"", "reading"),
            true_false("The free month will appear on the next bill.", True, "\"you will see it on your next bill\"", "reading"),
            mc("Nếu đến thứ Sáu mạng vẫn chậm thì sao?", ["reply to the email and a manager will call", "call the technician", "buy a new router"], 0, "Theo email.", "reading"),
        ]),
        speaking(["I'm calling to follow up on my complaint.", "I called last Tuesday, but nobody has come.", "Our internet has been slow for two weeks."]),
    ]))

# L5 Applying for a course ---------------------------------------------------------------------------
k = lesson("l5")
lessons.append(a2_lesson(
    "a2-w4-l5-applying-for-a-course", "Applying for a course",
    "Đăng ký khóa học tiếng Anh: đã học bao lâu, hồi trước học thế nào, lớp tối đã đầy thì chọn gì. Ôn G16, G18.",
    [
        pronunciation("/ɔː/–/ɑː/ trong từ thường gặp", "/ɔː/: course, talk, all, bought, small; /ɑː/: model, problem, college, job. "
                      "Nói rõ để tránh nhầm: a long course ≠ a long cost.", ["ɔː", "ɑː"], [
            minimal_pair(k + "1", [("course", "/kɔːrs/"), ("cost", "/kɑːst/")], 0, "course có /ɔːr/.", "sound:ɔː"),
            minimal_pair(k + "2", [("naughty", "/ˈnɔːti/"), ("knotty", "/ˈnɑːti/")], 0, "naughty /ˈnɔːti/: /ɔː/ tròn môi.", "sound:ɔː"),
            word_to_ipa(k + "1", "college", ["/ˈkɑːlɪdʒ/", "/ˈkɔːlɪdʒ/", "/kəˈliːdʒ/"], 0, "college /ˈkɑːlɪdʒ/: /ɑː/ mở rộng.", "sound:ɑː"),
            stress(k + "1", "intermediate", ["in", "ter", "me", "di", "ate"], 2, "in-ter-ME-di-ate: nhấn âm thứ ba.", STRESS),
        ]),
        vocabulary("Đăng ký khóa học", ["a2-register", "a2-enroll", "a2-beginner", "a2-level", "a2-tuition-fee", "a2-online-course",
                                        "a2-attend", "a2-revise", "a2-certificate-of-completion", "a2-fully-booked", "a2-available", "a2-in-advance"], [
            mc("\"Register\" nghĩa là gì?", ["đăng ký", "ôn tập", "tham dự"], 0, "register = ghi tên vào danh sách.", "vocab:course"),
            mc("\"The evening class is fully booked\" nghĩa là gì?", ["Lớp tối đã kín chỗ.", "Lớp tối rất vui.", "Lớp tối đã hủy."], 0, "fully booked = hết chỗ.", "vocab:course"),
            mc("\"Tuition fee\" là gì?", ["học phí", "phí thi", "phí đăng ký xe"], 0, "tuition fee = học phí.", "vocab:course"),
            mc("\"What level is your English?\" hỏi gì?", ["trình độ tiếng Anh", "điểm thi", "lớp học"], 0, "level = trình độ.", "vocab:course"),
        ]),
        grammar("Ôn: hồi trước học, đã học bao lâu",
                "Hồi trước (G16): I used to study English at school, but I didn't use to speak it. "
                "Đã học bao lâu (G18): I've studied English for two years / since 2022. Một khóa cụ thể đã xong: I took an online course last year.",
                "g16-used-to", [
            fill("I ___ ___ study grammar at school, but we never spoke. (từng)", ["used to"], "used to.", G16),
            fill("I've studied English ___ two years.", ["for"], "Khoảng → for.", G18),
            mc("I ___ an online course last year.", ["took", "have taken", "take"], 0, "last year → took.", G18),
            mc("Did you ___ to have English lessons at primary school?", ["use", "used", "using"], 0, "Did … use to.", G16),
            error_correction("I have studied here since three months.", 4, ["for"], "Khoảng → for.", G18),
            reorder("How long have you studied English?", "How long + have you + V3?", G18),
            translate("Tôi học tiếng Anh từ năm 2022.", ["I've studied English since 2022.", "I have studied English since 2022.", "I've been studying English since 2022."], "have studied + since.", G18),
        ]),
        listening(k, "Ở trung tâm tiếng Anh", [
            ("A", "Hello! Welcome to Bright English. How can I help you?"),
            ("B", "Hi. I'd like to register for a speaking course."),
            ("A", "Great. Have you studied English before?"),
            ("B", "Yes. I used to study it at school, but we only did grammar. I've studied online for about a year."),
            ("A", "OK. Have you ever taken a level test?"),
            ("B", "No, I haven't."),
            ("A", "You can do one here. It takes twenty minutes. Which class are you interested in?"),
            ("B", "The intermediate speaking class on Monday and Wednesday evenings."),
            ("A", "I'm sorry, that class is fully booked. It's very popular."),
            ("B", "Oh no. I work until six, so I can't come in the daytime."),
            ("A", "There's a Saturday morning class. Or there's a new evening class that starts next month."),
            ("B", "When exactly does the new class start?"),
            ("A", "On the fifth of next month. It's on Tuesday and Thursday evenings."),
            ("B", "That's perfect. How much is the tuition fee?"),
            ("A", "Four million dong for ten weeks. If you register before Friday, there's a ten percent discount."),
            ("B", "Then I'll do the test now and register today."),
        ], [
            mc("Hồi đi học, anh ấy học tiếng Anh thế nào?", ["only grammar", "only speaking", "with a native teacher"], 0, "\"we only did grammar\"", "listening"),
            mc("Anh ấy học online bao lâu?", ["about a year", "two years", "a month"], 0, "\"I've studied online for about a year.\"", "listening"),
            true_false("The Monday and Wednesday class has places available.", False, "\"that class is fully booked\"", "listening"),
            mc("Anh ấy chọn lớp nào?", ["the new Tuesday and Thursday evening class", "the Saturday morning class", "the daytime class"], 0, "\"That's perfect.\"", "listening"),
            numbers(k + "1", "Four million dong for ten weeks.", "Học phí bao nhiêu?", "NUMBER", ["4000000", "4,000,000"], "four million."),
            mc("Suy luận: vì sao anh ấy đăng ký ngay hôm nay?", ["To get the discount before Friday.", "The class starts tomorrow.", "The test is free today only."], 0, "Suy luận: giảm 10% nếu đăng ký trước thứ Sáu.", "listening"),
        ]),
        reading("Quảng cáo khóa học", "Bright English — Speak with Confidence (A2-B1). Have you studied English for years but still feel nervous "
                "when you speak? Did you use to learn only grammar at school? This course is for you. In ten weeks you will practise real "
                "conversations: at work, on the phone, at the doctor's and when you travel. Classes have a maximum of twelve students, so you "
                "speak a lot in every lesson. All our teachers have taught adults for at least three years. Since we opened in 2018, more than "
                "5,000 students have taken our courses. Timetable: Monday and Wednesday 6:30-8:30 p.m. (full), Tuesday and Thursday 6:30-8:30 p.m. "
                "(new class from the 5th), Saturday 8:30-11:30 a.m. Fee: 4,000,000 dong, including books. Register before Friday and get 10% off. "
                "Free level test: 20 minutes, no appointment needed. Students who attend 80% of lessons get a certificate of completion.", [
            mc("Mỗi lớp tối đa bao nhiêu học viên?", ["twelve", "twenty", "ten"], 0, "\"a maximum of twelve students\"", "reading"),
            mc("Giáo viên có kinh nghiệm thế nào?", ["at least three years teaching adults", "they are all native speakers", "ten years"], 0, "Theo quảng cáo.", "reading"),
            numbers(k + "2", "More than five thousand students have taken our courses.", "Hơn bao nhiêu học viên đã học?", "NUMBER", ["5000", "5,000"], "5,000."),
            true_false("Books are included in the fee.", True, "\"including books\"", "reading"),
            mc("Làm sao để nhận chứng chỉ?", ["attend 80% of lessons", "pass a final exam", "pay an extra fee"], 0, "Theo quảng cáo.", "reading"),
        ]),
        speaking(["I'd like to register for a speaking course.", "I used to study only grammar at school.", "I've studied online for about a year."]),
    ]))

# L6 Medical history at the doctor's -------------------------------------------------------------------
k = lesson("l6")
lessons.append(a2_lesson(
    "a2-w4-l6-medical-history", "Medical history at the doctor's",
    "Khai tiền sử bệnh ở phòng khám mới: từng bị bệnh gì, dị ứng gì, đã từng phẫu thuật chưa, đang uống thuốc gì. Ôn G16, G17, G18.",
    [
        pronunciation("Ôn: have / has yếu trong câu hỏi của bác sĩ", "Have you ever had…? → /həv jə ˈevər hæd/. Has anyone in your family had…? → /həz/. "
                      "Câu trả lời ngắn đọc mạnh: Yes, I have. / No, I haven't.", ["weak", "h-drop"], [
            connected_dictation(k + "1", "Have you ever had an operation?", "/həv jə ˈevər hæ də nɑːpəˈreɪʃən/", "h-drop", "Have yếu /həv/; had an operation → nối liền."),
            heard(k + "1", "I've had asthma since I was a child.", ["I've had asthma since I was a child.", "I had asthma when I was a child.", "I have asthma since I was a child."], 0, "I've had → /aɪv hæd/.", "sound:contract"),
            mc("Câu trả lời ngắn đúng cho \"Have you ever broken a bone?\"", ["Yes, I have.", "Yes, I did.", "Yes, I broke."], 0, "Have…? → Yes, I have.", G17),
            stress(k + "1", "allergic", ["al", "ler", "gic"], 1, "al-LER-gic: nhấn âm giữa (khác AL-ler-gy).", STRESS),
        ]),
        vocabulary("Tiền sử bệnh", ["a2-allergy", "a2-allergic", "a2-check-up", "a2-blood-pressure", "a2-prescription", "a2-tablet",
                                    "a2-side-effect", "a2-injury", "a2-x-ray", "a2-recover", "a2-symptom", "a2-patient"], [
            mc("\"Are you allergic to any medicine?\" hỏi gì?", ["Bạn có dị ứng thuốc nào không?", "Bạn có uống thuốc không?", "Bạn có thích thuốc nào không?"], 0, "allergic to = dị ứng với.", "vocab:health"),
            mc("\"Side effect\" là gì?", ["tác dụng phụ", "tác dụng chính", "liều lượng"], 0, "side effect = tác dụng không mong muốn.", "vocab:health"),
            mc("\"Blood pressure\" là gì?", ["huyết áp", "xét nghiệm máu", "nhóm máu"], 0, "blood pressure = huyết áp.", "vocab:health"),
            mc("\"It took two weeks to recover\" nghĩa là gì?", ["Mất hai tuần để hồi phục.", "Mất hai tuần để khám.", "Hai tuần sau thì bị ốm."], 0, "recover = hồi phục.", "vocab:health"),
        ]),
        grammar("Ôn: tiền sử bệnh",
                "Đã từng (G17): Have you ever had an operation? I've never broken a bone. Vẫn còn đến nay (G18): I've had asthma since I was ten. "
                "Một lần cụ thể (G8): I had my appendix out in 2015. Hồi trước (G16): I used to smoke, but I stopped five years ago.",
                "g18-perfect-vs-past", [
            fill("Have you ever ___ (have) an operation?", ["had"], "have → had.", G17),
            fill("I ___ (have) asthma since I was ten.", ["have had", "'ve had"], "Vẫn còn đến nay → have had.", G18),
            mc("I ___ my leg in a motorbike accident in 2018.", ["broke", "have broken", "was breaking"], 0, "in 2018 → broke.", G18),
            fill("I ___ ___ smoke, but I stopped five years ago. (từng)", ["used to"], "used to.", G16),
            mc("I ___ allergic to penicillin since I was a child.", ["'ve been", "am", "was"], 0, "since … (đến nay) → I've been.", G18),
            reorder("Has anyone in your family had heart problems?", "Has + anyone + V3…?", G17),
            translate("Tôi chưa bao giờ bị gãy xương.", ["I've never broken a bone.", "I have never broken a bone.", "I have never broken any bones."], "have never + broken.", G17),
        ]),
        listening(k, "Khai bệnh ở phòng khám mới", [
            ("A", "Hello. Have you ever been to this clinic before?"),
            ("B", "No, this is my first time. I've just moved to this area."),
            ("A", "OK. I need to ask some questions about your health history. Do you have any allergies?"),
            ("B", "Yes, I'm allergic to penicillin. I've been allergic to it since I was a child."),
            ("A", "Thank you. That's very important. Have you ever had an operation?"),
            ("B", "Yes, once. I had my appendix out in 2015."),
            ("A", "Any other serious illnesses?"),
            ("B", "I had dengue fever three years ago. I was in hospital for a week."),
            ("A", "Do you take any medicine regularly?"),
            ("B", "Yes, a small white tablet for my blood pressure. I can't remember the name, sorry."),
            ("A", "That's OK. Can you bring the box next time? How long have you taken it?"),
            ("B", "For about two years. My old doctor gave me the prescription."),
            ("A", "Do you smoke or drink alcohol?"),
            ("B", "I used to smoke, but I stopped five years ago. I drink a little beer at weekends."),
            ("A", "Good. Now, what's the problem today?"),
        ], [
            mc("Chị ấy dị ứng với gì?", ["penicillin", "seafood", "aspirin"], 0, "\"I'm allergic to penicillin.\"", "listening"),
            numbers(k + "1", "I had my appendix out in 2015.", "Chị ấy mổ ruột thừa năm nào?", "NUMBER", ["2015"], "in 2015."),
            mc("Ba năm trước chị ấy bị gì?", ["dengue fever", "a broken leg", "asthma"], 0, "\"I had dengue fever three years ago.\"", "listening"),
            true_false("She still smokes.", False, "\"I used to smoke, but I stopped five years ago.\"", "listening"),
            mc("Suy luận: vì sao bác sĩ muốn chị mang hộp thuốc?", ["To know the name of the medicine.", "To give her a new box.", "To check the price."], 0,
               "Suy luận: \"I can't remember the name\".", "listening"),
            numbers(k + "2", "For about two years.", "Chị uống thuốc huyết áp bao lâu rồi?", "NUMBER", ["2"], "two years."),
        ]),
        reading("Phiếu khai bệnh", "New patient form — Green Cross Clinic. Please answer all questions. Your answers are private. "
                "1. Have you ever had any of these: asthma, diabetes, heart problems, high blood pressure? If yes, since when? "
                "2. Have you ever had an operation? Write the year and the reason. 3. Are you allergic to any medicine or food? "
                "Allergies can be dangerous, so please write all of them, even small ones. 4. What medicine do you take now? "
                "Bring the boxes or prescriptions if you can't remember the names. 5. Do you smoke? If you used to smoke, when did you stop? "
                "6. Has anyone in your close family (parents, brothers, sisters) had cancer, diabetes or heart problems? "
                "7. When was your last check-up? Please give this form to the nurse at the reception desk. If you need help with the form, "
                "ask any member of staff. We also have the form in Vietnamese, Korean and Japanese.", [
            mc("Câu 3 hỏi về gì?", ["allergies", "operations", "family illnesses"], 0, "\"Are you allergic to any medicine or food?\"", "reading"),
            mc("Nếu không nhớ tên thuốc thì làm gì?", ["bring the boxes or prescriptions", "ask the pharmacy", "leave it empty"], 0, "Câu 4.", "reading"),
            true_false("You only need to write serious allergies.", False, "\"please write all of them, even small ones\"", "reading"),
            mc("Câu 6 hỏi về ai?", ["your close family", "your friends", "your children only"], 0, "\"anyone in your close family\"", "reading"),
            mc("Phiếu có những ngôn ngữ nào khác?", ["Vietnamese, Korean and Japanese", "Chinese and French", "only English"], 0, "Theo phiếu.", "reading"),
        ]),
        speaking(["I've been allergic to penicillin since I was a child.", "I had my appendix out in 2015.", "I used to smoke, but I stopped five years ago."]),
    ]))

# L7 A school reunion --------------------------------------------------------------------------------
k = lesson("l7")
lessons.append(a2_lesson(
    "a2-w4-l7-a-school-reunion", "A school reunion",
    "Họp lớp gặp cô giáo cũ: hồi đi học thường làm gì, sau khi ra trường đã làm gì, từ đó đến nay thế nào. Ôn G16, G18.",
    [
        pronunciation("Ôn: used to và nối âm khi hồi tưởng", "used to → /ˈjuːstə/; since I left → /sɪn saɪ left/; I've worked as → /aɪv wɜːrk təz/.", ["weak", "linking"], [
            connected_dictation(k + "1", "I've worked as a nurse since I left school.", "/aɪv wɜːrk təz ə nɜːrs sɪn saɪ left skuːl/", "linking", "worked as a → nối; since I → /sɪn saɪ/."),
            heard(k + "1", "You used to sit at the back.", ["You used to sit at the back.", "You use to sit at the back.", "You used to sit in the back."], 0, "used to → /ˈjuːstə/; sit at → /sɪ tæt/.", "sound:weak"),
            minimal_pair(k + "1", [("taught", "/tɔːt/"), ("tot", "/tɑːt/")], 0, "taught /tɔːt/ có /ɔː/.", "sound:ɔː"),
            ending(k + "1", "graduated", "/ɪd/", "Sau /t/ → /ɪd/.", ED),
        ]),
        vocabulary("Họp lớp", ["a2-secondary-school", "a2-teenager", "a2-naughty", "a2-graduate", "a2-career", "a2-get-married",
                               "a2-lose-touch", "a2-keep-in-touch", "a2-at-that-time", "a2-these-days", "a2-proud", "a2-recently"], [
            mc("\"We lost touch\" nghĩa là gì?", ["Chúng tôi mất liên lạc.", "Chúng tôi mất đồ.", "Chúng tôi chạm tay."], 0, "lose touch = mất liên lạc.", "vocab:reunion"),
            mc("\"I'm proud of you\" nghĩa là gì?", ["Tôi tự hào về em.", "Tôi giận em.", "Tôi nhớ em."], 0, "proud of = tự hào về.", "vocab:reunion"),
            mc("\"At that time\" nghĩa là gì?", ["hồi đó", "bây giờ", "lúc nào cũng"], 0, "at that time = vào thời điểm đó.", "vocab:reunion"),
            mc("\"A naughty student\" là học sinh thế nào?", ["nghịch ngợm", "chăm chỉ", "nhút nhát"], 0, "naughty = nghịch.", "vocab:reunion"),
        ]),
        grammar("Ôn: hồi đó và từ đó đến nay",
                "Hồi đó (G16): You used to sit at the back. I didn't use to like maths. Sau khi ra trường (G8): I went to university in Hue. "
                "Từ đó đến nay (G18): I've worked as a nurse since 2015. Have you been back to the school since then?",
                "g18-perfect-vs-past", [
            fill("You ___ ___ sit at the back of the class! (từng)", ["used to"], "used to.", G16),
            fill("After school, I ___ (go) to university in Hue.", ["went"], "Sự việc đã qua → went.", G8),
            fill("I ___ (work) as a nurse since 2015.", ["have worked", "'ve worked"], "since 2015 → have worked.", G18),
            mc("Have you been back to the school ___ then?", ["since", "for", "ago"], 0, "since then = kể từ đó.", G18),
            error_correction("I didn't used to like maths.", 2, ["use"], "didn't use to.", G16),
            error_correction("She has became a doctor.", 2, ["become"], "has + V3: become.", G17),
            translate("Từ khi ra trường tôi đã sống ở Sài Gòn.", ["I've lived in Saigon since I left school.", "I have lived in Saigon since I left school.", "Since I left school, I've lived in Saigon."], "have lived + since + mệnh đề quá khứ.", G18),
        ]),
        listening(k, "Gặp lại cô giáo", [
            ("A", "Oh, I remember you! You're Nam. You became a doctor, didn't you?"),
            ("B", "Hello, Mrs Binh! No, I'm afraid not. That was my friend Quang."),
            ("A", "Of course, sorry. You two used to sit together at the back. So what did you do after school?"),
            ("B", "I went to university in Hue and studied tourism. Then I worked as a tour guide for five years."),
            ("A", "A tour guide! You didn't use to like speaking in front of the class."),
            ("B", "I know! I was very shy. But I've changed a lot since then."),
            ("A", "And what are you doing now?"),
            ("B", "I've had my own travel company since 2021. We organise tours in central Vietnam."),
            ("A", "That's wonderful. I'm so proud of you. Are you married?"),
            ("B", "Yes, I got married three years ago. We have a little daughter."),
            ("A", "Have you been back to the school since you left?"),
            ("B", "Never, until today. Everything looks so small now!"),
            ("A", "Ha! I've taught here for thirty years, and every student says that."),
            ("B", "Thirty years! Are you going to retire soon?"),
            ("A", "Next year. And then I'm going to travel. Maybe with your company!"),
        ], [
            mc("Ai trở thành bác sĩ?", ["Quang", "Nam", "Mrs Binh"], 0, "\"That was my friend Quang.\"", "listening"),
            mc("Sau khi ra trường Nam làm gì đầu tiên?", ["studied tourism in Hue", "became a doctor", "started a company"], 0, "\"I went to university in Hue and studied tourism.\"", "listening"),
            true_false("Nam used to enjoy speaking in front of the class.", False, "\"You didn't use to like speaking in front of the class.\"", "listening"),
            numbers(k + "1", "I've had my own travel company since 2021.", "Nam có công ty riêng từ năm nào?", "NUMBER", ["2021"], "since 2021."),
            numbers(k + "2", "I've taught here for thirty years.", "Cô Bình dạy ở trường bao nhiêu năm?", "NUMBER", ["30"], "thirty years."),
            mc("Suy luận: cô Bình có thể sẽ làm gì sau khi nghỉ hưu?", ["take a tour with Nam's company", "teach at another school", "move to Hue"], 0,
               "Suy luận: \"I'm going to travel. Maybe with your company!\"", "listening"),
        ]),
        reading("Tin nhắn mời họp lớp", "Hi everyone! It's Hoa from class 12A (2010-2013). It has been ten years since we left school, so we're "
                "organising a reunion on Saturday 15 June at 6 p.m. at the school hall. Mrs Binh, our old class teacher, has already said yes! "
                "She has taught at the school for thirty years and she retires next year, so this is a special chance to thank her. "
                "A lot has happened since we left: Quang has become a doctor, Mai has moved to Australia, and Nam has started his own travel "
                "company. Do you remember how we used to eat noodles at the gate after school? The noodle lady is still there! "
                "We've booked her for the evening. The cost is 300,000 dong per person, including food and a present for Mrs Binh. "
                "Please reply by 1 June. If you've lost touch with anyone from our class, please send them this message.", [
            mc("Lớp 12A ra trường bao lâu rồi?", ["ten years", "thirty years", "three years"], 0, "\"It has been ten years since we left school\"", "reading"),
            mc("Buổi họp lớp tổ chức ở đâu?", ["at the school hall", "at a restaurant", "at Mrs Binh's house"], 0, "\"at the school hall\"", "reading"),
            mc("Mai đã làm gì?", ["moved to Australia", "become a doctor", "started a company"], 0, "\"Mai has moved to Australia\"", "reading"),
            true_false("The noodle lady will cook at the reunion.", True, "\"We've booked her for the evening.\"", "reading"),
            numbers(k + "3", "The cost is three hundred thousand dong per person.", "Mỗi người đóng bao nhiêu?", "NUMBER", ["300000", "300,000"], "300,000."),
        ]),
        speaking(["You used to sit at the back of the class.", "I went to university in Hue.", "I've had my own company since 2021."]),
    ]))

# L8 Introducing a guest -----------------------------------------------------------------------------
k = lesson("l8")
lessons.append(a2_lesson(
    "a2-w4-l8-introducing-a-guest", "Introducing a guest",
    "Đón khách đối tác: giải thích quản lý đến muộn, giới thiệu công ty (thành lập khi nào, đã làm được gì), hỏi chuyến đi của khách. Ôn G17, G18, G15.",
    [
        pronunciation("Ngữ điệu lời mời và câu hỏi lịch sự", "Would you like a coffee? ↗ · Have you been to Vietnam before? ↗ · How was your flight? ↘. "
                      "Nối âm: Would you → /ˈwʊdʒə/; Have you → /həv jə/.", ["linking"], [
            mc("Cuối câu \"Would you like some tea?\" giọng đi thế nào?", ["lên ↗", "xuống ↘"], 0, "Lời mời dạng Yes/No → lên.", "stress:intonation"),
            mc("Cuối câu \"How was your flight?\" giọng đi thế nào?", ["xuống ↘", "lên ↗"], 0, "Wh- → xuống.", "stress:intonation"),
            connected_dictation(k + "1", "Would you like a coffee while you wait?", "/ˈwʊdʒə laɪ kə ˈkɔːfi waɪ ljuː weɪt/", "linking", "Would you → /ˈwʊdʒə/; like a → /laɪ kə/."),
            minimal_pair(k + "1", [("hawk", "/hɔːk/"), ("hock", "/hɑːk/")], 0, "hawk /hɔːk/: 'aw' đọc /ɔː/ tròn môi.", "sound:ɔː"),
        ]),
        vocabulary("Đón khách", ["a2-visitor", "a2-introduce-yourself", "a2-role", "a2-expert", "a2-experienced", "a2-in-charge-of",
                                 "a2-traffic-jam", "a2-delay", "a2-apologize", "a2-successful", "a2-client", "a2-agenda"], [
            mc("\"Mr Quang is stuck in a traffic jam\" nghĩa là gì?", ["Anh Quang đang bị kẹt xe.", "Anh Quang bị lạc đường.", "Anh Quang đang họp."], 0, "stuck in a traffic jam = kẹt xe.", "vocab:guest"),
            mc("\"Let me show you the agenda\" nghĩa là gì?", ["Để tôi cho chị xem chương trình họp.", "Để tôi đưa chị đi xem văn phòng.", "Để tôi gọi taxi."], 0, "agenda = chương trình họp.", "vocab:guest"),
            mc("\"She's an expert in logistics\" nghĩa là gì?", ["Cô ấy là chuyên gia về hậu cần.", "Cô ấy mới học hậu cần.", "Cô ấy ghét hậu cần."], 0, "expert = chuyên gia.", "vocab:guest"),
            mc("Câu xin lỗi trang trọng nào phù hợp?", ["I apologize for the delay.", "Sorry, my bad.", "Whatever."], 0, "apologize = xin lỗi (trang trọng).", "vocab:guest"),
        ]),
        grammar("Ôn: giới thiệu công ty và hỏi chuyện khách",
                "Lịch sử công ty: We started in 2015 (G8). We've grown a lot since then. We've opened three offices (G17/G18). "
                "Hỏi khách: Have you been to Vietnam before? When did you arrive? Giải thích: He was driving here when the accident happened (G15).",
                "g18-perfect-vs-past", [
            fill("Our company ___ (start) in 2015.", ["started"], "in 2015 → started.", G18),
            fill("Since then, we ___ (open) three offices.", ["have opened", "'ve opened"], "since then → have opened.", G18),
            mc("___ you been to Vietnam before?", ["Have", "Did", "Were"], 0, "Kinh nghiệm → Have you been…?", G17),
            mc("When ___ you arrive in Hanoi?", ["did", "have", "were"], 0, "When → did.", G18),
            fill("Mr Quang ___ (drive) here when there was an accident on the bridge.", ["was driving"], "Bối cảnh → was driving.", G15),
            error_correction("We have worked with Singapore companies since five years.", 6, ["for"], "Khoảng → for.", G18),
            translate("Chị đã đến Việt Nam bao giờ chưa?", ["Have you ever been to Vietnam?", "Have you been to Vietnam before?"], "Have you (ever) been…?", G17),
        ]),
        listening(k, "Khách đến sớm hơn quản lý", [
            ("A", "Hello, I'm Rachel Tan from Lion Logistics. I have a meeting with Mr Quang at ten."),
            ("B", "Good morning, Ms Tan. Welcome to Delta Trading. I'm Thu, Mr Quang's assistant."),
            ("A", "Nice to meet you. Am I too early?"),
            ("B", "No, you're right on time. I'm afraid Mr Quang is stuck in a traffic jam. There was an accident on the bridge."),
            ("A", "Oh dear. Is he OK?"),
            ("B", "Yes, he's fine. He was driving behind the accident. He'll be here in about twenty minutes. I apologize for the delay."),
            ("A", "Don't worry. Traffic in Hanoi is famous!"),
            ("B", "Would you like a coffee while you wait?"),
            ("A", "Yes, please. Vietnamese coffee, if possible."),
            ("B", "Of course. Have you been to Vietnam before?"),
            ("A", "Yes, I came to Ho Chi Minh City twice for work, but this is my first time in Hanoi."),
            ("B", "When did you arrive?"),
            ("A", "Last night. I've only seen the hotel and the airport so far."),
            ("B", "Then let me tell you about our company while we wait. We started in 2015 with five people, and since then we've grown to eighty."),
            ("A", "That's impressive. And you've worked with Singapore companies before?"),
            ("B", "Yes, for about four years now. Here's the agenda for today's meeting."),
        ], [
            mc("Vì sao anh Quang đến muộn?", ["He is stuck in traffic after an accident.", "He forgot the meeting.", "His car broke down."], 0, "\"stuck in a traffic jam. There was an accident on the bridge.\"", "listening"),
            numbers(k + "1", "He'll be here in about twenty minutes.", "Anh Quang sẽ đến sau khoảng bao nhiêu phút?", "NUMBER", ["20"], "twenty minutes."),
            mc("Chị Tan đã đến Việt Nam mấy lần trước đây?", ["twice", "never", "once"], 0, "\"I came to Ho Chi Minh City twice\"", "listening"),
            true_false("This is Ms Tan's first time in Hanoi.", True, "\"this is my first time in Hanoi\"", "listening"),
            mc("Công ty có bao nhiêu người bây giờ?", ["eighty", "five", "fifteen"], 0, "\"since then we've grown to eighty\"", "listening"),
            mc("Suy luận: Thu làm gì để khách không phải chờ không?", ["offers coffee and talks about the company", "calls a taxi", "shows her the city"], 0, "Suy luận từ hội thoại.", "listening"),
        ]),
        reading("Lịch làm việc của khách", "Visit of Ms Rachel Tan, Lion Logistics (Singapore) — schedule. Tuesday 10:00-11:30: meeting with Mr Quang "
                "(Director) and Ms Lan (Head of Sales) in Meeting Room 2. Topics: our sales since the partnership started in 2020, problems "
                "with delivery times this year, plans for a new warehouse. 11:30-12:00: tour of the office with Thu. 12:00-13:30: lunch at "
                "Quan Ngon restaurant (vegetarian options available — Ms Tan doesn't eat beef). 14:00-16:00: visit to the warehouse in "
                "Long Bien. Mr Duc, the warehouse manager, has worked there since it opened and will show the new system. 16:30: car to the "
                "hotel. Wednesday 9:00: final meeting to sign the new contract. Ms Tan's flight leaves at 15:40, so the car to the airport "
                "will pick her up at 12:30. Please note: Ms Tan has asked for all documents in English, and she would like a printed copy of the contract.", [
            mc("Hợp tác giữa hai công ty bắt đầu năm nào?", ["2020", "2015", "this year"], 0, "\"since the partnership started in 2020\"", "reading"),
            mc("Chị Tan không ăn gì?", ["beef", "seafood", "vegetables"], 0, "\"Ms Tan doesn't eat beef\"", "reading"),
            mc("Ai sẽ giới thiệu hệ thống mới ở kho?", ["Mr Duc", "Mr Quang", "Thu"], 0, "\"Mr Duc, the warehouse manager…\"", "reading"),
            numbers(k + "2", "The car to the airport will pick her up at twelve thirty.", "Xe đón ra sân bay lúc mấy giờ?", "TIME", ["12:30"], "12:30."),
            true_false("The new contract will be signed on Tuesday.", False, "Ký vào thứ Tư (Wednesday 9:00).", "reading"),
        ]),
        speaking(["I apologize for the delay. Mr Quang is stuck in traffic.", "Have you been to Vietnam before?", "We started in 2015, and since then we've grown a lot."]),
    ]))

# L9 My year so far ----------------------------------------------------------------------------------
k = lesson("l9")
lessons.append(a2_lesson(
    "a2-w4-l9-my-year-so-far", "My year so far",
    "Kể về một năm qua: đã làm được gì, một khó khăn đã gặp và cách giải quyết, điều chưa làm được. Ôn tổng hợp G15-G18.",
    [
        pronunciation("Ôn tập âm tuần 1-4", "Ôn: /ə/ trong âm tiết không nhấn, was/were yếu, I've/hasn't rút gọn, nối âm, /ɔː/–/ɑː/ và đuôi -ed.", ["ə", "weak", "contract", "linking"], [
            connected_dictation(k + "1", "This year I've changed my job and moved to a new flat.", "/ðɪs jɪr aɪv tʃeɪndʒ maɪ dʒɑːb ən muːv də tə nuː flæt/", "linking", "changed my, moved to a → -ed nối/nuốt khi nói nhanh."),
            connected_dictation(k + "2", "I was working late when I got the call.", "/aɪ wəz ˈwɜːrkɪŋ leɪt wen aɪ ˈɡɑː tə kɔːl/", "weak", "was → /wəz/; got the call → /ˈɡɑːt ðə kɔːl/."),
            ending(k + "1", "changed", "/d/", "Sau /dʒ/ hữu thanh → /d/.", ED),
            stress(k + "1", "successful", ["suc", "cess", "ful"], 1, "suc-CESS-ful: nhấn âm giữa.", STRESS),
        ]),
        vocabulary("Một năm nhìn lại", ["a2-achieve", "a2-successful", "a2-improve", "a2-effort", "a2-stressed", "a2-proud",
                                        "a2-these-days", "a2-recently", "a2-so-that", "a2-in-the-end", "a2-unfortunately", "a2-finally"], [
            mc("\"I'm proud of what I've achieved\" nghĩa là gì?", ["Tôi tự hào về những gì đã đạt được.", "Tôi lo về những gì đã làm.", "Tôi xấu hổ về kết quả."], 0, "achieve = đạt được.", "vocab:year"),
            mc("\"It took a lot of effort\" nghĩa là gì?", ["Việc đó tốn nhiều công sức.", "Việc đó tốn nhiều tiền.", "Việc đó rất dễ."], 0, "effort = nỗ lực.", "vocab:year"),
            mc("\"I felt stressed\" nghĩa là gì?", ["Tôi thấy căng thẳng.", "Tôi thấy thư giãn.", "Tôi thấy chán."], 0, "stressed = căng thẳng.", "vocab:year"),
            mc("Từ nối nào nói về kết quả cuối cùng?", ["In the end", "At first", "Suddenly"], 0, "In the end = cuối cùng.", "vocab:year"),
        ]),
        grammar("Ôn tổng hợp: một năm qua",
                "Thành quả đến nay (this year, so far): I've changed jobs. I haven't saved enough money yet. "
                "Sự việc cụ thể: In March I moved house. Bối cảnh: I was working late when my boss called. Hồi trước: I used to live with my parents.",
                "g18-perfect-vs-past", [
            fill("This year I ___ (change) my job.", ["have changed", "'ve changed"], "this year (chưa hết) → have changed.", G18),
            fill("In March I ___ (move) into a new flat.", ["moved"], "In March → moved.", G18),
            fill("I ___ (work) late one evening when my boss called with good news.", ["was working"], "Bối cảnh → was working.", G15),
            fill("I ___ ___ live with my parents, but now I live alone. (từng)", ["used to"], "used to.", G16),
            mc("I ___ enough money for a car yet.", ["haven't saved", "didn't save", "don't save"], 0, "yet → haven't saved.", G17),
            error_correction("I start a yoga class in January.", 1, ["started"], "in January → quá khứ đơn: started.", G18),
            translate("Năm nay tôi đã học được rất nhiều.", ["I've learned a lot this year.", "I have learned a lot this year.", "This year I've learned a lot."], "have learned + this year.", G18),
        ]),
        listening(k, "Năm nay của bạn thế nào?", [
            ("A", "So, Nhi, how's your year going? Tell me everything!"),
            ("B", "It's been a busy year! I've changed my job, for a start."),
            ("A", "Really? When did that happen?"),
            ("B", "In March. I used to work in a bank, but now I'm at a software company. I do customer support."),
            ("A", "Do you like it?"),
            ("B", "I love it. The people are friendly, and I've learned so much since I started."),
            ("A", "Anything difficult?"),
            ("B", "Yes. In June I was working on a big project when my laptop broke and I lost a week of work."),
            ("A", "Oh no! What did you do?"),
            ("B", "At first I panicked. But my teammates helped me, and in the end we finished on time."),
            ("A", "Good team! What else has happened?"),
            ("B", "I've started running. I've done two 10K races so far."),
            ("A", "Wow. Any plans you haven't done yet?"),
            ("B", "I haven't taken a holiday yet this year. I'm planning a trip to Japan in November."),
            ("A", "Have you booked it yet?"),
            ("B", "Not yet. I'm waiting for cheap flights."),
        ], [
            mc("Nhi đổi việc khi nào?", ["in March", "in June", "in November"], 0, "\"In March.\"", "listening"),
            mc("Trước đây Nhi làm ở đâu?", ["a bank", "a software company", "a school"], 0, "\"I used to work in a bank\"", "listening"),
            mc("Chuyện gì xảy ra hồi tháng Sáu?", ["Her laptop broke and she lost a week of work.", "She got a promotion.", "She ran a race."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "I've done two 10K races so far.", "Nhi đã chạy bao nhiêu giải 10K?", "NUMBER", ["2"], "two races."),
            true_false("Nhi has already booked her trip to Japan.", False, "\"Not yet.\"", "listening"),
            mc("Suy luận: điều gì giúp Nhi vượt qua khó khăn tháng Sáu?", ["Her teammates' help.", "A new laptop from her boss.", "She worked at weekends alone."], 0, "Suy luận: \"my teammates helped me\".", "listening"),
        ]),
        reading("Bài viết: nửa năm nhìn lại", "My year so far. It's July, so it's a good time to look back. In January I made three promises to myself: "
                "find a better job, get fit, and save money for a trip. So far I've done two of them. In March I left the bank where I had worked "
                "for five years — sorry, where I used to work — and joined a software company. I was nervous at first, but I've learned more in four "
                "months than in my last two years at the bank. Getting fit has been harder. I started running in April, and I've run two 10K races "
                "since then, but I've also eaten a lot of cakes at office birthdays! Money is the problem. I haven't saved enough for Japan yet, "
                "because I spent a lot on my new flat. I moved in May. For the second half of the year, my plan is simple: no taxis, cook at home "
                "and book the flights before October.", [
            mc("Đầu năm Nhi hứa với bản thân mấy điều?", ["three", "two", "four"], 0, "\"I made three promises\"", "reading"),
            mc("Điều nào Nhi chưa làm được?", ["save money for the trip", "find a better job", "get fit"], 0, "\"Money is the problem.\"", "reading"),
            mc("Nhi bắt đầu chạy bộ khi nào?", ["in April", "in January", "in May"], 0, "\"I started running in April\"", "reading"),
            true_false("Nhi has never eaten cake at the office.", False, "\"I've also eaten a lot of cakes at office birthdays!\"", "reading"),
            mc("Vì sao Nhi chưa đủ tiền đi Nhật?", ["She spent a lot on her new flat.", "She lost her job.", "Flights are very expensive."], 0, "\"because I spent a lot on my new flat\"", "reading"),
        ]),
        speaking(["This year I've changed my job.", "In June I was working on a big project when my laptop broke.", "I haven't taken a holiday yet."]),
    ]))


def review_pool(weeks):
    """Self-contained grammar and sound items of earlier weeks for the
    mid-A2 test (weeks 1-3; this week's items are added by finish())."""
    import json as _json
    items = []
    for week in weeks:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"week-{week}.json")
        bundle = _json.load(open(path, encoding="utf-8"))
        for item in bundle["topics"][0]["lessons"]:
            for activity in item["activities"]:
                if activity["type"] not in ("GRAMMAR", "PRONUNCIATION"):
                    continue
                for exercise in activity["exercises"]:
                    if exercise.get("skillTag", "") not in ("reading", "listening", ""):
                        items.append(exercise)
    return items


# Checkpoint lesson: mid-A2 test (weeks 1-4) ------------------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a2-w4-review", "title": "Mid-A2 test (weeks 1-4)", "estimatedMinutes": 40,
    "description": "Bài kiểm tra giữa A2: 20 câu từ cả bốn tuần (quá khứ tiếp diễn, used to, hiện tại hoàn thành, for / since, âm và nối âm) và một cuộc hội thoại với AI.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra giữa A2",
        "instructionsVi": "20 câu ngẫu nhiên từ tuần 1-4, rồi một cuộc hội thoại với AI (không có gợi ý, có một trục trặc cần xử lý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 5 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a2-w4-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "PRONUNCIATION"], "itemCount": 20, "speaking": True},
        "exercises": [
            fill("I ___ (sleep) when the fire alarm went off.", ["was sleeping"], "Bối cảnh → was sleeping.", G15),
            fill("We ___ ___ have a dog when I was a child. (từng)", ["used to"], "used to.", G16),
            mc("Have you ___ been to Korea?", ["ever", "yet", "since"], 0, "Kinh nghiệm → ever.", G17),
            mc("She's ___ gone out. Call her later.", ["just", "yet", "ago"], 0, "vừa mới → just.", G17),
            mc("I've lived here ___ 2019.", ["since", "for", "in"], 0, "Mốc → since.", G18),
            mc("I ___ my keys yesterday, but I found them this morning.", ["lost", "have lost", "was losing"], 0, "yesterday → lost.", G18),
            error_correction("They was waiting for a taxi.", 1, ["were"], "They → were.", G15),
            error_correction("Have you finish the report yet?", 2, ["finished"], "Have + V3: finished.", G17),
            reorder("How long have you known your best friend?", "How long + have you + V3?", G18),
            translate("Tôi chưa bao giờ đi máy bay.", ["I've never been on a plane.", "I have never flown.", "I've never flown."], "have never + V3.", G17),
            connected_dictation(k + "1", "She's already left for work.", "/ʃiːz ɔːlˈredi left fər wɜːrk/", "contract", "She's = she has."),
            minimal_pair(k + "1", [("caught", "/kɔːt/"), ("cot", "/kɑːt/")], 0, "caught có /ɔː/.", "sound:ɔː"),
        ] + review_pool([1, 2, 3]),
    }],
})

# AI role-play (Task D13): one scenario per situation lesson.
ROLE_PLAYS = {
    "a2-w4-l1-reporting-a-stolen-phone": "a2-w4-reporting-a-stolen-phone",
    "a2-w4-l2-an-insurance-claim": "a2-w4-an-insurance-claim",
    "a2-w4-l3-a-travel-story-at-work": "a2-w4-a-travel-story-at-work",
    "a2-w4-l4-customer-service-follow-up": "a2-w4-customer-service-follow-up",
    "a2-w4-l5-applying-for-a-course": "a2-w4-applying-for-a-course",
    "a2-w4-l6-medical-history": "a2-w4-medical-history",
    "a2-w4-l7-a-school-reunion": "a2-w4-a-school-reunion",
    "a2-w4-l8-introducing-a-guest": "a2-w4-introducing-a-guest",
    "a2-w4-l9-my-year-so-far": "a2-w4-my-year-so-far",
}

finish(lessons, {
    "slug": "a2-week-4", "title": "Week 4 · Review 1", "track": "CORE", "orderIndex": 4,
    "description": "Ôn tập tuần 1-3 qua các tình huống dài hơn: báo mất điện thoại, bảo hiểm, kể chuyện du lịch, gọi lại tổng đài, đăng ký khóa học, "
                   "khai tiền sử bệnh, họp lớp, đón khách và nhìn lại một năm. Kết thúc bằng bài kiểm tra giữa A2 (20 câu).",
    "icon": "rotate-ccw", "emoji": "🔁", "color": "violet",
}, ROLE_PLAYS)
