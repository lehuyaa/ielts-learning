"""Authoring source for A2 Week 8 · Opinions and Review 2 (Task D25).

Grammar: G24 too / enough, (not) as … as, adverbs of manner · review of
G15-G23 · spiral review of A1 G6 (comparatives). Sounds: linking /j/ /w/ ·
elision (nex(t) day) · gonna / wanna / gotta (recognition only). The
checkpoint is the end-of-A2 test: 20 items drawn from weeks 5-8 (spec §2.4).
Helpers: content/a1/lesson_kit.py (level A2).

Usage (from content/a2):
    python3 build_week8.py [--vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json]
Outputs: week-8.json, audio_manifest_week-8.tsv (build weeks 5-7 first)
"""
import json
import os
import sys

sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: E402,F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week  # noqa: E402

start_week(
    8,
    dialogue_voices={"l1": "MF", "l2": "FM", "l3": "FM", "l4": "MF", "l5": "FM",
                     "l6": "FF", "l7": "MF", "l8": "FF", "l9": "FM"},
    reading_genres={"l1": "REVIEW", "l2": "REVIEW", "l3": "AD", "l4": "AD", "l5": "EMAIL",
                    "l6": "ARTICLE", "l7": "REVIEW", "l8": "MESSAGE", "l9": "ARTICLE"},
    level="A2",
)

G6 = "grammar:g6-adjectives-comparison"
G15 = "grammar:g15-past-continuous"
G16 = "grammar:g16-used-to"
G17 = "grammar:g17-present-perfect"
G18 = "grammar:g18-perfect-vs-past"
G19 = "grammar:g19-quantifiers"
G20 = "grammar:g20-obligation-possibility"
G21 = "grammar:g21-verb-ing-to"
G22 = "grammar:g22-first-conditional"
G23 = "grammar:g23-relative-clauses"
G24 = "grammar:g24-comparison-adverbs"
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


# L1 Comparing options ------------------------------------------------------------------------------------
k = lesson("l1")
lessons.append(a2_lesson(
    "a2-w8-l1-comparing-options", "Comparing options",
    "Chọn laptop cho nhóm: so sánh hai mẫu, cái tốt hơn lại quá đắt. Ngữ pháp: too / enough, (not) as … as; ôn so sánh hơn (A1).",
    [
        pronunciation("Nối âm /j/ và /w/ giữa hai nguyên âm", "Khi từ trước kết thúc bằng /iː/ /aɪ/ /eɪ/ và từ sau bắt đầu bằng nguyên âm, chèn /j/ nhẹ: "
                      "the other → /ðiː jʌðər/, I agree → /aɪ jəˈɡriː/. Sau /uː/ /oʊ/ chèn /w/: too expensive → /tuː wɪkˈspensɪv/.", ["jw-link"], [
            connected_dictation(k + "1", "It's too expensive for us.", "/ɪts tuː wɪkˈspensɪv fər ʌs/", "jw-link", "too expensive → /tuː wɪk-/: chèn /w/."),
            connected_dictation(k + "2", "I agree with you.", "/aɪ jəˈɡriː wɪð juː/", "jw-link", "I agree → /aɪ jə-/: chèn /j/."),
            heard(k + "1", "The other one is lighter.", ["The other one is lighter.", "The others are lighter.", "The other one is later."], 0, "the other → /ðiː jʌðər/.", "sound:jw-link"),
            stress(k + "1", "comparison", ["com", "par", "i", "son"], 1, "com-PAR-i-son: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("So sánh lựa chọn", ["a2-compare", "a2-option", "a2-advantage", "a2-disadvantage", "a2-similar", "a2-quality",
                                        "a2-value-for-money", "a2-as-good-as", "a2-too-small", "a2-big-enough", "a2-decision", "a2-afford"], [
            mc("\"Disadvantage\" là gì?", ["nhược điểm", "ưu điểm", "giảm giá"], 0, "disadvantage = điểm bất lợi.", "vocab:compare"),
            mc("\"Value for money\" nghĩa là gì?", ["đáng đồng tiền", "rất đắt", "tiền thừa"], 0, "good value for money = đáng tiền.", "vocab:compare"),
            mc("\"We can't afford it\" nghĩa là gì?", ["Chúng ta không đủ tiền mua nó.", "Chúng ta không thích nó.", "Chúng ta không cần nó."], 0, "afford = đủ khả năng chi trả.", "vocab:compare"),
            mc("\"Similar\" nghĩa là gì?", ["tương tự", "khác hẳn", "đơn giản"], 0, "similar = gần giống.", "vocab:compare"),
        ]),
        grammar("too / enough và (not) as … as",
                "too + tính từ = quá (có vấn đề): It's too expensive. Tính từ + enough = đủ: It's light enough to carry. enough + danh từ: enough memory. "
                "as + tính từ + as = bằng; not as … as = không bằng: The Dell isn't as light as the MacBook. Ôn A1: lighter than, the most expensive.",
                "g24-comparison-adverbs", [
            fill("This laptop is ___ heavy to carry every day. (quá)", ["too"], "too + adj.", G24),
            fill("Is the screen big ___ for design work?", ["enough"], "adj + enough.", G24),
            mc("The cheaper model isn't ___ fast as the other one.", ["as", "so as", "than"], 0, "not as … as.", G24),
            mc("The MacBook is ___ than the Dell.", ["lighter", "more light", "as light"], 0, "Ôn A1: so sánh hơn → lighter.", G6),
            mc("The screen is ___ for design work.", ["big enough", "enough big", "too enough"], 0, "Tính từ đứng trước enough: big enough.", G24),
            transform("The Dell is cheap. The Lenovo is cheap too. (bằng nhau)", "Viết câu với as … as", ["The Dell is as cheap as the Lenovo.", "The Lenovo is as cheap as the Dell."], "as + adj + as.", G24),
            translate("Cái này quá đắt đối với chúng ta.", ["This one is too expensive for us.", "This is too expensive for us.", "It's too expensive for us."], "too + adj + for.", G24),
        ]),
        listening(k, "Chọn laptop cho nhóm", [
            ("A", "So, which laptop should we buy for the team? We need five."),
            ("B", "I've compared two models. The MacBook Air is lighter and faster, and the battery lasts much longer."),
            ("A", "Sounds great. How much is it?"),
            ("B", "About twenty-eight million each. For five, that's a hundred and forty million."),
            ("A", "That's too expensive. Our budget is a hundred million."),
            ("B", "Then the Dell is the other option. It's twenty million each, so it fits the budget."),
            ("A", "Is it fast enough for our work?"),
            ("B", "For emails and reports, yes. It isn't as fast as the MacBook, but it's fast enough. The problem is the weight. It's nearly two kilos."),
            ("A", "Hmm. Some of us travel a lot. Two kilos is too heavy for every day."),
            ("B", "What if we buy three Dells for the office staff and two MacBooks for the people who travel?"),
            ("A", "Let me calculate. Sixty plus fifty-six. A hundred and sixteen million. Still too much."),
            ("B", "The Lenovo is lighter than the Dell and it's twenty-two million. Two of those for the travellers?"),
            ("A", "Sixty plus forty-four. A hundred and four. That's close enough. I'll ask the boss about the extra four million."),
        ], [
            numbers(k + "1", "We need five.", "Nhóm cần bao nhiêu máy?", "NUMBER", ["5"], "five laptops."),
            mc("Ngân sách là bao nhiêu?", ["100 million", "140 million", "28 million"], 0, "\"Our budget is a hundred million.\"", "listening"),
            mc("Nhược điểm của Dell là gì?", ["It's heavy.", "It's too slow for emails.", "It's too expensive."], 0, "\"The problem is the weight.\"", "listening"),
            mc("Phương án cuối cùng?", ["three Dells and two Lenovos", "five MacBooks", "five Dells"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "2", "A hundred and four.", "Tổng tiền phương án cuối là bao nhiêu triệu?", "NUMBER", ["104"], "104 million."),
            mc("Suy luận: họ cần xin thêm bao nhiêu tiền?", ["four million", "sixteen million", "nothing"], 0, "Suy luận: 104 − 100 = 4.", "listening"),
        ]),
        reading("Đánh giá so sánh hai mẫu laptop", "Review: Dell Inspiron 14 vs Lenovo IdeaPad Slim 5. If you need a laptop for office work, both of these are "
                "good choices, and they cost about the same: 20 and 22 million dong. The Dell has a bigger screen and a better keyboard, so it's "
                "comfortable for long reports. However, at 1.9 kilos, it's too heavy to carry around all day. The Lenovo is lighter (1.4 kilos) and "
                "its battery lasts longer: about ten hours, compared with seven for the Dell. The Lenovo's speakers aren't as good as the Dell's, but "
                "they're good enough for online meetings. Neither laptop is fast enough for video editing or games. Both laptops come with a one-year guarantee, and most shops offer free delivery and a free bag. Our verdict: if you work at a "
                "desk, choose the Dell. If you travel or work in cafés, the Lenovo is better value for money.", [
            mc("Ưu điểm của Dell là gì?", ["a bigger screen and a better keyboard", "lighter weight", "longer battery"], 0, "Theo bài đánh giá.", "reading"),
            numbers(k + "3", "The Lenovo weighs one point four kilos.", "Lenovo nặng bao nhiêu kg?", "NUMBER", ["1.4"], "1.4 kilos."),
            mc("Pin Lenovo dùng được khoảng bao lâu?", ["ten hours", "seven hours", "five hours"], 0, "Theo bài đánh giá.", "reading"),
            true_false("Both laptops are fast enough for video editing.", False, "\"Neither laptop is fast enough for video editing\"", "reading"),
            mc("Ai nên chọn Lenovo?", ["people who travel or work in cafés", "people who play games", "people who work at a desk"], 0, "Theo bài đánh giá.", "reading"),
        ]),
        speaking(["The MacBook is too expensive for us.", "The Dell isn't as light as the Lenovo.", "It's fast enough for emails and reports."]),
    ]))

# L2 Giving opinions on a film ----------------------------------------------------------------------------
k = lesson("l2")
lessons.append(a2_lesson(
    "a2-w8-l2-opinions-on-a-film", "Giving opinions on a film",
    "Nói ý kiến về bộ phim vừa xem; bạn thích còn mình không: đồng ý, phản đối lịch sự. Ngữ pháp: too / not … enough, as … as; trạng từ cách thức.",
    [
        pronunciation("Nuốt âm (elision)", "/t/ và /d/ giữa hai phụ âm thường mất: the first part → /ðə fɜːrs pɑːrt/, I don't know → /aɪ doʊn noʊ/, "
                      "last night → /læs naɪt/. Khi viết vẫn viết đủ.", ["elision"], [
            connected_dictation(k + "1", "The last part was too long.", "/ðə læs pɑːrt wəz tuː lɔːŋ/", "elision", "last part → /læs pɑːrt/: /t/ mất."),
            connected_dictation(k + "2", "I don't know why you liked it.", "/aɪ doʊn noʊ waɪ jə laɪkt ɪt/", "elision", "don't know → /doʊn noʊ/."),
            heard(k + "1", "We saw it last night.", ["We saw it last night.", "We saw it last week.", "We saw it at night."], 0, "last night → /læs naɪt/.", "sound:elision"),
            stress(k + "1", "disappointing", ["dis", "ap", "point", "ing"], 2, "dis-ap-POINT-ing: nhấn âm thứ ba.", STRESS),
        ]),
        vocabulary("Nêu ý kiến về phim", ["a2-in-my-opinion", "a2-personally", "a2-disagree", "a2-point", "a2-actually", "a2-to-be-honest",
                                          "a2-plot", "a2-ending", "a2-character", "a2-disappointed", "a2-exactly", "a2-director"], [
            mc("\"To be honest\" dùng khi nào?", ["khi nói thật ý mình", "khi nói dối", "khi xin lỗi"], 0, "to be honest = thành thật mà nói.", "vocab:opinions"),
            mc("\"I see your point, but…\" nghĩa là gì?", ["Tôi hiểu ý bạn, nhưng…", "Tôi thấy bạn rồi.", "Tôi đồng ý hoàn toàn."], 0, "Phản đối lịch sự.", "vocab:opinions"),
            mc("\"Personally, I prefer comedies\" nghĩa là gì?", ["Cá nhân tôi thích phim hài hơn.", "Tôi tự làm phim hài.", "Tôi ghét phim hài."], 0, "personally = cá nhân tôi.", "vocab:opinions"),
            mc("\"Exactly!\" nghĩa là gì?", ["Chính xác!", "Không hẳn!", "Có thể!"], 0, "Đồng ý hoàn toàn.", "vocab:opinions"),
        ]),
        grammar("Nhận xét: too, enough, as … as, trạng từ",
                "The film was too long. The ending wasn't exciting enough. It wasn't as good as the book. "
                "Trạng từ cách thức nói hành động diễn ra thế nào: The actors played their roles brilliantly. She spoke too quickly. "
                "good → well, fast → fast, hard → hard.",
                "g24-comparison-adverbs", [
            fill("The main actor played his role ___ (brilliant).", ["brilliantly"], "Bổ nghĩa cho động từ → trạng từ: brilliantly.", G24),
            fill("The ending wasn't exciting ___. (đủ)", ["enough"], "adj + enough.", G24),
            mc("The film wasn't as good ___ the book.", ["as", "than", "like"], 0, "not as … as.", G24),
            mc("The characters spoke too ___. I needed subtitles.", ["quickly", "quick", "quicker"], 0, "Bổ nghĩa cho spoke → quickly.", G24),
            error_correction("She sings very good in the film.", 3, ["well"], "good → well (trạng từ).", G24),
            reorder("In my opinion, the middle part was too slow.", "In my opinion, + câu.", G24),
            translate("Phim không hay bằng sách.", ["The film wasn't as good as the book.", "The film was not as good as the book.", "The movie wasn't as good as the book."], "not as good as.", G24),
        ]),
        listening(k, "Sau buổi xem phim", [
            ("A", "Wasn't that amazing? Best film this year!"),
            ("B", "Really? To be honest, I didn't enjoy it very much."),
            ("A", "What? Why not?"),
            ("B", "It was too long. Three hours! And the middle part was really slow."),
            ("A", "I see your point, but the story needed time. The characters were so real."),
            ("B", "The actors played their roles well, I agree. The old man was brilliant."),
            ("A", "Exactly! And the music was beautiful."),
            ("B", "Yes, but the ending wasn't clear enough. I don't know what happened to the daughter."),
            ("A", "That's the point. You have to decide for yourself."),
            ("B", "Personally, I like endings which explain everything. And it wasn't as good as the book."),
            ("A", "Have you read the book?"),
            ("B", "Yes, last year. The book explains the daughter's story much more carefully."),
            ("A", "OK, maybe I should read it. But I still think the film was great."),
            ("A", "Deal. And dinner is on me tonight, because you came with me."),
            ("B", "Thanks! Fine. Next time, I choose the film. A comedy, and not longer than two hours!"),
        ], [
            mc("Quân nghĩ gì về bộ phim?", ["the best film this year", "too long", "boring"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "Three hours!", "Bộ phim dài bao nhiêu giờ?", "NUMBER", ["3"], "three hours."),
            mc("Hai người đồng ý về điều gì?", ["The actors were good.", "The ending was clear.", "The film was too long."], 0, "\"The actors played their roles well, I agree.\"", "listening"),
            mc("Cô ấy không thích điều gì ở đoạn kết?", ["It wasn't clear enough.", "It was too sad.", "It was too short."], 0, "Theo hội thoại.", "listening"),
            true_false("She hasn't read the book.", False, "\"Yes, last year.\"", "listening"),
            mc("Suy luận: lần sau họ sẽ xem phim gì?", ["a short comedy", "another long drama", "a documentary"], 0, "Suy luận từ câu cuối.", "listening"),
        ]),
        reading("Đánh giá phim", "Review: The Long River ★★★☆☆. Everyone has been talking about this film, so I went to see it last weekend. It tells the story of "
                "an old fisherman who used to live by the Mekong and his daughter, who moved to Saigon twenty years ago. The actors are excellent. "
                "Nguyen Van Hai plays the father brilliantly, and the scenes on the river are filmed beautifully. However, at nearly three hours, the "
                "film is too long, and the middle part moves too slowly. The ending is the biggest problem: it isn't clear enough, and many people "
                "around me looked confused when the lights came on. If you have read the book, you'll find the film isn't as good as the story it "
                "comes from. The music is lovely, although it is sometimes too loud. Luckily, the cinema seats were very comfortable. My advice: watch it for the acting and the beautiful river, but bring a coffee.", [
            mc("Phim kể về ai?", ["an old fisherman and his daughter", "a young couple in Saigon", "a family of farmers"], 0, "Theo bài đánh giá.", "reading"),
            mc("Người viết khen điều gì?", ["the acting and the river scenes", "the ending", "the length"], 0, "Theo bài đánh giá.", "reading"),
            true_false("The reviewer thinks the ending is clear.", False, "\"it isn't clear enough\"", "reading"),
            mc("So với sách thì phim thế nào?", ["not as good", "better", "the same"], 0, "Theo bài đánh giá.", "reading"),
            mc("Lời khuyên vui của người viết?", ["bring a coffee", "read the book first", "don't go"], 0, "\"bring a coffee\"", "reading"),
        ]),
        speaking(["To be honest, the film was too long.", "The actors played their roles brilliantly.", "It wasn't as good as the book."]),
    ]))

# L3 Negotiating a price ----------------------------------------------------------------------------------
k = lesson("l3")
lessons.append(a2_lesson(
    "a2-w8-l3-negotiating-a-price", "Negotiating a price",
    "Mua xe máy cũ: hỏi tình trạng xe, chỉ ra lỗi nhỏ, mặc cả giá. Ngữ pháp: too / enough; ôn hiện tại hoàn thành (How long have you had it?) và câu điều kiện.",
    [
        pronunciation("gonna, wanna (chỉ cần nghe hiểu)", "Người bán nói nhanh: I'm gonna give you a good price = I'm going to…; Do you wanna try it? = want to. "
                      "Bạn chỉ cần nghe hiểu; chép chính tả viết going to hay gonna đều đúng, còn trong bài viết hãy dùng going to / want to.", ["gonna"], [
            connected_dictation(k + "1", "I'm going to give you a good price.", "/aɪm ˈɡʌnə ɡɪv jə ə ɡʊd praɪs/", "gonna", "gonna = going to. Trong bài viết hãy dùng going to.", spoken="I'm gonna give you a good price."),
            connected_dictation(k + "2", "Do you want to try it?", "/də jə ˈwɑːnə traɪ ɪt/", "gonna", "wanna = want to.", spoken="Do you wanna try it?"),
            heard(k + "1", "You've got to check the brakes.", ["You've got to check the brakes.", "You've got the brakes.", "You go to check the brakes."], 0, "got to → 'gotta' /ˈɡɑːtə/ = phải.", "sound:gonna"),
            stress(k + "1", "negotiate", ["ne", "go", "ti", "ate"], 1, "ne-GO-ti-ate: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Mặc cả", ["a2-bargain", "a2-negotiate", "a2-afford", "a2-reasonable", "a2-final-price", "a2-deal",
                              "a2-lower", "a2-cash-price", "a2-second-hand", "a2-brand", "a2-worth-it", "a2-tire"], [
            mc("\"Second-hand\" nghĩa là gì?", ["đồ cũ", "đồ mới", "đồ giả"], 0, "second-hand = đã qua sử dụng.", "vocab:negotiate"),
            mc("\"It's a deal!\" nghĩa là gì?", ["Chốt vậy nhé!", "Đắt quá!", "Không bán!"], 0, "deal = thỏa thuận.", "vocab:negotiate"),
            mc("\"What's your final price?\" hỏi gì?", ["giá cuối cùng", "giá ban đầu", "giá xăng"], 0, "final = cuối cùng.", "vocab:negotiate"),
            mc("\"Is there a cash price?\" hỏi gì?", ["Trả tiền mặt có giá khác không?", "Có thẻ không?", "Có trả góp không?"], 0, "cash price = giá khi trả tiền mặt.", "vocab:negotiate"),
        ]),
        grammar("Mặc cả: too / enough + ôn tập",
                "It's too expensive for a three-year-old bike. The tires aren't new enough. Ôn G18: How long have you had it? I bought it in 2021. "
                "Ôn G22: If you lower the price, I'll pay in cash today.",
                "g24-comparison-adverbs", [
            fill("Fifteen million is ___ much for this bike. (quá)", ["too"], "too much.", G24),
            fill("How long have you ___ (have) it?", ["had"], "Ôn G18: have → had.", G18),
            mc("If you lower the price, I ___ pay in cash today.", ["'ll", "am", "would"], 0, "Ôn G22: will.", G22),
            mc("The brakes don't work well ___.", ["enough", "too", "as"], 0, "not … well enough.", G24),
            mc("This bike is ___ for me. I can't afford it.", ["too expensive", "too much expensive", "expensive enough"], 0, "too + tính từ (không có much).", G24),
            reorder("It isn't as new as the photo.", "not as + adj + as.", G24),
            translate("Nếu anh bớt một triệu, tôi sẽ mua ngay.", ["If you lower the price by one million, I'll buy it now.", "If you take one million off, I'll buy it now.", "If you lower the price by a million, I'll buy it right now."], "If + hiện tại đơn, will.", G22),
        ]),
        listening(k, "Mua xe máy cũ", [
            ("A", "This bike is in great condition. Fifteen million dong."),
            ("B", "How long have you had it?"),
            ("A", "I bought it new in 2021. I've only ridden it to work and back."),
            ("B", "Can I look at it more carefully? Hmm, the back tire isn't new enough. It looks very old."),
            ("A", "It still works. But OK, you might need a new one soon."),
            ("B", "And the front brake doesn't work very well. I think it needs to be fixed."),
            ("A", "That's a small thing. It only costs about two hundred thousand at a garage."),
            ("B", "Still, fifteen million is too much for a bike with problems. A new one is twenty-two."),
            ("A", "What's your price?"),
            ("B", "Twelve million."),
            ("A", "Twelve is too low. I'm gonna give you a good price. Fourteen."),
            ("B", "Thirteen, and I'll pay in cash today."),
            ("A", "Thirteen and a half. That's my final price."),
            ("B", "OK, it's a deal. Can you give me the papers now?"),
            ("A", "Yes, they're in the box under the seat."),
        ], [
            numbers(k + "1", "Fifteen million dong.", "Giá người bán đưa ra lúc đầu? (triệu)", "NUMBER", ["15"], "fifteen million."),
            mc("Người bán mua xe khi nào?", ["new in 2021", "second-hand last year", "in 2019"], 0, "Theo hội thoại.", "listening"),
            mc("Người mua chỉ ra những lỗi nào?", ["an old back tire and a weak front brake", "a broken light", "a cracked mirror"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "2", "Thirteen and a half. That's my final price.", "Giá cuối cùng là bao nhiêu triệu?", "NUMBER", ["13.5"], "13.5 million."),
            true_false("The buyer will pay by card.", False, "\"I'll pay in cash today.\"", "listening"),
            mc("Suy luận: vì sao người mua nhắc đến giá xe mới?", ["To show 15 million is too much for a used bike.", "Because she wants a new bike.", "To compare colours."], 0, "Suy luận từ hội thoại.", "listening"),
        ]),
        reading("Quảng cáo bán xe cũ", "For sale: Honda Vision 2021, red, 18,000 km. I'm selling my scooter because I'm moving abroad next month. I bought it "
                "new and I've always looked after it carefully: I've changed the oil every three months, and I have all the receipts. The engine runs "
                "smoothly and quietly. It isn't perfect: the back tire is old and you will probably need a new one this year, and there's a small "
                "scratch on the left side. Price: 14,500,000 dong (a new one costs about 22 million). If you pay in cash, I'm happy to negotiate a "
                "little. I'm not in a hurry, so please don't offer a price which is too low. The papers are complete, and I can go with you to "
                "change the owner's name. It has never had an accident, and the tyres are almost new. Please call or send a message first. You can see it in Cau Giay any evening after 6 p.m.", [
            mc("Vì sao người bán bán xe?", ["He is moving abroad.", "He bought a car.", "The bike is broken."], 0, "Theo quảng cáo.", "reading"),
            numbers(k + "3", "It has done eighteen thousand kilometres.", "Xe đã đi bao nhiêu km?", "NUMBER", ["18000", "18,000"], "18,000 km."),
            mc("Người bán đã thay dầu bao lâu một lần?", ["every three months", "every year", "never"], 0, "Theo quảng cáo.", "reading"),
            mc("Khi nào có thể thương lượng giá?", ["if you pay in cash", "if you buy today", "if you bring a friend"], 0, "Theo quảng cáo.", "reading"),
            true_false("The bike is perfect.", False, "\"It isn't perfect\"", "reading"),
        ]),
        speaking(["How long have you had it?", "Fifteen million is too much for a bike with problems.", "If you lower the price, I'll pay in cash today."]),
    ]))

# L4 Choosing a phone plan --------------------------------------------------------------------------------
k = lesson("l4")
lessons.append(a2_lesson(
    "a2-w8-l4-choosing-a-phone-plan", "Choosing a phone plan",
    "Chọn gói cước ở cửa hàng: so sánh dữ liệu, giá, hợp đồng; gói rẻ không đủ dữ liệu. Ngữ pháp: (not) enough, as … as; ôn have to (hợp đồng).",
    [
        pronunciation("Nối /j/ /w/ và nuốt âm khi nói số liệu", "How much data → /haʊ mʌtʃ ˈdeɪtə/; go online → /ɡoʊ wɑːnˈlaɪn/ (chèn /w/); "
                      "the first month → /ðə fɜːrs mʌnθ/ (mất /t/).", ["jw-link", "elision"], [
            connected_dictation(k + "1", "I go online every day.", "/aɪ ɡoʊ wɑːnˈlaɪn ˈevri deɪ/", "jw-link", "go online → chèn /w/."),
            connected_dictation(k + "2", "The first month is free.", "/ðə fɜːrs mʌnθ ɪz friː/", "elision", "first month → /t/ mất."),
            numbers(k + "1", "It's ninety-nine thousand a month.", "Gói cước giá bao nhiêu một tháng?", "NUMBER", ["99000", "99,000"], "ninety-nine thousand."),
            stress(k + "1", "unlimited", ["un", "lim", "i", "ted"], 1, "un-LIM-i-ted: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Gói cước", ["a2-phone-plan", "a2-mobile-data", "a2-unlimited", "a2-monthly", "a2-signal", "a2-sim-card",
                                "a2-top-up", "a2-speed", "a2-contract", "a2-cheaper", "a2-switch-verb", "a2-value-for-money"], [
            mc("\"Unlimited calls\" nghĩa là gì?", ["gọi không giới hạn", "gọi có giới hạn", "không gọi được"], 0, "unlimited = không giới hạn.", "vocab:phone"),
            mc("\"Top up my phone\" nghĩa là gì?", ["nạp tiền điện thoại", "sạc điện thoại", "đổi điện thoại"], 0, "top up = nạp tiền.", "vocab:phone"),
            mc("\"The signal is weak\" nghĩa là gì?", ["Sóng yếu.", "Pin yếu.", "Màn hình mờ."], 0, "signal = sóng.", "vocab:phone"),
            mc("\"I want to switch to another company\" nghĩa là gì?", ["Tôi muốn chuyển sang nhà mạng khác.", "Tôi muốn tắt điện thoại.", "Tôi muốn đổi số."], 0, "switch to = chuyển sang.", "vocab:phone"),
        ]),
        grammar("Đủ chưa? Bằng không?",
                "5 GB isn't enough for me. The cheap plan doesn't have enough data. Is the 5G plan as fast as the home internet? "
                "Ôn G20: Do I have to sign a contract? You don't have to pay a fee.",
                "g24-comparison-adverbs", [
            fill("Five gigabytes isn't ___ for me. I watch a lot of videos.", ["enough"], "not enough.", G24),
            fill("Is the new plan as fast ___ the old one?", ["as"], "as … as.", G24),
            mc("Do I ___ to sign a contract?", ["have", "must", "need"], 0, "Ôn G20: Do I have to…?", G20),
            mc("This plan is ___ expensive for a student.", ["too", "enough", "as"], 0, "too + adj.", G24),
            mc("The signal isn't ___ in my flat.", ["strong enough", "enough strong", "too enough"], 0, "Tính từ đứng trước enough.", G24),
            reorder("The cheaper plan doesn't have enough data for me.", "enough + danh từ.", G24),
            translate("Gói này không rẻ bằng gói kia.", ["This plan isn't as cheap as that one.", "This plan is not as cheap as that one."], "not as … as.", G24),
        ]),
        listening(k, "Ở cửa hàng điện thoại", [
            ("A", "Hi! Are you looking for a new phone plan?"),
            ("B", "Yes. My plan is too expensive, but I use a lot of data."),
            ("A", "How much data do you use a month?"),
            ("B", "About twenty gigabytes. I watch videos on the bus every day."),
            ("A", "OK. Our cheapest plan is ninety-nine thousand a month, but it only has five gigabytes."),
            ("B", "That isn't enough for me. What else do you have?"),
            ("A", "The Smart plan has thirty gigabytes and unlimited calls for a hundred and ninety-nine thousand."),
            ("B", "Is the speed as good as my home wifi?"),
            ("A", "In the city, yes. It's 5G. But the signal might be weaker in the countryside."),
            ("B", "Do I have to sign a contract?"),
            ("A", "For twelve months, yes. If you choose the contract, the first month is free."),
            ("B", "What if I don't want a contract?"),
            ("A", "Then it's two hundred and twenty thousand a month, and you can stop at any time."),
            ("B", "Hmm. Twelve months is OK. I've used the same company for five years anyway. I'll take the Smart plan with the contract."),
        ], [
            mc("Vấn đề với gói hiện tại là gì?", ["It's too expensive.", "The signal is weak.", "It has no data."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "2", "About twenty gigabytes.", "Cô ấy dùng khoảng bao nhiêu GB mỗi tháng?", "NUMBER", ["20"], "twenty gigabytes."),
            true_false("The cheapest plan has enough data for her.", False, "\"That isn't enough for me.\"", "listening"),
            mc("Gói Smart có gì?", ["30 GB and unlimited calls", "5 GB and free texts", "unlimited data"], 0, "Theo hội thoại.", "listening"),
            mc("Ưu đãi khi ký hợp đồng 12 tháng?", ["The first month is free.", "A free phone.", "Double data."], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: vì sao cô ấy không ngại hợp đồng 12 tháng?", ["She has used the same company for five years.", "It's cheaper than wifi.", "She is moving soon."], 0, "Suy luận từ câu cuối.", "listening"),
        ]),
        reading("Quảng cáo gói cước", "VietMobile plans — choose the one that's right for you. Basic: 99,000 dong a month, 5 GB of data, 100 minutes of calls. "
                "Good enough if you mostly use wifi at home and at work. Smart: 199,000 a month, 30 GB, unlimited calls inside Vietnam. Our most popular "
                "plan — great for people who watch videos on the go. Max: 299,000 a month, unlimited data and calls, plus 5 GB to use abroad. "
                "All plans use our 5G network, which is as fast as most home internet in big cities. Contracts: if you sign a 12-month contract, your first "
                "month is free. Without a contract, prices are 10% higher, but you don't have to stay. Switching from another company? You can keep your "
                "number, and it only takes one day. Students under 25 get an extra 5 GB every month. Visit any VietMobile shop or sign up online in five minutes.", [
            mc("Gói Basic phù hợp với ai?", ["people who mostly use wifi", "people who watch videos", "people who travel abroad"], 0, "Theo quảng cáo.", "reading"),
            numbers(k + "3", "Smart is one hundred and ninety-nine thousand a month.", "Gói Smart giá bao nhiêu?", "NUMBER", ["199000", "199,000"], "199,000."),
            mc("Gói nào có dữ liệu dùng ở nước ngoài?", ["Max", "Smart", "Basic"], 0, "Theo quảng cáo.", "reading"),
            true_false("Without a contract, prices are the same.", False, "\"prices are 10% higher\"", "reading"),
            mc("Sinh viên dưới 25 tuổi được gì?", ["an extra 5 GB every month", "a free phone", "half price"], 0, "Theo quảng cáo.", "reading"),
        ]),
        speaking(["Five gigabytes isn't enough for me.", "Is the speed as good as my home wifi?", "Do I have to sign a contract?"]),
    ]))

# L5 The room is too small ---------------------------------------------------------------------------------
k = lesson("l5")
lessons.append(a2_lesson(
    "a2-w8-l5-the-room-is-too-small", "The room is too small",
    "Phàn nàn với lễ tân: phòng gia đình quá nhỏ, giường không đủ rộng; đề nghị đổi phòng lịch sự. Ngữ pháp: too / enough; trạng từ (politely, quickly); ôn G17.",
    [
        pronunciation("Nối /j/ /w/ và nhấn khi phàn nàn", "We booked a family room → /wi bʊk tə ˈfæməli ruːm/; too old → /tuː woʊld/; "
                      "Nhấn vấn đề: The room is TOO SMALL for FOUR people.", ["jw-link", "linking"], [
            connected_dictation(k + "1", "The bed is too old and too small.", "/ðə bed ɪz tuː woʊld ən tuː smɔːl/", "jw-link", "too old → /tuː woʊld/."),
            connected_dictation(k + "2", "We booked a family room.", "/wi bʊk tə ˈfæməli ruːm/", "linking", "booked a → /bʊk tə/."),
            heard(k + "1", "There isn't enough space for the kids.", ["There isn't enough space for the kids.", "There's enough space for the kids.", "There isn't any space for the kids."], 0, "isn't enough → /ˈɪzən təˈnʌf/.", "sound:linking"),
            stress(k + "1", "uncomfortable", ["un", "com", "for", "ta", "ble"], 1, "un-COM-for-ta-ble: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Phàn nàn phòng khách sạn", ["a2-complain", "a2-reservation", "a2-double-room", "a2-available", "a2-view", "a2-facilities",
                                                "a2-apologize", "a2-solution", "a2-satisfied", "a2-extra", "a2-pillow", "a2-blanket"], [
            mc("\"Is there another room available?\" nghĩa là gì?", ["Còn phòng nào khác trống không?", "Phòng này có gì?", "Phòng này giá bao nhiêu?"], 0, "available = còn trống.", "vocab:hotel"),
            mc("\"Can we have an extra bed?\" nghĩa là gì?", ["Cho chúng tôi thêm một giường được không?", "Giường này rộng không?", "Chúng tôi đổi giường được không?"], 0, "extra = thêm.", "vocab:hotel"),
            mc("\"I'm not satisfied\" nghĩa là gì?", ["Tôi không hài lòng.", "Tôi không mệt.", "Tôi không chắc."], 0, "satisfied = hài lòng.", "vocab:hotel"),
            mc("\"The manager apologized politely\" nghĩa là gì?", ["Quản lý xin lỗi rất lịch sự.", "Quản lý từ chối.", "Quản lý không nói gì."], 0, "apologize = xin lỗi; politely = lịch sự.", "vocab:hotel"),
        ]),
        grammar("Phàn nàn bằng too / enough và trạng từ",
                "The room is too small for four people. The bed isn't big enough. There aren't enough towels. "
                "Trạng từ: The receptionist answered quickly and politely. Ôn G17: We've just arrived. We've booked a family room.",
                "g24-comparison-adverbs", [
            fill("The room is ___ small for four people.", ["too"], "too + adj.", G24),
            fill("There aren't ___ towels for everyone.", ["enough"], "enough + danh từ.", G24),
            mc("The receptionist answered very ___.", ["politely", "polite", "politer"], 0, "Bổ nghĩa cho động từ → politely.", G24),
            mc("We ___ just arrived, and we're very tired.", ["'ve", "are", "did"], 0, "Ôn G17: have just + V3.", G17),
            error_correction("They fixed the air conditioner very quick.", 6, ["quickly"], "Bổ nghĩa cho động từ → quickly.", G24),
            reorder("The bed isn't big enough for two adults.", "adj + enough.", G24),
            translate("Phòng quá nhỏ cho gia đình chúng tôi.", ["The room is too small for our family.", "The room is too small for my family."], "too + adj + for.", G24),
        ]),
        listening(k, "Gọi lễ tân", [
            ("A", "Reception, good evening. How can I help you?"),
            ("B", "Hi, this is room 512. We've just arrived, and I'm afraid there's a problem with the room."),
            ("A", "I'm sorry to hear that. What's wrong?"),
            ("B", "We booked a family room for two adults and two children. But this room is too small for four people."),
            ("A", "Let me check your reservation. Yes, you booked a family room."),
            ("B", "There's only one double bed, and it isn't big enough for all of us. There aren't enough towels either."),
            ("A", "I do apologize. There must be a mistake. Our family rooms are on the seventh floor."),
            ("B", "Is one available tonight? The kids are very tired."),
            ("A", "Let me look. Yes, room 708 is free. It's bigger, and it has a view of the sea."),
            ("B", "That sounds perfect. Can someone help us with the bags?"),
            ("A", "Of course. A porter will come up in five minutes. And we'll send some extra pillows."),
            ("B", "Thank you. You've solved it very quickly."),
            ("A", "It's our mistake. Please enjoy a free breakfast tomorrow."),
        ], [
            numbers(k + "1", "Hi, this is room 512.", "Phòng ban đầu số mấy?", "NUMBER", ["512"], "five one two."),
            mc("Họ đặt loại phòng gì?", ["a family room", "a double room", "two single rooms"], 0, "Theo hội thoại.", "listening"),
            mc("Vấn đề của phòng là gì?", ["too small, one bed, not enough towels", "dirty and noisy", "no air conditioner"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "2", "Yes, room 708 is free.", "Phòng mới số mấy?", "NUMBER", ["708"], "seven oh eight."),
            mc("Khách sạn đền bù gì?", ["a free breakfast", "a free night", "a discount"], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: vì sao họ được đưa phòng sai?", ["The hotel made a mistake.", "They booked the wrong room.", "The family rooms were full."], 0, "\"It's our mistake.\"", "listening"),
        ]),
        reading("Email cảm ơn khách sạn", "Subject: Thank you — room 708, 12-15 July. Dear Manager, I'm writing to thank your team for our stay last week. When we "
                "arrived, we were given a double room which was too small for our family of four, and there weren't enough towels. I called reception, "
                "and the young receptionist, Ms Hanh, dealt with the problem very quickly and politely. Within twenty minutes we were in a family room "
                "on the seventh floor, which was big enough for everyone and had a wonderful view of the sea. The free breakfast the next morning was a "
                "kind surprise. The pool was clean, although it was a bit too crowded in the afternoons. Our children have already asked to come back "
                "next summer. Please also say thank you to the chef for the birthday cake. We'll definitely book with you again, and I've written a five-star review online. Best regards, Pham Thu Trang", [
            mc("Ai giải quyết vấn đề?", ["Ms Hanh, the receptionist", "the manager", "a porter"], 0, "Theo email.", "reading"),
            numbers(k + "3", "Within twenty minutes we were in a family room.", "Bao lâu thì họ chuyển phòng?", "NUMBER", ["20"], "twenty minutes."),
            mc("Phòng mới thế nào?", ["big enough with a sea view", "small but quiet", "on the first floor"], 0, "Theo email.", "reading"),
            mc("Điểm chưa tốt của hồ bơi?", ["too crowded in the afternoons", "dirty", "too cold"], 0, "Theo email.", "reading"),
            true_false("The family will not come back.", False, "\"We'll definitely book with you again\"", "reading"),
        ]),
        speaking(["The room is too small for four people.", "The bed isn't big enough.", "You've solved it very quickly."]),
    ]))

# L6 Weekend debate -----------------------------------------------------------------------------------------
k = lesson("l6")
lessons.append(a2_lesson(
    "a2-w8-l6-weekend-debate", "Weekend debate",
    "Tranh luận vui: cuối tuần ở thành phố hay về quê? Nêu ý kiến, so sánh, thuyết phục bạn. Ngữ pháp: as … as, too / enough; ôn G22 (If we…, we'll…).",
    [
        pronunciation("Ôn: nối âm khi tranh luận", "I don't agree → /aɪ doʊn təˈɡriː/ (t nối sang 'agree'); it isn't as → /ɪ tɪzən tæz/; "
                      "Nhấn ý đối lập: The city is FUN, but the countryside is RELAXING.", ["linking", "elision"], [
            connected_dictation(k + "1", "The city isn't as boring as you think.", "/ðə ˈsɪti ˈɪzən təz ˈbɔːrɪŋ əz jə θɪŋk/", "linking", "isn't as → /ˈɪzən təz/."),
            connected_dictation(k + "2", "I don't agree with you.", "/aɪ doʊn təˈɡriː wɪð juː/", "linking", "don't agree → /t/ nối sang 'agree'."),
            mc("\"The city is fun, but the countryside is relaxing.\" — từ nào được nhấn mạnh?", ["fun / relaxing", "city / but", "is / the"], 0, "Nhấn hai ý đối lập.", "stress:sentence"),
            stress(k + "1", "countryside", ["coun", "try", "side"], 0, "COUN-try-side: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Tranh luận", ["a2-in-my-opinion", "a2-point-of-view", "a2-disagree", "a2-for-me", "a2-on-the-other-hand", "a2-however",
                                  "a2-although", "a2-it-seems", "a2-prefer", "a2-i-m-not-sure", "a2-advantage", "a2-disadvantage"], [
            mc("\"On the other hand\" dùng để làm gì?", ["đưa ra mặt khác của vấn đề", "kết luận", "đồng ý"], 0, "on the other hand = mặt khác.", "vocab:debate"),
            mc("\"Although it's far, it's worth it\" nghĩa là gì?", ["Mặc dù xa, nhưng đáng đi.", "Vì xa nên không đi.", "Xa và không đáng."], 0, "although = mặc dù.", "vocab:debate"),
            mc("\"From my point of view\" nghĩa là gì?", ["theo quan điểm của tôi", "từ chỗ tôi đứng", "tôi đang nhìn"], 0, "point of view = quan điểm.", "vocab:debate"),
            mc("\"I'm not sure\" dùng khi nào?", ["khi còn phân vân", "khi chắc chắn", "khi tức giận"], 0, "I'm not sure = tôi không chắc.", "vocab:debate"),
        ]),
        grammar("So sánh để thuyết phục",
                "The countryside isn't as boring as you think. The city is too noisy to relax. There's enough time to go and come back. "
                "Ôn G22: If we go to the countryside, we'll sleep better. Ôn A1 G6: The city is more exciting, but the countryside is cheaper.",
                "g24-comparison-adverbs", [
            fill("The countryside isn't as boring ___ you think.", ["as"], "not as … as.", G24),
            fill("The city is too noisy ___ relax. (để)", ["to"], "too + adj + to V.", G24),
            mc("If we leave early, we ___ have enough time.", ["'ll", "are", "had"], 0, "Ôn G22: will.", G22),
            mc("The countryside is ___ than the city.", ["cheaper", "more cheap", "as cheap"], 0, "Ôn A1: cheaper.", G6),
            mc("Is the water ___ for swimming?", ["warm enough", "enough warm", "too enough"], 0, "Tính từ đứng trước enough: warm enough.", G24),
            reorder("Although it's far, the village is worth it.", "Although + mệnh đề, mệnh đề.", G24),
            translate("Thành phố không yên tĩnh bằng nông thôn.", ["The city isn't as quiet as the countryside.", "The city is not as quiet as the countryside."], "not as … as.", G24),
        ]),
        listening(k, "Cuối tuần đi đâu?", [
            ("A", "Honestly, the countryside is so boring. Let's stay in the city this weekend!"),
            ("B", "Boring? I don't agree. It isn't as boring as you think."),
            ("A", "There's nothing to do there. No cafés, no cinemas, no shopping."),
            ("B", "That's the point. The city is too noisy to relax. We've worked hard all week."),
            ("A", "But in the city, there's a new exhibition, and my favourite band is playing on Saturday."),
            ("B", "OK, that's a good point. On the other hand, the tickets are probably too expensive now."),
            ("A", "Actually, they're not. I've already checked. There are still some cheap ones."),
            ("B", "Hmm. What if we do both? If we leave on Saturday morning, we'll have enough time to swim in the river and come back for the concert."),
            ("A", "Is it close enough?"),
            ("B", "It's only an hour away. Although it's a long day, I think it's worth it."),
            ("A", "Fine. But if it rains, we'll stay in the city."),
            ("B", "Deal. And you're buying the coffee on the way!"),
        ], [
            mc("Lúc đầu Giang muốn làm gì?", ["stay in the city", "go to the countryside", "stay at home"], 0, "Theo hội thoại.", "listening"),
            mc("Lý do của người kia muốn về quê?", ["The city is too noisy to relax.", "Tickets are expensive.", "Her family lives there."], 0, "Theo hội thoại.", "listening"),
            true_false("The concert tickets are all expensive.", False, "\"There are still some cheap ones.\"", "listening"),
            mc("Họ thỏa thuận thế nào?", ["swim in the river in the morning and go to the concert", "stay in the countryside all weekend", "go to the exhibition only"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "It's only an hour away.", "Đi về quê mất bao lâu? (giờ)", "NUMBER", ["1"], "an hour."),
            mc("Suy luận: nếu trời mưa thì sao?", ["They'll stay in the city.", "They'll go anyway.", "They'll cancel the concert."], 0, "\"if it rains, we'll stay in the city\"", "listening"),
        ]),
        reading("Bài báo: thành phố hay nông thôn?", "City or countryside: where should you spend your weekend? More and more young people in Hanoi are spending their "
                "weekends in the countryside. \"The city is too crowded and too noisy,\" says Linh, 27. \"After a week in the office, I need fresh air.\" "
                "Villages near Ba Vi and Ninh Binh are close enough for a day trip, and homestays are cheaper than city hotels. "
                "However, not everyone agrees. \"The countryside isn't as exciting as people say,\" says Tuan, 30. \"There's not enough to do in the "
                "evening, and the roads are often busy on Sunday afternoon.\" He prefers concerts, exhibitions and new restaurants. "
                "Both have a point. If you want to relax, the countryside is probably better. If you want to meet friends and try new things, the "
                "city wins. Of course, the countryside isn't as convenient, and buses don't run very often. Our advice: do both, and leave early to avoid the traffic.", [
            mc("Linh nghĩ gì về thành phố?", ["too crowded and too noisy", "exciting", "cheap"], 0, "Theo bài báo.", "reading"),
            mc("Ưu điểm của homestay?", ["cheaper than city hotels", "closer to cafés", "more modern"], 0, "Theo bài báo.", "reading"),
            mc("Tuấn thích gì?", ["concerts, exhibitions and new restaurants", "swimming in rivers", "homestays"], 0, "Theo bài báo.", "reading"),
            true_false("Tuan thinks the countryside is very exciting.", False, "\"The countryside isn't as exciting as people say\"", "reading"),
            mc("Lời khuyên cuối bài?", ["do both and leave early", "always stay in the city", "never travel on Sunday"], 0, "Theo bài báo.", "reading"),
        ]),
        speaking(["The countryside isn't as boring as you think.", "The city is too noisy to relax.", "If we leave early, we'll have enough time."]),
    ]))

# L7 Feedback on a service ---------------------------------------------------------------------------------
k = lesson("l7")
lessons.append(a2_lesson(
    "a2-w8-l7-feedback-on-a-service", "Feedback on a service",
    "Góp ý với quản lý nhà hàng: món ngon nhưng phục vụ quá chậm; khen điều tốt, nói điều chưa tốt, đề xuất. Ngữ pháp: trạng từ cách thức, too / enough; ôn could (gợi ý).",
    [
        pronunciation("Ôn: nuốt âm và nối âm khi góp ý", "We waited for forty minutes → /wi ˈweɪtɪd fər ˈfɔːrti ˈmɪnɪts/; the food was excellent → /ðə fuːd wə ˈzeksələnt/; "
                      "just a little → /dʒʌs tə ˈlɪtəl/ (mất /t/ của just, nối sang a).", ["elision", "linking"], [
            connected_dictation(k + "1", "The food was excellent.", "/ðə fuːd wə ˈzeksələnt/", "linking", "was excellent → /wə ˈzeksələnt/."),
            connected_dictation(k + "2", "It was just a little slow.", "/ɪt wəz dʒʌs tə ˈlɪtəl sloʊ/", "elision", "just a → /dʒʌs tə/."),
            heard(k + "1", "The waiter spoke very politely.", ["The waiter spoke very politely.", "The waiter spoke very polite.", "The waiters spoke politely."], 0, "politely /pəˈlaɪtli/.", "sound:linking"),
            stress(k + "1", "excellent", ["ex", "cel", "lent"], 0, "EX-cel-lent: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Góp ý dịch vụ", ["a2-feedback", "a2-complaint", "a2-satisfied", "a2-quality", "a2-politely", "a2-clearly",
                                     "a2-patiently", "a2-extremely", "a2-portion", "a2-recommend", "a2-rating", "a2-reasonable"], [
            mc("\"Can I give you some feedback?\" nghĩa là gì?", ["Tôi góp ý một chút được không?", "Tôi trả tiền được không?", "Tôi gọi thêm món được không?"], 0, "feedback = góp ý.", "vocab:feedback"),
            mc("\"The portions were big\" nghĩa là gì?", ["Suất ăn rất lớn.", "Đĩa rất to.", "Bàn rất rộng."], 0, "portion = phần ăn.", "vocab:feedback"),
            mc("\"Extremely slow\" nghĩa là gì?", ["cực kỳ chậm", "hơi chậm", "nhanh"], 0, "extremely = cực kỳ.", "vocab:feedback"),
            mc("\"Reasonable prices\" là giá thế nào?", ["phải chăng", "rất cao", "miễn phí"], 0, "reasonable = hợp lý.", "vocab:feedback"),
        ]),
        grammar("Góp ý: trạng từ và too / enough",
                "Nói hành động diễn ra thế nào: The waiter explained the menu clearly. The food came too slowly. "
                "There weren't enough staff. Gợi ý (ôn G20): Maybe you could add another waiter on Friday evenings.",
                "g24-comparison-adverbs", [
            fill("The waiter explained the dishes very ___ (clear).", ["clearly"], "clear → clearly.", G24),
            fill("The food came too ___ (slow).", ["slowly"], "slow → slowly.", G24),
            mc("There weren't ___ staff on Friday evening.", ["enough", "too", "as"], 0, "enough + danh từ.", G24),
            mc("Maybe you ___ add another waiter at weekends.", ["could", "mustn't", "have"], 0, "Ôn G20: gợi ý → could.", G20),
            error_correction("The staff were very friendly and worked hardly.", 7, ["hard"], "hard là trạng từ bất quy tắc: worked hard (hardly = hầu như không).", G24),
            reorder("We waited too long for our main dishes.", "too long.", G24),
            translate("Nhân viên phục vụ rất lịch sự.", ["The staff served us very politely.", "The waiter was very polite.", "The staff were very polite."], "politely / polite.", G24),
        ]),
        listening(k, "Góp ý với quản lý nhà hàng", [
            ("A", "Good evening. Did you enjoy your dinner tonight?"),
            ("B", "The food was excellent, thank you. Can I give you some honest feedback?"),
            ("A", "Of course. We always want to improve."),
            ("B", "Well, the service was too slow. We waited forty minutes for our main dishes."),
            ("A", "I'm very sorry. We have a big group upstairs tonight, and there aren't enough staff."),
            ("B", "I understand. The waiter was very kind. She explained the menu clearly and apologized politely."),
            ("A", "That's good to hear. Anything else?"),
            ("B", "The music was a bit too loud. It was hard to talk."),
            ("A", "I'll turn it down. What did you think of the portions?"),
            ("B", "Big enough, and the prices are reasonable. The fish was cooked perfectly."),
            ("A", "Thank you. Do you have any suggestions?"),
            ("B", "Maybe you could tell customers about the wait when they order. Then they won't worry."),
            ("A", "That's a great idea. Please let me offer you dessert for free tonight."),
            ("B", "That's very kind. We'll definitely come back, and next time we'll bring our friends."),
            ("A", "Wonderful. Have a lovely evening, and thank you for your honest feedback."),
        ], [
            mc("Khách khen điều gì?", ["the food", "the music", "the speed"], 0, "\"The food was excellent\"", "listening"),
            numbers(k + "1", "We waited forty minutes for our main dishes.", "Họ chờ món chính bao nhiêu phút?", "NUMBER", ["40"], "forty minutes."),
            mc("Vì sao phục vụ chậm?", ["There's a big group and not enough staff.", "The chef was ill.", "The kitchen was closed."], 0, "Theo hội thoại.", "listening"),
            mc("Khách góp ý gì về nhạc?", ["too loud", "too quiet", "boring"], 0, "Theo hội thoại.", "listening"),
            mc("Đề xuất của khách?", ["tell customers about the wait when they order", "hire a new chef", "lower the prices"], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: khách có quay lại không?", ["Yes, definitely.", "No, never.", "Only for dessert."], 0, "\"We'll definitely come back.\"", "listening"),
        ]),
        reading("Đánh giá nhà hàng", "Review: Mekong Kitchen ★★★★☆. We went to Mekong Kitchen last Friday for my mother's birthday. The food was excellent: the "
                "grilled fish was cooked perfectly, and the portions were big enough for us to share. Prices are reasonable for the quality. "
                "The only problem was the service. The restaurant was extremely busy, and there weren't enough waiters, so we waited nearly forty "
                "minutes for our main dishes. Our waitress was very kind, though. She explained the menu clearly, checked on us often and apologized "
                "politely for the wait. When I gave the manager some feedback, he listened carefully and offered us free dessert. "
                "The staff were friendly and the dining room was clean. However, the music was a bit too loud for conversation, so we had to speak loudly. If you go at the weekend, book early and don't be in a hurry. On a weekday, I'm sure it's a five-star experience.", [
            mc("Họ đi ăn nhân dịp gì?", ["her mother's birthday", "a work party", "a wedding"], 0, "Theo bài đánh giá.", "reading"),
            mc("Vấn đề duy nhất là gì?", ["the slow service", "the food", "the prices"], 0, "Theo bài đánh giá.", "reading"),
            true_false("The waitress was rude.", False, "\"Our waitress was very kind\"", "reading"),
            mc("Quản lý đã làm gì?", ["listened carefully and offered free dessert", "gave a refund", "ignored the feedback"], 0, "Theo bài đánh giá.", "reading"),
            mc("Lời khuyên cho cuối tuần?", ["book early and don't be in a hurry", "go at lunchtime", "order only fish"], 0, "Theo bài đánh giá.", "reading"),
        ]),
        speaking(["The food was excellent, but the service was too slow.", "She explained the menu very clearly.", "Maybe you could tell customers about the wait."]),
    ]))

# L8 A farewell party ---------------------------------------------------------------------------------------
k = lesson("l8")
lessons.append(a2_lesson(
    "a2-w8-l8-a-farewell-party", "A farewell party",
    "Tiệc chia tay đồng nghiệp: phát biểu ngắn — đã làm việc cùng bao lâu, nhớ chuyện gì, cảm ơn và chúc. Ôn tổng hợp G15-G23.",
    [
        pronunciation("Ôn: phát biểu rõ ràng", "Nói chậm, nhấn từ quan trọng, ngắt ở dấu phẩy: We've WORKED together for FIVE YEARS, | and I'll MISS you. "
                      "Nối âm tự nhiên: thank you for everything → /ˈθæŋk jə fər ˈevriθɪŋ/.", ["linking", "contract"], [
            connected_dictation(k + "1", "We've worked together for five years.", "/wiːv wɜːrk təˈɡeðər fər faɪv jɪrz/", "contract", "We've worked → /wiːv wɜːrkt/."),
            connected_dictation(k + "2", "Thank you for everything.", "/ˈθæŋk jə fər ˈevriθɪŋ/", "weak", "you → /jə/, for → /fər/."),
            mc("\"We've worked together for five years, and I'll miss you.\" — nên ngắt hơi ở đâu?", ["sau 'years'", "sau 'We've'", "sau 'and'"], 0, "Ngắt ở dấu phẩy.", "stress:sentence"),
            stress(k + "1", "congratulations", ["con", "grat", "u", "la", "tions"], 3, "con-grat-u-LA-tions: nhấn âm trước -tions.", STRESS),
        ]),
        vocabulary("Tiệc chia tay", ["a1-colleague", "a2-support-verb", "a2-grateful", "a1-miss", "a2-keep-in-touch", "a2-toast",
                                     "a2-successful", "a2-career", "a2-proud", "a2-achieve", "a2-congratulations", "a2-memorable"], [
            mc("\"I'm grateful for your support\" nghĩa là gì?", ["Tôi biết ơn sự hỗ trợ của bạn.", "Tôi cần bạn hỗ trợ.", "Tôi đã hỗ trợ bạn."], 0, "grateful = biết ơn.", "vocab:farewell"),
            mc("\"Let's make a toast to Hien!\" nghĩa là gì?", ["Hãy nâng ly chúc Hiền!", "Hãy nướng bánh cho Hiền!", "Hãy tặng quà Hiền!"], 0, "make a toast = nâng ly chúc.", "vocab:farewell"),
            mc("\"Keep in touch!\" nghĩa là gì?", ["Giữ liên lạc nhé!", "Giữ gìn sức khỏe!", "Giữ bí mật nhé!"], 0, "keep in touch = giữ liên lạc.", "vocab:farewell"),
            mc("\"A memorable day\" là ngày thế nào?", ["đáng nhớ", "buồn", "bận rộn"], 0, "memorable = đáng nhớ.", "vocab:farewell"),
        ]),
        grammar("Ôn tổng hợp trong một bài phát biểu",
                "Đến nay (G18): We've worked together for five years. Hồi trước (G16): You used to sit next to me. Một kỷ niệm (G15): "
                "We were preparing a big event when the power went off. Tương lai (G22): If you come back to Hanoi, you'll always have a desk here. "
                "Người (G23): You're the person who taught me everything.",
                "g18-perfect-vs-past", [
            fill("We ___ (work) together since 2019.", ["have worked", "'ve worked"], "since → have worked.", G18),
            fill("You ___ ___ bring us cakes every Friday. (từng)", ["used to"], "used to.", G16),
            fill("We ___ (prepare) for a big event when the power went off.", ["were preparing"], "Bối cảnh → were preparing.", G15),
            mc("If you visit Hanoi, you ___ always have a place to stay.", ["'ll", "are", "would"], 0, "Ôn G22.", G22),
            mc("You're the person ___ taught me everything.", ["who", "which", "where"], 0, "Ôn G23: người → who.", G23),
            error_correction("I've never meet a kinder colleague.", 2, ["met"], "have + V3: met.", G17),
            translate("Cảm ơn chị đã giúp đỡ tôi nhiều như vậy.", ["Thank you for helping me so much.", "Thank you for all your help.", "Thanks for helping me so much."], "Thank you for + V-ing.", G21),
        ]),
        listening(k, "Phát biểu chia tay", [
            ("A", "I can't believe it's my last day! Will you say a few words, Mai?"),
            ("B", "Oh no, I've forgotten my notes. OK, I'll try. Everyone, can I have your attention?"),
            ("B", "Hien and I have worked together for five years. When I joined, I didn't know anything, and Hien was the person who taught me everything."),
            ("B", "She used to bring us cakes every Friday, and she always remembered everyone's birthday."),
            ("B", "I remember one day when we were preparing for a huge client event. Suddenly, the power went off."),
            ("B", "Everyone was panicking, but Hien calmly found candles and we finished the presentation by candlelight. The client loved it!"),
            ("A", "Ha! I'd forgotten that."),
            ("B", "Hien, we're very proud of you. Your new job in Singapore is a big step, and you'll be brilliant."),
            ("B", "If you ever come back to Hanoi, you'll always have a desk here. And please keep in touch."),
            ("B", "So, everyone, let's make a toast. To Hien!"),
            ("A", "Thank you so much, everyone. I'm really grateful. I'll miss you all, especially the Friday lunches."),
        ], [
            numbers(k + "1", "Hien and I have worked together for five years.", "Họ làm việc cùng nhau bao nhiêu năm?", "NUMBER", ["5"], "five years."),
            mc("Hiền từng làm gì mỗi thứ Sáu?", ["bring cakes", "organize meetings", "cook lunch"], 0, "Theo bài phát biểu.", "listening"),
            mc("Chuyện gì xảy ra khi chuẩn bị sự kiện?", ["The power went off.", "The client cancelled.", "It started to rain."], 0, "Theo bài phát biểu.", "listening"),
            mc("Hiền chuyển đi đâu?", ["Singapore", "Saigon", "Japan"], 0, "Theo bài phát biểu.", "listening"),
            true_false("Mai read her speech from her notes.", False, "\"I've forgotten my notes.\"", "listening"),
            mc("Suy luận: khách hàng nghĩ gì về bài thuyết trình dưới ánh nến?", ["They loved it.", "They were angry.", "They left early."], 0, "\"The client loved it!\"", "listening"),
        ]),
        reading("Thiệp chia tay", "Dear Hien, we can't believe you're leaving! For five years you have been the heart of our team. You used to arrive first every "
                "morning and leave last every evening, and you always had time to help. Do you remember the candlelight presentation? We still talk "
                "about it. You stayed calm while everyone else was panicking, and the client signed the biggest contract we've ever had. "
                "You're the colleague who taught us that problems are just puzzles. Singapore is lucky to have you. We know you'll do brilliantly, "
                "and we hope you'll find a team which is as noisy and as fun as ours. We will miss your laugh and your terrible jokes. The office won't be the same without you. If you're ever in Hanoi, the Friday lunch is always on us. "
                "Please send photos, eat lots of chicken rice and keep in touch! With love, Mai, Tuan, Linh, Nam and everyone in the marketing team", [
            mc("Hiền là người thế nào?", ["always helpful and calm", "often late", "very quiet"], 0, "Theo thiệp.", "reading"),
            mc("Kết quả của buổi thuyết trình dưới ánh nến?", ["the biggest contract they've ever had", "a cancelled event", "a new office"], 0, "Theo thiệp.", "reading"),
            mc("Câu nào Hiền đã dạy nhóm?", ["Problems are just puzzles.", "Always arrive late.", "Never use candles."], 0, "Theo thiệp.", "reading"),
            true_false("Hien used to arrive last every morning.", False, "\"arrive first every morning\"", "reading"),
            mc("Nếu Hiền quay lại Hà Nội thì sao?", ["The Friday lunch is free for her.", "She has to work.", "She will get a new desk."], 0, "\"the Friday lunch is always on us\"", "reading"),
        ]),
        speaking(["We've worked together for five years.", "You're the person who taught me everything.", "If you come back to Hanoi, you'll always have a desk here."]),
    ]))

# L9 Looking back: then and now --------------------------------------------------------------------------------
k = lesson("l9")
lessons.append(a2_lesson(
    "a2-w8-l9-then-and-now", "Looking back: then and now",
    "Trả lời phỏng vấn về cuộc sống mười năm trước và bây giờ: ngày xưa thế nào, đã thay đổi gì, ý kiến của bạn. Ôn tập toàn bộ A2.",
    [
        pronunciation("Ôn tập âm A2", "Tổng hợp: /ə/ yếu, was/were, I've/hasn't, nối âm, /j/ /w/, nuốt âm, gonna/wanna (nghe hiểu).", ["ə", "weak", "contract", "linking", "jw-link", "elision"], [
            connected_dictation(k + "1", "I used to live in a small town.", "/aɪ ˈjuːstə lɪ vɪ nə smɔːl taʊn/", "linking", "used to → /ˈjuːstə/; live in a → nối liền."),
            connected_dictation(k + "2", "Life has changed a lot since then.", "/laɪf həz tʃeɪndʒ də lɑːt sɪns ðen/", "elision", "changed a → /tʃeɪndʒ də/."),
            connected_dictation(k + "3", "I'm going to stay here for a few years.", "/aɪm ˈɡʌnə steɪ hɪr fər ə fjuː jɪrz/", "gonna", "gonna = going to (trong bài viết dùng going to).", spoken="I'm gonna stay here for a few years."),
            stress(k + "1", "technology", ["tech", "nol", "o", "gy"], 1, "tech-NOL-o-gy: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Ngày ấy và bây giờ", ["a2-in-the-past", "a2-these-days", "a2-decade", "a2-recently", "a2-at-that-time", "a2-since",
                                          "a2-smartphone", "a2-social-media", "a2-cost-of-living", "a2-traffic-jam", "a2-in-my-opinion", "a2-although"], [
            mc("\"A decade\" là bao lâu?", ["mười năm", "một trăm năm", "một năm"], 0, "decade = 10 năm.", "vocab:then-now"),
            mc("\"The cost of living\" là gì?", ["chi phí sinh hoạt", "giá nhà", "tiền lương"], 0, "cost of living = chi phí sống.", "vocab:then-now"),
            mc("\"These days\" nghĩa là gì?", ["ngày nay", "những ngày đó", "hôm kia"], 0, "these days = bây giờ.", "vocab:then-now"),
            mc("\"Although\" nghĩa là gì?", ["mặc dù", "bởi vì", "vì vậy"], 0, "although = mặc dù.", "vocab:then-now"),
        ]),
        grammar("Ôn tập toàn bộ A2",
                "Hồi trước (G16): I used to ride a bike to school. Kể (G15): I was studying when I got my first phone. Đến nay (G17-G18): "
                "I've lived in Hanoi since 2015. So sánh (G24): Life isn't as simple as before. Số lượng (G19): There are too many cars. "
                "Ý kiến + tương lai (G22): If prices keep rising, young people will leave the city.",
                "g24-comparison-adverbs", [
            fill("Ten years ago, I ___ ___ ride a bicycle everywhere. (từng)", ["used to"], "G16.", G16),
            fill("I ___ (live) in Hanoi since 2015.", ["have lived", "'ve lived"], "G18: since → have lived.", G18),
            mc("Life isn't ___ simple as it was ten years ago.", ["as", "so as", "than"], 0, "G24: not as … as.", G24),
            mc("There are too ___ cars in the city now.", ["many", "much", "few"], 0, "G19: cars → too many.", G19),
            mc("If prices keep rising, young people ___ move away.", ["will", "are", "would"], 0, "G22.", G22),
            error_correction("I was study at university when I got my first smartphone.", 2, ["studying"], "G15: was + V-ing.", G15),
            translate("Cuộc sống bây giờ bận rộn hơn trước nhiều.", ["Life is much busier now than before.", "Life is much busier than before.", "These days life is much busier than before."], "Ôn so sánh hơn.", G6),
        ]),
        listening(k, "Phỏng vấn: mười năm thay đổi", [
            ("A", "Thank you for meeting me. How has your life changed in ten years?"),
            ("B", "A lot! Ten years ago, I used to live in a small town in Thanh Hoa. I was studying to be a teacher."),
            ("A", "And now?"),
            ("B", "Now I work for a tech company in Hanoi. I've lived here since 2016."),
            ("A", "What's the biggest difference?"),
            ("B", "Technology. When I was a student, I didn't have a smartphone. Now I can't live without it."),
            ("A", "Is life better now?"),
            ("B", "In some ways. I earn more money, and I've travelled to five countries. But life isn't as relaxed as it was."),
            ("A", "Why not?"),
            ("B", "There are too many cars, and I spend too much time in traffic jams. And the cost of living has gone up a lot."),
            ("A", "What do you miss most?"),
            ("B", "My family and the quiet evenings. We used to sit outside and talk after dinner."),
            ("A", "And the future? Will you stay in Hanoi?"),
            ("B", "For a few years, yes. But if prices keep rising, I might move back home and work online."),
        ], [
            mc("Mười năm trước anh ấy sống ở đâu?", ["a small town in Thanh Hoa", "Hanoi", "abroad"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "I've lived here since 2016.", "Anh ấy sống ở Hà Nội từ năm nào?", "NUMBER", ["2016"], "since 2016."),
            mc("Thay đổi lớn nhất là gì?", ["technology", "the weather", "his family"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "2", "I've travelled to five countries.", "Anh ấy đã đến bao nhiêu nước?", "NUMBER", ["5"], "five countries."),
            true_false("He thinks life is more relaxed now.", False, "\"life isn't as relaxed as it was\"", "listening"),
            mc("Suy luận: điều gì có thể khiến anh ấy rời Hà Nội?", ["rising prices", "a new job abroad", "his wife"], 0, "Suy luận: \"if prices keep rising, I might move back home\".", "listening"),
        ]),
        reading("Bài báo: Hà Nội mười năm qua", "Hanoi: ten years of change. In the past ten years, Hanoi has changed more than in the fifty years before. "
                "A decade ago, most people used to get around by motorbike, and the first metro line was only a plan. Today, two metro lines are "
                "running, and thousands of people use them every day. The city has grown quickly: new apartment buildings have appeared in every "
                "district, and the population has risen to almost nine million. However, not everything is better. There are too many cars, and "
                "traffic jams are worse than before. Prices have gone up much faster than salaries, so many young people can't afford to buy a flat. "
                "Some older residents say the city isn't as friendly as it used to be. Still, most people we spoke to are positive. If the city "
                "keeps building parks and public transport, they say, the next ten years will be even better.", [
            mc("Mười năm trước, tuyến metro đầu tiên thế nào?", ["only a plan", "already running", "closed"], 0, "Theo bài báo.", "reading"),
            numbers(k + "3", "The population has risen to almost nine million.", "Dân số gần bao nhiêu triệu?", "NUMBER", ["9"], "nine million."),
            mc("Vì sao nhiều người trẻ không mua được nhà?", ["Prices have gone up faster than salaries.", "There are no flats.", "They prefer to rent."], 0, "Theo bài báo.", "reading"),
            true_false("Traffic jams are better than before.", False, "\"traffic jams are worse than before\"", "reading"),
            mc("Người dân nghĩ gì về tương lai?", ["Mostly positive, if the city builds parks and transport.", "Very negative.", "They don't care."], 0, "Theo bài báo.", "reading"),
        ]),
        speaking(["Ten years ago, I used to live in a small town.", "I've lived in Hanoi since 2016.", "Life isn't as relaxed as it was."]),
    ]))


def review_pool(weeks):
    """Self-contained grammar and sound items of weeks 5-7 for the end-of-A2
    test (this week's items are added by finish())."""
    items = []
    for week in weeks:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"week-{week}.json")
        bundle = json.load(open(path, encoding="utf-8"))
        for item in bundle["topics"][0]["lessons"]:
            for activity in item["activities"]:
                if activity["type"] not in ("GRAMMAR", "PRONUNCIATION"):
                    continue
                for exercise in activity["exercises"]:
                    if exercise.get("skillTag", "") not in ("reading", "listening", ""):
                        items.append(exercise)
    return items


# Checkpoint lesson: end-of-A2 test (weeks 5-8) --------------------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a2-w8-review", "title": "End-of-A2 test", "estimatedMinutes": 40,
    "description": "Bài kiểm tra cuối A2: 20 câu từ tuần 5-8 (số lượng, to V / V-ing, have to / mustn't, câu điều kiện, mệnh đề quan hệ, so sánh, âm) và một cuộc hội thoại dài với AI.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối A2",
        "instructionsVi": "20 câu ngẫu nhiên từ tuần 5-8, rồi một cuộc hội thoại 12 lượt với AI (không có gợi ý, có một trục trặc cần xử lý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để hoàn thành A2.",
        "scenarioSlug": "a2-w8-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "PRONUNCIATION"], "itemCount": 20, "speaking": True},
        "exercises": [
            fill("This coffee is too hot ___ drink. (để)", ["to"], "too + adj + to V.", G24),
            fill("Is the room big ___ for four people?", ["enough"], "adj + enough.", G24),
            mc("My new phone isn't ___ fast as my old one.", ["as", "so as", "than"], 0, "not as … as.", G24),
            mc("She speaks English very ___.", ["well", "good", "better"], 0, "good → well.", G24),
            mc("He drove ___ because the road was wet.", ["carefully", "careful", "more careful"], 0, "Trạng từ → carefully.", G24),
            fill("How ___ money do you need?", ["much"], "G19.", G19),
            mc("I enjoy ___ new places.", ["exploring", "to explore", "explore"], 0, "G21.", G21),
            mc("You ___ smoke in the hospital.", ["mustn't", "don't have to", "might"], 0, "G20.", G20),
            error_correction("She works very hardly every day.", 3, ["hard"], "hard (trạng từ) = chăm chỉ; hardly = hầu như không.", G24),
            reorder("The hotel wasn't as nice as the photos.", "not as + adj + as.", G24),
            translate("Phòng này không đủ rộng.", ["This room isn't big enough.", "This room is not big enough.", "The room isn't big enough."], "adj + enough.", G24),
            connected_dictation(k + "1", "It's too expensive for us.", "/ɪts tuː wɪkˈspensɪv fər ʌs/", "jw-link", "too expensive → chèn /w/."),
        ] + review_pool([5, 6, 7]),
    }],
})

# AI role-play (Task D13): one scenario per situation lesson.
ROLE_PLAYS = {
    "a2-w8-l1-comparing-options": "a2-w8-comparing-options",
    "a2-w8-l2-opinions-on-a-film": "a2-w8-opinions-on-a-film",
    "a2-w8-l3-negotiating-a-price": "a2-w8-negotiating-a-price",
    "a2-w8-l4-choosing-a-phone-plan": "a2-w8-choosing-a-phone-plan",
    "a2-w8-l5-the-room-is-too-small": "a2-w8-the-room-is-too-small",
    "a2-w8-l6-weekend-debate": "a2-w8-weekend-debate",
    "a2-w8-l7-feedback-on-a-service": "a2-w8-feedback-on-a-service",
    "a2-w8-l8-a-farewell-party": "a2-w8-a-farewell-party",
    "a2-w8-l9-then-and-now": "a2-w8-then-and-now",
}

finish(lessons, {
    "slug": "a2-week-8", "title": "Week 8 · Opinions and Review 2", "track": "CORE", "orderIndex": 8,
    "description": "So sánh lựa chọn, nêu ý kiến về phim, mặc cả, chọn gói cước, phàn nàn phòng khách sạn, tranh luận cuối tuần, góp ý dịch vụ, tiệc chia tay "
                   "và nhìn lại mười năm. Ngữ pháp: too / enough, (not) as … as, trạng từ; ôn tập toàn bộ A2. Kết thúc bằng bài kiểm tra cuối A2.",
    "icon": "scale", "emoji": "⚖️", "color": "slate",
}, ROLE_PLAYS)
