"""Authoring source for A2 Week 7 · Plans and People (Task D24).

Grammar: G22 first conditional + when / as soon as / unless · G23 relative
clauses who / which / that / where · spiral review of A1 G9 (will, going to)
and G14 (Let's). Joining sentences uses TRANSFORM and REORDER (spec §2.4).
Sounds: sentence stress for contrast · intonation in lists and offers.
Helpers: content/a1/lesson_kit.py (level A2).

Usage (from content/a2):
    python3 build_week7.py [--vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json]
Outputs: week-7.json, audio_manifest_week-7.tsv
"""
import os
import sys

sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: E402,F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week  # noqa: E402

start_week(
    7,
    dialogue_voices={"l1": "MF", "l2": "FM", "l3": "FF", "l4": "MF", "l5": "FM",
                     "l6": "FM", "l7": "MF", "l8": "MF", "l9": "MF"},
    reading_genres={"l1": "ARTICLE", "l2": "MESSAGE", "l3": "ARTICLE", "l4": "AD", "l5": "NOTICE",
                    "l6": "REVIEW", "l7": "PROFILE", "l8": "RULES", "l9": "EMAIL"},
    level="A2",
)

G9 = "grammar:g9-future"
G14 = "grammar:g14-imperatives-lets"
G22 = "grammar:g22-first-conditional"
G23 = "grammar:g23-relative-clauses"
CONTRAST = "stress:sentence"
INTONATION = "stress:intonation"
STRESS = "stress"
LESSON_MINUTES = 75
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


def stressed(key, sentence, options, correct, explanation):
    """Contrastive stress: which word does the speaker stress?"""
    return mc(f"Từ nào được nhấn mạnh nhất? — \"{sentence}\"", options, correct, explanation, CONTRAST,
              audio_url=audio(f"{key}-stress-s", sentence))


def intonation(key, sentence, rising, explanation):
    """Does the voice go up or down at the end?"""
    return mc(f"Cuối câu giọng đi lên hay xuống? — \"{sentence}\"", ["lên ↗", "xuống ↘"], 0 if rising else 1,
              explanation, INTONATION, audio_url=audio(f"{key}-into", sentence))


def a2_lesson(slug, title, description, activities):
    return {"slug": slug, "title": title, "description": description,
            "estimatedMinutes": LESSON_MINUTES, "activities": activities}


# L1 Planning a trip -----------------------------------------------------------------------------------
k = lesson("l1")
lessons.append(a2_lesson(
    "a2-w7-l1-planning-a-trip", "Planning a trip",
    "Lên kế hoạch đi Sa Pa cuối tuần, có tin bão: nếu trời mưa thì sao, khi đến thì làm gì, phương án dự phòng. Ngữ pháp: câu điều kiện loại 1, when / as soon as.",
    [
        pronunciation("Nhấn mạnh để đối lập", "Khi sửa thông tin hoặc so sánh, nhấn mạnh từ khác biệt: We're leaving on SATURDAY, not Sunday. "
                      "If it RAINS, we'll stay in; if it's SUNNY, we'll go hiking.", [], [
            stressed(k + "1", "We're leaving on Saturday, not Sunday.", ["leaving", "Saturday", "on"], 1, "Đối lập Saturday ↔ Sunday → nhấn Saturday."),
            stressed(k + "2", "I booked the train, not the bus.", ["booked", "train", "I"], 1, "Đối lập train ↔ bus."),
            intonation(k + "1", "Shall we take the train?", True, "Lời đề nghị dạng Yes/No → lên."),
            stress(k + "1", "itinerary", ["i", "tin", "er", "ar", "y"], 1, "i-TIN-er-ar-y: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Lên kế hoạch", ["a2-itinerary", "a2-plan-ahead", "a2-in-advance", "a2-forecast", "a2-storm", "a2-unless",
                                    "a2-as-soon-as", "a2-probably", "a2-definitely", "a2-postpone", "a2-make-it", "a2-arrange"], [
            mc("\"Unless it rains\" nghĩa là gì?", ["trừ khi trời mưa", "nếu trời mưa", "khi trời mưa"], 0, "unless = if … not.", G22),
            mc("\"Postpone the trip\" nghĩa là gì?", ["hoãn chuyến đi", "hủy chuyến đi", "đặt chuyến đi"], 0, "postpone = dời lại sau.", "vocab:plans"),
            mc("\"I can't make it on Friday\" nghĩa là gì?", ["Thứ Sáu tôi không đến được.", "Thứ Sáu tôi không làm được.", "Thứ Sáu tôi không có tiền."], 0, "make it = đến được.", "vocab:plans"),
            mc("\"As soon as we arrive\" nghĩa là gì?", ["ngay khi chúng ta đến", "trước khi đến", "nếu chúng ta đến"], 0, "as soon as = ngay khi.", G22),
        ]),
        grammar("Câu điều kiện loại 1; when / as soon as",
                "If + hiện tại đơn, S + will + V: If it rains, we'll visit the museum. Sau if / when / as soon as / unless KHÔNG dùng will. "
                "when = khi (chắc chắn xảy ra); as soon as = ngay khi; unless = trừ khi. Ôn A1: be going to cho kế hoạch đã định.",
                "g22-first-conditional", [
            fill("If it ___ (rain), we'll stay in the hotel.", ["rains"], "Sau if → hiện tại đơn: rains.", G22),
            fill("We'll call you as soon as we ___ (arrive).", ["arrive"], "Sau as soon as → hiện tại đơn.", G22),
            mc("If the train is late, we ___ miss the bus.", ["'ll", "are", "would"], 0, "Mệnh đề kết quả → will ('ll).", G22),
            mc("We'll go hiking ___ it rains.", ["unless", "if", "when"], 0, "trừ khi → unless.", G22),
            error_correction("If it snow tomorrow, we'll build a snowman.", 2, ["snows"], "Sau if → hiện tại đơn: it snows.", G22),
            transform("It might rain. We'll visit the market.", "Nối thành câu điều kiện với If", ["If it rains, we'll visit the market.", "We'll visit the market if it rains."], "If + hiện tại đơn, will + V.", G22),
            fill("We ___ ___ ___ take the night train. We booked it yesterday. (kế hoạch)", ["are going to"], "Ôn A1: kế hoạch đã định → be going to.", G9),
        ]),
        listening(k, "Kế hoạch đi Sa Pa", [
            ("A", "Sa Pa this weekend! But did you see the weather forecast?"),
            ("B", "Yes. It says there might be a storm on Saturday afternoon."),
            ("A", "Hmm. So what's our plan B?"),
            ("B", "If it rains on Saturday, we'll visit the market and the museum in town. They're both indoors."),
            ("A", "Good idea. And the trekking?"),
            ("B", "We'll do it on Sunday morning, unless the paths are too muddy."),
            ("A", "What time does the bus arrive?"),
            ("B", "At six in the morning. As soon as we arrive, we'll leave our bags at the homestay and have breakfast."),
            ("A", "Should we book the homestay now?"),
            ("B", "Yes. If we wait, it'll be full. It's a holiday weekend."),
            ("A", "OK, I'll book it tonight. What if the bus is cancelled because of the storm?"),
            ("B", "Then we'll postpone the trip. We can go next weekend instead."),
            ("A", "Fine. And when we get to the homestay, I want to try the famous hot pot."),
            ("B", "Me too. Let's ask the owner as soon as we arrive."),
        ], [
            mc("Dự báo nói gì?", ["There might be a storm on Saturday afternoon.", "It will be sunny all weekend.", "It will snow."], 0, "Theo hội thoại.", "listening"),
            mc("Nếu thứ Bảy mưa thì họ làm gì?", ["visit the market and the museum", "stay in bed", "go trekking"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "At six in the morning.", "Xe buýt đến lúc mấy giờ?", "TIME", ["6:00", "06:00"], "six in the morning."),
            true_false("They will go trekking even if the paths are muddy.", False, "\"unless the paths are too muddy\"", "listening"),
            mc("Nếu xe buýt bị hủy thì sao?", ["They'll go next weekend.", "They'll take a plane.", "They'll drive."], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: vì sao phải đặt homestay ngay?", ["It's a holiday weekend, so it might be full.", "It's cheaper today.", "The owner asked them."], 0, "Suy luận từ \"If we wait, it'll be full.\"", "listening"),
        ]),
        reading("Bài viết: lên kế hoạch cho chuyến đi núi", "How to plan a mountain weekend. A weekend in the mountains is a great escape from the city, but the "
                "weather can change quickly. Here's how to plan it well. Check the forecast three days before, and again the night before you leave. "
                "If there's a storm warning, postpone the trip. Mountain roads are dangerous in heavy rain. Book your homestay in advance, "
                "especially on holiday weekends. If you wait until the last minute, you'll probably sleep in a noisy hotel in town. "
                "Always have a plan B. If it rains, you can visit a local market, take a cooking class or just relax with a book. "
                "Pack layers. When the sun goes down, the temperature can drop ten degrees in an hour. Finally, tell someone your plans. "
                "If you get lost on a trek, help will come faster when people know where you are. "
                "And when you get home, share your photos and tips with friends who are planning the same trip.", [
            mc("Nên xem dự báo khi nào?", ["three days before and the night before", "only on the day", "one week before"], 0, "Theo bài viết.", "reading"),
            mc("Nếu có cảnh báo bão thì nên làm gì?", ["postpone the trip", "leave earlier", "take a bus"], 0, "Theo bài viết.", "reading"),
            mc("Nếu đặt phòng muộn thì sao?", ["You'll probably sleep in a noisy hotel.", "It will be cheaper.", "You can't go."], 0, "Theo bài viết.", "reading"),
            numbers(k + "2", "The temperature can drop ten degrees in an hour.", "Nhiệt độ có thể giảm bao nhiêu độ trong một giờ?", "NUMBER", ["10"], "ten degrees."),
            mc("Vì sao nên nói kế hoạch cho người khác?", ["Help will come faster if you get lost.", "They can join you.", "It's a rule."], 0, "Theo bài viết.", "reading"),
        ]),
        speaking(["If it rains on Saturday, we'll visit the museum.", "As soon as we arrive, we'll have breakfast.", "We'll go trekking unless the paths are muddy."]),
    ]))

# L2 Making suggestions ----------------------------------------------------------------------------------
k = lesson("l2")
lessons.append(a2_lesson(
    "a2-w7-l2-making-suggestions", "Making suggestions",
    "Góp ý chọn hoạt động ngày team-building: đưa gợi ý, nêu lý do bằng câu điều kiện, thống nhất. Ngữ pháp: Why don't we…? How about…? + If…, we'll…",
    [
        pronunciation("Ngữ điệu khi gợi ý và liệt kê", "Gợi ý: Why don't we go to the beach? ↘ (Wh- nhưng là gợi ý, thường xuống). How about a picnic? ↗. "
                      "Liệt kê: beach ↗, city ↗ or mountains ↘ — lên ở các mục, xuống ở mục cuối.", [], [
            intonation(k + "1", "How about a picnic?", True, "How about…? ngắn → thường lên."),
            mc("Đọc \"the beach, the city or the mountains\", giọng ở 'mountains' thế nào?", ["xuống ↘", "lên ↗"], 0, "Mục cuối danh sách → xuống.", INTONATION),
            stressed(k + "1", "I'd prefer the beach, not the city.", ["prefer", "beach", "city"], 1, "Đối lập beach ↔ city."),
            heard(k + "1", "Why don't we go on Friday?", ["Why don't we go on Friday?", "Why didn't we go on Friday?", "Why won't we go on Friday?"], 0, "don't we → /doʊnt wi/: t gần như mất.", "sound:elision"),
        ]),
        vocabulary("Gợi ý", ["a2-suggest", "a2-how-about", "a2-why-don-t-we", "a2-shall", "a2-fancy", "a2-instead-of",
                             "a2-it-depends", "a2-up-to-you", "a2-either", "a2-accept", "a2-refuse", "a2-option"], [
            mc("\"It's up to you\" nghĩa là gì?", ["Tùy bạn.", "Đến lượt bạn.", "Bạn lên trên đi."], 0, "up to you = tùy bạn quyết định.", "vocab:suggest"),
            mc("\"Do you fancy a coffee?\" nghĩa là gì?", ["Bạn có muốn uống cà phê không?", "Bạn có thích cà phê đắt không?", "Bạn có pha cà phê không?"], 0, "fancy = muốn (thân mật).", "vocab:suggest"),
            mc("\"Instead of the beach\" nghĩa là gì?", ["thay vì đi biển", "cùng với biển", "sau khi đi biển"], 0, "instead of = thay vì.", "vocab:suggest"),
            mc("\"It depends\" nghĩa là gì?", ["Còn tùy.", "Không sao.", "Chắc chắn rồi."], 0, "it depends = còn tùy (điều kiện).", "vocab:suggest"),
        ]),
        grammar("Gợi ý và nêu lý do",
                "Gợi ý: Why don't we + V? How about + V-ing? Let's + V (ôn A1). Shall we + V? Nêu lý do: If we go to the beach, everyone will relax. "
                "If we choose the city, people who don't swim will be happy.",
                "g22-first-conditional", [
            fill("How about ___ (go) to Ba Vi for the day?", ["going"], "How about + V-ing.", G22),
            fill("Why don't we ___ (book) a bus for everyone?", ["book"], "Why don't we + V nguyên mẫu.", G22),
            mc("If we ___ the city, there will be more restaurants.", ["choose", "will choose", "chose"], 0, "Sau if → hiện tại đơn.", G22),
            mc("___ go somewhere quiet this time.", ["Let's", "Let", "Let us to"], 0, "Ôn A1: Let's + V.", G14),
            error_correction("If we go to the beach, everybody are happy.", 8, ["will be"], "Kết quả → will be: everybody will be happy.", G22),
            reorder("Why don't we have a picnic by the lake?", "Why don't we + V…?", G22),
            translate("Nếu chúng ta đi sớm, chúng ta sẽ không bị kẹt xe.", ["If we leave early, we won't get stuck in traffic.", "If we go early, we won't be in a traffic jam.", "If we leave early, we won't be stuck in traffic."], "If + hiện tại đơn, won't + V.", G22),
        ]),
        listening(k, "Chọn chỗ cho ngày team-building", [
            ("A", "Any ideas for our team day? Half of us want the beach, and half want the city."),
            ("B", "How about Ba Vi? It's not the beach or the city, but it's close."),
            ("A", "Ba Vi? What can we do there?"),
            ("B", "There's a national park, a lake and some farms. If we go there, we'll only need an hour on the bus."),
            ("A", "That's true. The beach is three hours away."),
            ("C", "But some people want to swim. Is there anywhere to swim in Ba Vi?"),
            ("B", "There's a resort with a big pool. If we book early, we'll get a group price."),
            ("C", "And what about the people who don't like nature?"),
            ("B", "Why don't we have a cooking class at a farm? Everyone can do that."),
            ("A", "I like it. If it rains, the cooking class will be indoors anyway."),
            ("C", "OK, I'm happy with that. Shall we vote?"),
            ("A", "Good idea. Let's send a poll to the team today."),
            ("B", "And if most people say yes, I'll call the resort tomorrow."),
        ], [
            mc("Họ không thống nhất được giữa đâu?", ["the beach and the city", "Ba Vi and the beach", "two restaurants"], 0, "Theo hội thoại.", "listening"),
            mc("Đi Ba Vi mất bao lâu?", ["an hour", "three hours", "half an hour"], 0, "\"we'll only need an hour on the bus\"", "listening"),
            mc("Người muốn bơi có thể làm gì ở Ba Vi?", ["swim in a resort pool", "swim in the lake", "nothing"], 0, "Theo hội thoại.", "listening"),
            mc("Ý tưởng cho người không thích thiên nhiên?", ["a cooking class at a farm", "shopping in the city", "karaoke"], 0, "Theo hội thoại.", "listening"),
            true_false("They have already booked the resort.", False, "Họ sẽ gửi khảo sát trước.", "listening"),
            mc("Suy luận: vì sao lớp nấu ăn là lựa chọn tốt khi trời mưa?", ["It's indoors.", "It's free.", "It's short."], 0, "Suy luận: \"the cooking class will be indoors anyway\".", "listening"),
        ]),
        reading("Tin nhắn khảo sát của nhóm", "Hi everyone! We need to choose a place for our team day on 15 May. Here are three options. Option 1: Ba Vi. "
                "One hour by bus. We'll have a cooking class at a farm in the morning and swim at a resort in the afternoon. If we book before Friday, "
                "it'll cost 450,000 dong per person. Option 2: Do Son beach. Three hours by bus. We'll have lunch at a seafood restaurant and free "
                "time on the beach. It's more expensive (650,000) and we'll get home late. Option 3: Hanoi city tour. We'll visit the museum and the "
                "Old Quarter, which is great for people who don't like long journeys. It's the cheapest option (300,000), but if it's very hot, "
                "walking might not be much fun. Please vote by Wednesday. If two options get the same number of votes, the manager will decide. "
                "Why don't you add a comment if you have another idea?", [
            mc("Ngày team-building là ngày nào?", ["15 May", "15 March", "Friday"], 0, "\"on 15 May\"", "reading"),
            numbers(k + "1", "It'll cost four hundred and fifty thousand dong per person.", "Đi Ba Vi mỗi người bao nhiêu nếu đặt trước thứ Sáu?", "NUMBER", ["450000", "450,000"], "450,000."),
            mc("Lựa chọn nào rẻ nhất?", ["the Hanoi city tour", "Ba Vi", "Do Son beach"], 0, "300,000.", "reading"),
            mc("Nếu hai lựa chọn bằng phiếu?", ["The manager will decide.", "They'll vote again.", "They'll do both."], 0, "Theo tin nhắn.", "reading"),
            true_false("You have to vote by Friday.", False, "\"Please vote by Wednesday.\"", "reading"),
        ]),
        speaking(["How about going to Ba Vi?", "If we go there, we'll only need an hour on the bus.", "Why don't we have a cooking class?"]),
    ]))

# L3 Weather and plans ------------------------------------------------------------------------------------
k = lesson("l3")
lessons.append(a2_lesson(
    "a2-w7-l3-weather-and-plans", "Weather and plans",
    "Dự báo có giông chiều mai: đổi kế hoạch leo núi bằng câu điều kiện, đi sớm, mang gì theo. Ngữ pháp: if / when / as soon as / unless.",
    [
        pronunciation("Nhấn mạnh thời gian để đối lập", "Morning ↔ afternoon: Thunderstorms in the AFTERNOON, so let's go in the MORNING. "
                      "Nhấn từ mang thông tin mới.", [], [
            stressed(k + "1", "The storm is in the afternoon, not the morning.", ["storm", "afternoon", "is"], 1, "Đối lập afternoon ↔ morning."),
            stressed(k + "2", "Let's leave at five, not seven.", ["leave", "five", "Let's"], 1, "Đối lập five ↔ seven."),
            intonation(k + "1", "Shall we go tomorrow?", True, "Gợi ý dạng Yes/No → lên."),
            stress(k + "1", "temperature", ["tem", "per", "a", "ture"], 0, "TEM-per-a-ture: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Thời tiết", ["a2-forecast", "a2-storm", "a2-thunder", "a2-lightning", "a2-humid", "a2-mild",
                                 "a2-freezing", "a2-heat", "a2-clear", "a2-flood", "a2-typhoon", "a2-sunrise"], [
            mc("\"Thunder\" là gì?", ["sấm", "chớp", "mưa đá"], 0, "thunder = tiếng sấm.", "vocab:weather"),
            mc("\"It's very humid today\" nghĩa là gì?", ["Hôm nay trời rất nồm ẩm.", "Hôm nay trời rất lạnh.", "Hôm nay trời rất trong."], 0, "humid = ẩm.", "vocab:weather"),
            mc("\"A clear sky\" là trời thế nào?", ["quang đãng", "nhiều mây", "có sương"], 0, "clear = không mây.", "vocab:weather"),
            mc("\"Mild weather\" là thời tiết thế nào?", ["dễ chịu, không nóng không lạnh", "rất nóng", "rất lạnh"], 0, "mild = ôn hòa.", "vocab:weather"),
        ]),
        grammar("Nếu thời tiết… thì…",
                "If there's a storm, we'll stay at home. When the sun comes out, we'll go. As soon as it stops raining, I'll call you. "
                "We won't go unless the forecast is good. Nhớ: không dùng will sau if / when / as soon as / unless.",
                "g22-first-conditional", [
            fill("If there ___ (be) thunder, we'll come down the mountain.", ["is"], "Sau if → hiện tại đơn.", G22),
            fill("I'll call you as soon as the rain ___ (stop).", ["stops"], "as soon as + hiện tại đơn.", G22),
            mc("We won't go ___ the forecast is good.", ["unless", "if", "when"], 0, "trừ khi → unless.", G22),
            mc("When the sun ___ up, we'll start walking.", ["comes", "will come", "came"], 0, "Sau when → hiện tại đơn.", G22),
            error_correction("If it's sunny, we go to the lake.", 5, ["will go"], "Kết quả → will + V: we will go.", G22),
            transform("The storm will start at 2 p.m. We'll leave before that.", "Nối bằng before", ["We'll leave before the storm starts.", "We'll leave before the storm starts at 2 p.m."], "before + hiện tại đơn.", G22),
            translate("Nếu trời quá nóng, chúng ta sẽ ở nhà.", ["If it's too hot, we'll stay at home.", "If it is too hot, we will stay at home.", "We'll stay at home if it's too hot."], "If + hiện tại đơn, will + V.", G22),
        ]),
        listening(k, "Đổi kế hoạch vì dự báo", [
            ("A", "Have you seen the forecast? Thunderstorms tomorrow afternoon!"),
            ("B", "Oh no. We planned to climb Ham Lon mountain at eleven."),
            ("A", "If we start at eleven, we'll be on the top when the storm comes. That's dangerous."),
            ("B", "What if we leave earlier? If we start at six, we'll be back down by twelve."),
            ("A", "Six! That's early. But it might be the best idea."),
            ("B", "And it won't be so hot. It's been very humid this week."),
            ("A", "True. What should we bring?"),
            ("B", "Plenty of water, some snacks and raincoats. The forecast might be wrong."),
            ("A", "OK. And if it's raining when we wake up?"),
            ("B", "Then we won't go. Unless it's only a light shower. Let's check the sky at five thirty."),
            ("A", "Deal. I'll pick you up as soon as I'm ready."),
            ("B", "Don't be late! And when we come down, let's have pho at that place near the lake."),
            ("A", "That sounds perfect."),
            ("B", "And if the weather is good all day, we could visit the waterfall in the afternoon too."),
            ("A", "Let's decide when we see the sky. I'll bring my camera, just in case."),
        ], [
            mc("Dự báo nói gì?", ["thunderstorms tomorrow afternoon", "rain all day", "very cold weather"], 0, "Theo hội thoại.", "listening"),
            mc("Vì sao không nên bắt đầu lúc 11 giờ?", ["They'll be on the top when the storm comes.", "It's too early.", "The park opens at 12."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "If we start at six, we'll be back down by twelve.", "Họ định bắt đầu lúc mấy giờ?", "TIME", ["6:00", "06:00"], "six."),
            mc("Họ mang theo gì?", ["water, snacks and raincoats", "a tent", "only water"], 0, "Theo hội thoại.", "listening"),
            true_false("They will go even if it's raining heavily in the morning.", False, "\"Then we won't go.\"", "listening"),
            mc("Suy luận: vì sao mang áo mưa dù định về trước bão?", ["The forecast might be wrong.", "It's always cold.", "The mountain is wet."], 0, "Theo hội thoại.", "listening"),
        ]),
        reading("Bài báo: mùa mưa bão miền Trung", "Typhoon season in central Vietnam: what visitors should know. From September to December, central Vietnam "
                "often has heavy rain and typhoons. If you plan to visit Hue, Hoi An or Da Nang at this time, you should be ready to change your plans. "
                "Hoi An's Old Town floods almost every year. When the river rises, water can come into the streets, and shops close. Most floods last "
                "only one or two days. As soon as the water goes down, life returns to normal. Check the forecast every day, and book hotels that let "
                "you cancel for free. If a typhoon warning is announced, flights and trains might be cancelled, so keep an extra day in your plan. "
                "Unless you are with a local guide, don't go to the mountains during heavy rain. But don't worry too much: the rest of the year is "
                "usually sunny and mild, and many visitors say the rainy season is the best time to see the region without crowds.", [
            mc("Mùa mưa bão miền Trung thường từ khi nào?", ["September to December", "June to August", "January to March"], 0, "Theo bài báo.", "reading"),
            mc("Lũ thường kéo dài bao lâu?", ["one or two days", "two weeks", "a month"], 0, "Theo bài báo.", "reading"),
            mc("Lời khuyên về khách sạn?", ["book hotels that let you cancel for free", "book only in the mountains", "don't book"], 0, "Theo bài báo.", "reading"),
            true_false("You should go to the mountains during heavy rain with no guide.", False, "\"Unless you are with a local guide, don't go…\"", "reading"),
            mc("Ưu điểm của mùa mưa theo bài viết?", ["fewer crowds", "cheaper food", "better beaches"], 0, "\"without crowds\"", "reading"),
        ]),
        speaking(["If we start at six, we'll be back by twelve.", "We won't go unless the weather is OK.", "I'll pick you up as soon as I'm ready."]),
    ]))

# L4 Booking a tour ----------------------------------------------------------------------------------------
k = lesson("l4")
lessons.append(a2_lesson(
    "a2-w7-l4-booking-a-tour", "Booking a tour",
    "Đặt tour ở đại lý: tour muốn đi đã kín chỗ, hỏi tour khác bao gồm gì. Ngữ pháp: mệnh đề quan hệ which / that / where; If I book today, will…?",
    [
        pronunciation("Ngữ điệu khi đưa lựa chọn", "Would you like the morning tour ↗ or the afternoon tour ↘? — Câu hỏi lựa chọn: lên ở lựa chọn thứ nhất, xuống ở lựa chọn cuối.", [], [
            mc("\"Would you like a private tour or a group tour?\" — ở 'group tour' giọng thế nào?", ["xuống ↘", "lên ↗"], 0, "Lựa chọn cuối → xuống.", INTONATION),
            stressed(k + "1", "The boat tour, not the bus tour.", ["boat", "tour", "the"], 0, "Đối lập boat ↔ bus."),
            heard(k + "1", "It's a tour which includes lunch.", ["It's a tour which includes lunch.", "It's a tour with lunch included.", "Is it a tour which includes lunch?"], 0, "which includes → /wɪtʃ ɪnˈkluːdz/.", "sound:linking"),
            stress(k + "1", "included", ["in", "clu", "ded"], 1, "in-CLU-ded: nhấn âm giữa.", STRESS),
        ]),
        vocabulary("Đặt tour", ["a2-tour-guide", "a2-day-trip", "a2-pick-up-point", "a2-per-person", "a2-group", "a2-private",
                                "a2-cruise", "a2-transport", "a2-departure-time", "a2-duration", "a2-fully-booked", "a2-confirm"], [
            mc("\"Pick-up point\" là gì?", ["điểm đón", "điểm đến", "điểm dừng chân"], 0, "pick-up point = nơi xe đón.", "vocab:tour"),
            mc("\"800,000 per person\" nghĩa là gì?", ["800.000 mỗi người", "800.000 cả đoàn", "800.000 mỗi ngày"], 0, "per person = mỗi người.", "vocab:tour"),
            mc("\"A private tour\" là gì?", ["tour riêng", "tour đoàn", "tour miễn phí"], 0, "private = riêng.", "vocab:tour"),
            mc("\"What's the duration of the tour?\" hỏi gì?", ["Tour kéo dài bao lâu?", "Tour giá bao nhiêu?", "Tour khởi hành ở đâu?"], 0, "duration = thời lượng.", "vocab:tour"),
        ]),
        grammar("Mệnh đề quan hệ: which / that / where",
                "Dùng which / that cho vật: a tour which includes lunch. where cho nơi chốn: the village where they make silk. "
                "Nối câu: There's a boat tour. It goes to the caves. → There's a boat tour which goes to the caves. Không lặp 'it'.",
                "g23-relative-clauses", [
            fill("I'd like a tour ___ includes lunch. (cái mà)", ["which", "that"], "Vật → which / that.", G23),
            fill("We visited a village ___ people make silk.", ["where"], "Nơi chốn → where.", G23),
            mc("Is there a tour ___ leaves in the afternoon?", ["which", "who", "where"], 0, "Vật → which.", G23),
            mc("If I book today, ___ I get a discount?", ["will", "do", "am"], 0, "Ôn G22: câu hỏi kết quả → will.", G22),
            error_correction("This is the boat who goes to the caves.", 4, ["which"], "Vật → which / that, không dùng who.", G23),
            transform("There's a cooking class. It starts at nine.", "Nối bằng which", ["There's a cooking class which starts at nine.", "There's a cooking class that starts at nine."], "Thay 'It' bằng which.", G23),
            reorder("We stayed at a hotel which had a pool.", "N + which + V.", G23),
        ]),
        listening(k, "Ở đại lý du lịch", [
            ("A", "Hello! Where would you like to go?"),
            ("B", "Hi. I'd like to book the Ninh Binh day trip for Saturday. The one which visits Trang An."),
            ("A", "I'm sorry, Saturday is fully booked. It's a very popular tour."),
            ("B", "Oh no. Is there another tour which goes to Ninh Binh?"),
            ("A", "There's the Tam Coc tour. It's a boat trip through rice fields, and then you cycle to a pagoda where you can see the whole valley."),
            ("B", "That sounds nice. What's included?"),
            ("A", "Transport, a guide who speaks English, the boat ticket and lunch."),
            ("B", "How much is it per person?"),
            ("A", "Nine hundred thousand. If you book today, I'll give you ten percent off."),
            ("B", "And what time does it leave?"),
            ("A", "The bus picks you up at seven thirty at your hotel. You'll be back at six."),
            ("B", "Is there a tour which is shorter? My mother is coming, and she gets tired."),
            ("A", "There's a half-day option which skips the bike ride. It ends at two."),
            ("B", "Perfect. Two people for the half-day Tam Coc tour on Saturday, please."),
            ("A", "Great. I'll confirm it by email in a few minutes."),
        ], [
            mc("Tour Tràng An thứ Bảy thế nào?", ["fully booked", "cancelled", "too expensive"], 0, "\"Saturday is fully booked.\"", "listening"),
            mc("Tour Tam Cốc có gì?", ["a boat trip and a bike ride to a pagoda", "a cruise and a cave", "only a bus tour"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "Nine hundred thousand.", "Tour giá bao nhiêu mỗi người?", "NUMBER", ["900000", "900,000"], "900,000."),
            mc("Vì sao cô ấy chọn tour nửa ngày?", ["Her mother gets tired.", "It's cheaper.", "She has a meeting."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "2", "It ends at two.", "Tour nửa ngày kết thúc lúc mấy giờ?", "TIME", ["2:00", "14:00"], "at two."),
            mc("Suy luận: tour nửa ngày bỏ phần nào?", ["the bike ride", "the boat trip", "lunch"], 0, "\"which skips the bike ride\"", "listening"),
        ]),
        reading("Quảng cáo tour", "Discover Ninh Binh — tours from Hanoi. 1. Trang An classic (full day): a boat trip through caves which are thousands of years old, "
                "a visit to Hoa Lu, the old capital, and lunch at a restaurant where you can try goat meat. 900,000 dong per person. "
                "2. Tam Coc and Mua Cave (full day): a boat trip through rice fields, a bike ride and a climb of 500 steps to a viewpoint which has "
                "the best view in Ninh Binh. 950,000. 3. Tam Coc half-day: the boat trip only, for people who prefer a shorter day. Back in Hanoi by 2 p.m. "
                "650,000. All tours include transport, an English-speaking guide, tickets and water. Private tours are available for groups of four or more. "
                "If you book online at least three days in advance, you'll get 10% off. Children under 6 travel free. Departure: 7:30 a.m. from your hotel "
                "in the Old Quarter.", [
            mc("Tour nào có leo 500 bậc?", ["Tam Coc and Mua Cave", "Trang An classic", "Tam Coc half-day"], 0, "Theo quảng cáo.", "reading"),
            numbers(k + "3", "The half-day tour is six hundred and fifty thousand.", "Tour nửa ngày giá bao nhiêu?", "NUMBER", ["650000", "650,000"], "650,000."),
            mc("Tour riêng dành cho ai?", ["groups of four or more", "families with children", "everyone"], 0, "Theo quảng cáo.", "reading"),
            mc("Làm sao được giảm 10%?", ["book online at least three days in advance", "pay in cash", "bring a friend"], 0, "Theo quảng cáo.", "reading"),
            true_false("Children under 6 have to pay.", False, "\"Children under 6 travel free.\"", "reading"),
        ]),
        speaking(["Is there another tour which goes to Ninh Binh?", "It's a tour which includes lunch.", "If I book today, will I get a discount?"]),
    ]))

# L5 Describing people ------------------------------------------------------------------------------------
k = lesson("l5")
lessons.append(a2_lesson(
    "a2-w7-l5-describing-people", "Describing people",
    "Ra sân bay đón người chưa gặp bao giờ: tả ngoại hình, quần áo cho nhân viên thông tin. Ngữ pháp: mệnh đề quan hệ who / that; the one who…",
    [
        pronunciation("Nhấn để phân biệt người", "The woman in the RED coat, not the blue one. The TALL man with GLASSES. "
                      "who đọc nhẹ, nối với từ trước: the man who's → /ðə ˈmæ nuːz/.", [], [
            stressed(k + "1", "The woman in the red coat, not the blue one.", ["woman", "red", "coat"], 1, "Đối lập red ↔ blue."),
            stressed(k + "2", "She has short hair, not long.", ["has", "short", "hair"], 1, "Đối lập short ↔ long."),
            heard(k + "1", "I'm looking for a man who's wearing a cap.", ["I'm looking for a man who's wearing a cap.", "I'm looking for a man whose cap is red.", "I look for a man wearing a cap."], 0, "man who's → nối liền.", "sound:linking"),
            stress(k + "1", "appearance", ["ap", "pear", "ance"], 1, "ap-PEAR-ance: nhấn âm giữa.", STRESS),
        ]),
        vocabulary("Tả người", ["a2-appearance", "a2-slim", "a2-medium-height", "a2-curly", "a2-blond", "a2-bald",
                                "a2-beard", "a2-moustache", "a2-good-looking", "a2-in-his-thirties", "a2-look-like", "a2-tattoo"], [
            mc("\"Curly hair\" là tóc thế nào?", ["tóc xoăn", "tóc thẳng", "tóc ngắn"], 0, "curly = xoăn.", "vocab:people"),
            mc("\"He's bald\" nghĩa là gì?", ["Anh ấy bị hói.", "Anh ấy để râu.", "Anh ấy rất cao."], 0, "bald = hói.", "vocab:people"),
            mc("\"She looks like her mother\" nghĩa là gì?", ["Cô ấy trông giống mẹ.", "Cô ấy thích mẹ.", "Cô ấy đang tìm mẹ."], 0, "look like = trông giống.", "vocab:people"),
            mc("\"Medium height\" là gì?", ["chiều cao trung bình", "cân nặng trung bình", "tuổi trung niên"], 0, "medium height = không cao, không thấp.", "vocab:people"),
        ]),
        grammar("Mệnh đề quan hệ: who / that cho người",
                "Tả người bằng who / that: I'm looking for a woman who is wearing a red coat. She's the one who has curly hair. "
                "Nối câu: I have a colleague. She speaks Japanese. → I have a colleague who speaks Japanese. Không lặp she / he sau who.",
                "g23-relative-clauses", [
            fill("I'm looking for a woman ___ is carrying a big green suitcase.", ["who", "that"], "Người → who / that.", G23),
            fill("He's the man ___ has a beard and glasses.", ["who", "that"], "Người → who / that.", G23),
            mc("She's the one ___ is talking on the phone.", ["who", "which", "where"], 0, "Người → who.", G23),
            mc("The person ___ I'm meeting is from Singapore.", ["that", "where", "which"], 0, "Người (tân ngữ) → that / who.", G23),
            error_correction("She's the girl which won the competition.", 3, ["who"], "Người → who.", G23),
            transform("I have a friend. He works at the airport.", "Nối bằng who", ["I have a friend who works at the airport.", "I have a friend that works at the airport."], "Thay 'He' bằng who.", G23),
            reorder("Is that the man who sent you the email?", "the man + who + V…", G23),
        ]),
        listening(k, "Đón khách ở sân bay", [
            ("A", "Hello. Can I help you find someone?"),
            ("B", "Yes, please. I'm meeting a visitor from Australia, but I've never met her. Her flight landed twenty minutes ago."),
            ("A", "What does she look like?"),
            ("B", "Her colleague says she's a woman who's in her fifties, quite tall, with short grey hair."),
            ("A", "There are a lot of people here. Do you know what she's wearing?"),
            ("B", "A red jacket, I think. And she has a big green suitcase."),
            ("A", "Hmm. Is that her? The woman who's standing near the café?"),
            ("B", "No, that woman has long blond hair. Mine has short hair."),
            ("A", "What about the lady who's talking to the taxi driver?"),
            ("B", "Maybe! She has a red jacket, but I can't see the suitcase."),
            ("A", "I can make an announcement if you like. What's her name?"),
            ("B", "Karen White. Oh wait, the woman who's in the red jacket is waving at me. She's seen my sign with her name!"),
            ("A", "Great. She found you first."),
            ("B", "Thank you for your help! I'll go and say hello."),
            ("A", "You're welcome. The taxis which go to the city are outside exit B."),
        ], [
            mc("Khách đến từ đâu?", ["Australia", "Singapore", "England"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "Her flight landed twenty minutes ago.", "Máy bay hạ cánh bao nhiêu phút trước?", "NUMBER", ["20"], "twenty minutes."),
            mc("Khách trông thế nào?", ["tall, in her fifties, with short grey hair", "young with long blond hair", "short with curly hair"], 0, "Theo hội thoại.", "listening"),
            true_false("The woman near the café is Karen.", False, "Người đó tóc vàng dài.", "listening"),
            mc("Cuối cùng ai tìm thấy ai?", ["Karen found him first.", "He found Karen near the café.", "The staff found Karen."], 0, "\"She found you first.\"", "listening"),
            mc("Suy luận: vì sao Karen tìm được anh ấy?", ["She saw her name on his sign.", "She knew his face.", "Someone told her."], 0, "Suy luận: \"She's seen my sign with her name!\"", "listening"),
        ]),
        reading("Thông báo tìm người thân", "Missing person notice — please help. Our grandfather, Mr Pham Van Long, went out for a walk near West Lake on "
                "Sunday morning and has not come home. He is 78 years old and he sometimes forgets things. He is a man who is quite short and slim, "
                "with white hair and a thin moustache. He wears glasses with black frames. When he left, he was wearing a blue shirt, grey trousers "
                "and brown sandals, and he was carrying a small radio which he always takes with him. He speaks only Vietnamese. He likes to sit in "
                "parks where old people play chess, so he might be near a park or a pagoda. If you see a man who looks like this, please stay with "
                "him and call his grandson, Minh, on 0912 345 678, or call the police. Please don't give him food unless he asks, because he has "
                "diabetes. Thank you for your help.", [
            mc("Ông Long bao nhiêu tuổi?", ["78", "87", "68"], 0, "Theo thông báo.", "reading"),
            mc("Ông Long trông thế nào?", ["short and slim, with white hair and a moustache", "tall with a beard", "bald with glasses"], 0, "Theo thông báo.", "reading"),
            mc("Ông mang theo gì?", ["a small radio", "a phone", "a newspaper"], 0, "Theo thông báo.", "reading"),
            mc("Ông thường ngồi ở đâu?", ["in parks where old people play chess", "in cafés", "at the market"], 0, "Theo thông báo.", "reading"),
            true_false("Mr Long speaks English.", False, "\"He speaks only Vietnamese.\"", "reading"),
        ]),
        speaking(["I'm looking for a woman who's wearing a red jacket.", "She's the one who has short grey hair.", "Is that the man who sent you the email?"]),
    ]))

# L6 Recommending places ---------------------------------------------------------------------------------
k = lesson("l6")
lessons.append(a2_lesson(
    "a2-w7-l6-recommending-places", "Recommending places",
    "Gợi ý cho khách du lịch chỉ có một ngày và không thích chỗ đông: quán cà phê, công viên, bảo tàng. Ngữ pháp: where / which; If you like…, you'll love…",
    [
        pronunciation("Ngữ điệu khi liệt kê gợi ý", "You could visit the museum ↗, the lake ↗ and the Old Quarter ↘. Nhấn từ mới khi so sánh: It's QUIET, not crowded.", [], [
            mc("Liệt kê 'the museum, the lake and the market' — ở 'the lake' giọng thế nào?", ["lên ↗", "xuống ↘"], 0, "Mục chưa phải cuối → lên.", INTONATION),
            stressed(k + "1", "Go in the morning, not the afternoon.", ["Go", "morning", "the"], 1, "Đối lập morning ↔ afternoon."),
            heard(k + "1", "There's a cafe where you can see the lake.", ["There's a cafe where you can see the lake.", "There's a cafe which you can see the lake.", "There was a cafe where you can see the lake."], 0, "where you → /wer juː/.", "sound:linking"),
            stress(k + "1", "recommend", ["rec", "om", "mend"], 2, "rec-om-MEND: nhấn âm cuối.", STRESS),
        ]),
        vocabulary("Gợi ý địa điểm", ["a2-recommend", "a2-worth", "a2-local", "a2-sight", "a2-historic", "a2-ancient",
                                      "a2-crowded", "a2-entrance", "a2-admission", "a2-queue", "a2-souvenir", "a2-explore"], [
            mc("\"It's worth a visit\" nghĩa là gì?", ["Đáng ghé thăm.", "Tốn tiền vào cửa.", "Không nên đến."], 0, "worth = đáng.", "vocab:places"),
            mc("\"Admission is free\" nghĩa là gì?", ["Vào cửa miễn phí.", "Tự do đi lại.", "Không cần đặt chỗ."], 0, "admission = phí vào cửa.", "vocab:places"),
            mc("\"There's always a long queue\" nghĩa là gì?", ["Lúc nào cũng có hàng dài.", "Lúc nào cũng đóng cửa.", "Lúc nào cũng vắng."], 0, "queue = hàng người chờ.", "vocab:places"),
            mc("\"An ancient temple\" là gì?", ["ngôi đền cổ", "ngôi đền mới", "ngôi đền lớn"], 0, "ancient = rất cổ.", "vocab:places"),
        ]),
        grammar("Giới thiệu nơi chốn: where / which; If you like…",
                "where cho nơi chốn: a café where you can see the lake. which / that cho vật: a museum which is free on Mondays. "
                "Gợi ý bằng câu điều kiện: If you like history, you'll love the Temple of Literature. If you go early, it won't be crowded.",
                "g23-relative-clauses", [
            fill("There's a park ___ old people play chess.", ["where"], "Nơi chốn → where.", G23),
            fill("Try the coffee shop ___ is on the top floor.", ["which", "that"], "Vật → which / that.", G23),
            mc("If you like history, you ___ love this museum.", ["'ll", "are", "would"], 0, "Ôn G22: will.", G22),
            mc("It's a street ___ you can buy cheap souvenirs.", ["where", "which", "who"], 0, "Nơi chốn → where.", G23),
            error_correction("This is the museum who has free entrance on Mondays.", 4, ["which"], "Vật → which / that.", G23),
            transform("I know a small café. You can see the lake from there.", "Nối bằng where", ["I know a small café where you can see the lake."], "from there → where.", G23),
            translate("Nếu bạn đi sớm, sẽ không đông người.", ["If you go early, it won't be crowded.", "If you go early, it will not be crowded."], "If + hiện tại đơn, won't.", G22),
        ]),
        listening(k, "Khách du lịch hỏi đường đi chơi", [
            ("A", "Hi! I have one day in Hanoi. What should I see? But I don't really like crowded places."),
            ("B", "OK. If you like quiet places, you'll love the Temple of Literature in the early morning. It opens at eight."),
            ("A", "Is it busy?"),
            ("B", "After ten, there are lots of school groups. If you go at eight, it'll be peaceful."),
            ("A", "Great. What about lunch?"),
            ("B", "There's a small restaurant near the temple where they make the best bun cha. It's a place which only locals know."),
            ("A", "Perfect. And in the afternoon?"),
            ("B", "Have you heard of the Women's Museum? It's a museum which tells the stories of Vietnamese women. It's never crowded."),
            ("A", "That sounds interesting. And the evening?"),
            ("B", "The Old Quarter is very busy at night, so I'd recommend a café where you can watch the sunset over West Lake."),
            ("A", "Is it far?"),
            ("B", "About fifteen minutes by taxi. If you take a motorbike taxi, it'll be quicker."),
            ("A", "Thank you so much. You've planned my whole day!"),
        ], [
            mc("Văn Miếu mở cửa lúc mấy giờ?", ["eight", "ten", "seven"], 0, "\"It opens at eight.\"", "listening"),
            mc("Vì sao nên đến sớm?", ["After ten, there are lots of school groups.", "It's cheaper.", "It closes at noon."], 0, "Theo hội thoại.", "listening"),
            mc("Bảo tàng gợi ý buổi chiều là gì?", ["the Women's Museum", "the History Museum", "the Army Museum"], 0, "Theo hội thoại.", "listening"),
            mc("Buổi tối nên đi đâu?", ["a café by West Lake", "the Old Quarter", "a night market"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "About fifteen minutes by taxi.", "Đi taxi mất khoảng bao lâu?", "NUMBER", ["15"], "fifteen minutes."),
            mc("Suy luận: vì sao không gợi ý Phố Cổ buổi tối?", ["It's very busy, and the tourist doesn't like crowds.", "It's closed at night.", "It's too far."], 0, "Suy luận từ hội thoại.", "listening"),
        ]),
        reading("Bài đánh giá: quán cà phê ven hồ", "Review: Lake View Café ★★★★★. If you're looking for a quiet place where you can escape the noise of the city, "
                "this is it. It's a small café which is on the third floor of an old house, so you need to climb some narrow stairs. "
                "The reward is a balcony where you can watch the sunset over West Lake. I went on a Tuesday evening, and there were only a few other "
                "customers. The egg coffee, which is their speciality, was rich and not too sweet. They also have fruit juices and a few cakes which "
                "they make every morning. The owner, who used to be an English teacher, was very friendly and gave me tips for my trip. "
                "If you go at the weekend, it might be busier, so arrive before five. Prices are reasonable: a coffee costs 45,000 dong. "
                "The café closes at ten, and it's closed on Mondays. It's worth the climb!", [
            mc("Quán cà phê ở đâu?", ["on the third floor of an old house", "next to the market", "on a boat"], 0, "Theo bài đánh giá.", "reading"),
            mc("Ở ban công có thể làm gì?", ["watch the sunset over West Lake", "eat dinner", "read books"], 0, "Theo bài đánh giá.", "reading"),
            mc("Món đặc biệt của quán?", ["egg coffee", "fruit juice", "cake"], 0, "\"The egg coffee, which is their speciality\"", "reading"),
            true_false("The owner used to be an English teacher.", True, "\"who used to be an English teacher\"", "reading"),
            mc("Cuối tuần nên đến khi nào?", ["before five", "after seven", "at noon"], 0, "Theo bài đánh giá.", "reading"),
        ]),
        speaking(["If you like quiet places, you'll love the Temple of Literature.", "There's a café where you can watch the sunset.", "It's a museum which is never crowded."]),
    ]))

# L7 Introducing your team --------------------------------------------------------------------------------
k = lesson("l7")
lessons.append(a2_lesson(
    "a2-w7-l7-introducing-your-team", "Introducing your team",
    "Giới thiệu đội nhóm cho quản lý mới, kể cả hai người đang làm ở nhà: ai làm gì, ai phụ trách gì. Ngữ pháp: who / that / which; ôn hiện tại hoàn thành.",
    [
        pronunciation("Nhấn tên và vai trò", "Khi giới thiệu, nhấn tên và công việc: This is HOA, who's in charge of SALES. "
                      "who's, who has → /huːz/, nối với từ trước.", [], [
            stressed(k + "1", "Nam does the design, not the coding.", ["Nam", "design", "does"], 1, "Đối lập design ↔ coding."),
            heard(k + "1", "This is Hoa, who's in charge of sales.", ["This is Hoa, who's in charge of sales.", "This is Hoa, whose charge is sales.", "This is Hoa. She's in charge of sales."], 0, "who's → /huːz/.", "sound:linking"),
            intonation(k + "1", "Have you met everyone yet?", True, "Yes/No → lên."),
            stress(k + "1", "colleague", ["col", "league"], 0, "COL-league: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Đội nhóm", ["a2-teammate", "a2-role", "a2-in-charge-of", "a2-expert", "a2-experienced", "a2-newcomer",
                                "a2-join", "a2-work-closely-with", "a2-contact-person", "a2-skilled", "a2-department", "a2-responsible"], [
            mc("\"Contact person\" là ai?", ["người liên hệ", "người quản lý", "khách hàng"], 0, "contact person = người cần liên hệ.", "vocab:team"),
            mc("\"Newcomer\" là ai?", ["người mới đến", "người sắp nghỉ", "người lớn tuổi"], 0, "newcomer = thành viên mới.", "vocab:team"),
            mc("\"He's an expert in data\" nghĩa là gì?", ["Anh ấy là chuyên gia dữ liệu.", "Anh ấy mới học dữ liệu.", "Anh ấy ghét dữ liệu."], 0, "expert = chuyên gia.", "vocab:team"),
            mc("\"She's responsible for training\" nghĩa là gì?", ["Cô ấy phụ trách đào tạo.", "Cô ấy đang được đào tạo.", "Cô ấy không thích đào tạo."], 0, "responsible for = chịu trách nhiệm.", "vocab:team"),
        ]),
        grammar("Giới thiệu người bằng who",
                "This is Linh, who joined last month. Nam is the person who designs our app. Tuan is someone that you can ask about IT. "
                "Vật / dự án: the project which we started in March. Ôn: She has worked here since 2019.",
                "g23-relative-clauses", [
            fill("Linh is the person ___ answers customer emails.", ["who", "that"], "Người → who / that.", G23),
            fill("This is the app ___ we built last year.", ["which", "that"], "Vật → which / that.", G23),
            mc("Ask Tuan. He's the one ___ knows everything about IT.", ["who", "which", "where"], 0, "Người → who.", G23),
            mc("Hoa ___ in the team since 2019.", ["has been", "is", "was being"], 0, "Ôn G18: since → has been.", "grammar:g18-perfect-vs-past"),
            error_correction("Mai is the designer which made our logo.", 4, ["who"], "Người → who.", G23),
            transform("This is Duc. He started on Monday.", "Nối bằng who", ["This is Duc, who started on Monday.", "This is Duc who started on Monday."], "Thay 'He' bằng who.", G23),
            reorder("She's the person who you should ask about holidays.", "the person + who + S + V.", G23),
        ]),
        listening(k, "Giới thiệu nhóm cho sếp mới", [
            ("A", "Hi! I'm Mark, the new manager. Can you tell me about the team?"),
            ("B", "Of course. Welcome! I'm Thu. I'm the person who plans our marketing campaigns."),
            ("A", "Nice to meet you, Thu. Who's that?"),
            ("B", "That's Hoa, who's in charge of sales. She's been here the longest, since 2018."),
            ("A", "And the man with the headphones?"),
            ("B", "That's Nam. He designs everything which customers see: the website, the app and the posters."),
            ("A", "Great. I was told there are six people. Where are the others?"),
            ("B", "Two people are working from home today. Tuan is the one who looks after our data. He's very quiet but brilliant."),
            ("A", "And the sixth person?"),
            ("B", "That's Linh, who joined last month. She answers customer emails. She's working from home because her son is ill."),
            ("A", "Who should I talk to if I have questions about our clients?"),
            ("B", "Hoa. She's the person who knows every client personally."),
            ("A", "Thanks, Thu. That's really helpful."),
            ("B", "You're welcome. If you like, I'll set up a video call with Tuan and Linh this afternoon."),
            ("A", "Great idea. As soon as they're free, let's do it."),
        ], [
            mc("Thu làm gì?", ["plans marketing campaigns", "is in charge of sales", "designs the app"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "She's been here the longest, since 2018.", "Hoa làm ở đây từ năm nào?", "NUMBER", ["2018"], "since 2018."),
            mc("Nam thiết kế những gì?", ["the website, the app and the posters", "only the website", "the data reports"], 0, "Theo hội thoại.", "listening"),
            true_false("Tuan is in the office today.", False, "Tuấn làm ở nhà hôm nay.", "listening"),
            mc("Vì sao Linh làm ở nhà?", ["Her son is ill.", "She's new.", "She lives far away."], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: nhóm có bao nhiêu người kể cả Thu?", ["six", "five", "four"], 0, "Suy luận: \"there are six people\".", "listening"),
        ]),
        reading("Trang giới thiệu nhóm", "Meet the Digital Team. Thu Nguyen — Marketing. Thu is the person who plans our campaigns. Before she joined us in 2020, "
                "she worked for a travel magazine. Hoa Tran — Sales. Hoa has been with the company since 2018. She is the person who you should call "
                "if you have a question about prices or contracts. Nam Le — Design. Nam designs the website and the app which our customers use every "
                "day. He has won two design awards. Tuan Pham — Data. Tuan is an expert who turns numbers into useful reports. He usually works from "
                "home on Mondays and Fridays. Linh Vo — Customer Support. Linh joined last month. She answers the emails which come from our "
                "customers, and she speaks English and Korean. Mark Brown — Manager. Mark, who started this week, has managed teams in Singapore "
                "and Bangkok. If you have a question and you don't know who to ask, Mark is happy to help.", [
            mc("Trước đây Thu làm ở đâu?", ["a travel magazine", "a bank", "a design company"], 0, "Theo trang giới thiệu.", "reading"),
            mc("Hỏi về giá và hợp đồng thì gọi ai?", ["Hoa", "Nam", "Linh"], 0, "Theo trang giới thiệu.", "reading"),
            numbers(k + "2", "He has won two design awards.", "Nam đã giành bao nhiêu giải thiết kế?", "NUMBER", ["2"], "two awards."),
            mc("Linh nói những ngôn ngữ nào?", ["English and Korean", "English and Japanese", "only English"], 0, "Theo trang giới thiệu.", "reading"),
            true_false("Mark has managed teams in other countries.", True, "\"has managed teams in Singapore and Bangkok\"", "reading"),
        ]),
        speaking(["This is Hoa, who's in charge of sales.", "Nam is the person who designs our app.", "Linh, who joined last month, answers customer emails."]),
    ]))

# L8 Explaining how something works ----------------------------------------------------------------------
k = lesson("l8")
lessons.append(a2_lesson(
    "a2-w7-l8-explaining-how-something-works", "Explaining how something works",
    "Hướng dẫn đồng nghiệp dùng hệ thống phòng họp mới và xử lý khi màn hình không lên: nút nào làm gì, nếu… thì…. Ngữ pháp: which / that; if / when + mệnh lệnh.",
    [
        pronunciation("Nhấn để hướng dẫn rõ", "Nhấn từ quan trọng: Press the GREEN button, not the red one. HOLD it for three SECONDS. "
                      "Câu mệnh lệnh có ngữ điệu xuống.", [], [
            stressed(k + "1", "Press the green button, not the red one.", ["Press", "green", "button"], 1, "Đối lập green ↔ red."),
            stressed(k + "2", "Hold it for three seconds.", ["Hold", "three", "for"], 1, "Số thời gian được nhấn."),
            intonation(k + "1", "Press the button on the left.", False, "Câu mệnh lệnh → xuống."),
            stress(k + "1", "remote control", ["re", "mote", "con", "trol"], 3, "re-mote con-TROL: trọng âm cụm rơi vào 'trol'.", STRESS),
        ]),
        vocabulary("Thiết bị và cách dùng", ["a2-switch", "a2-turn-on", "a2-turn-off", "a2-screen", "a2-link", "a2-microphone",
                                             "a2-settings", "a2-connection", "a2-fix", "a2-equipment", "a2-access", "a2-charge"], [
            mc("\"Turn on the screen\" nghĩa là gì?", ["bật màn hình", "tắt màn hình", "lau màn hình"], 0, "turn on = bật.", "vocab:devices"),
            mc("\"Go to the settings\" nghĩa là gì?", ["vào phần cài đặt", "về nhà", "đi họp"], 0, "settings = cài đặt.", "vocab:devices"),
            mc("\"Switch\" là gì?", ["công tắc", "ổ cắm", "dây cáp"], 0, "switch = công tắc.", "vocab:devices"),
            mc("\"Charge the remote\" nghĩa là gì?", ["sạc điều khiển", "đổi điều khiển", "mua điều khiển"], 0, "charge = sạc.", "vocab:devices"),
        ]),
        grammar("Hướng dẫn: which / that + If / when",
                "Tả chức năng: This is the button which turns on the screen. The cable that connects your laptop is under the table. "
                "Hướng dẫn: If the screen doesn't turn on, press the switch on the wall. When the light is green, you can start.",
                "g23-relative-clauses", [
            fill("This is the button ___ mutes the microphone.", ["which", "that"], "Vật → which / that.", G23),
            fill("If the screen ___ (not / turn) on, check the cable.", ["doesn't turn"], "Sau if → hiện tại đơn: doesn't turn.", G22),
            mc("When the light ___ green, the system is ready.", ["is", "will be", "was"], 0, "Sau when → hiện tại đơn.", G22),
            mc("The cable ___ connects the laptop is under the table.", ["that", "who", "where"], 0, "Vật → that.", G23),
            error_correction("Press the button who is on the left.", 3, ["which"], "Vật → which.", G23),
            transform("There's a switch on the wall. It turns on the screen.", "Nối bằng which", ["There's a switch on the wall which turns on the screen.", "There's a switch on the wall that turns on the screen."], "Thay 'It' bằng which.", G23),
            translate("Nếu không có tiếng, hãy kiểm tra micro.", ["If there's no sound, check the microphone.", "If there is no sound, check the microphone."], "If + hiện tại đơn, mệnh lệnh.", G22),
        ]),
        listening(k, "Hệ thống phòng họp mới", [
            ("A", "How does this new system work? I pressed the button, but nothing happens!"),
            ("B", "Let me show you. First, there's a switch on the wall which turns on the whole system."),
            ("A", "Oh, I didn't see that. OK, it's on."),
            ("B", "Now, this is the remote. The green button is the one which turns on the screen. Hold it for three seconds."),
            ("A", "Still nothing. The screen is black."),
            ("B", "Hmm. If the screen doesn't turn on, the remote might need charging. Is the small light red?"),
            ("A", "Yes, it's red."),
            ("B", "That's the problem. There's a cable which charges it, in the drawer under the table."),
            ("A", "Found it. And how do I connect my laptop?"),
            ("B", "Use the grey cable that's on the table. When you plug it in, your screen will appear automatically."),
            ("A", "Great, it works! And the microphone?"),
            ("B", "It's the round thing in the middle of the table. When the light is blue, people online can hear you."),
            ("A", "Thanks. I'll write this down for the others."),
        ], [
            mc("Vì sao lúc đầu không có gì xảy ra?", ["The switch on the wall was off.", "The laptop was broken.", "There was no electricity in the building."], 0, "Theo hội thoại.", "listening"),
            mc("Nút xanh dùng để làm gì?", ["turn on the screen", "mute the microphone", "connect the laptop"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "Hold it for three seconds.", "Giữ nút bao nhiêu giây?", "NUMBER", ["3"], "three seconds."),
            mc("Đèn đỏ trên điều khiển nghĩa là gì?", ["It needs charging.", "It's working.", "The screen is on."], 0, "Theo hội thoại.", "listening"),
            true_false("People online can hear you when the microphone light is red.", False, "\"When the light is blue, people online can hear you.\"", "listening"),
            mc("Suy luận: cô ấy sẽ làm gì tiếp?", ["write instructions for the others", "call IT", "buy a new remote"], 0, "\"I'll write this down for the others.\"", "listening"),
        ]),
        reading("Hướng dẫn sử dụng phòng họp", "Meeting room system — quick guide. 1. Turn on the switch which is on the wall next to the door. The light on the "
                "table will turn white. 2. Press and hold the green button on the remote for three seconds. The screen that is on the wall will turn on. "
                "If it doesn't turn on, check the light on the remote. If the light is red, charge it with the cable which is in the drawer. "
                "3. Connect your laptop with the grey cable. When you plug it in, your screen will appear. 4. For online meetings, the microphone is "
                "the round device in the middle of the table. When the light is blue, people can hear you; when it's red, the microphone is muted. "
                "5. When you finish, please turn off the system with the switch on the wall, and put the remote back in the drawer. Problems? Call IT on extension 300.", [
            mc("Công tắc chính ở đâu?", ["on the wall next to the door", "under the table", "on the remote"], 0, "Bước 1.", "reading"),
            mc("Nếu màn hình không lên thì kiểm tra gì?", ["the light on the remote", "the microphone", "the laptop"], 0, "Bước 2.", "reading"),
            mc("Đèn đỏ trên micro nghĩa là gì?", ["The microphone is muted.", "It needs charging.", "It's working."], 0, "Bước 4.", "reading"),
            true_false("You should leave the system on after the meeting.", False, "Bước 5: tắt hệ thống.", "reading"),
            numbers(k + "2", "Call IT on extension three hundred.", "Số máy lẻ của IT?", "NUMBER", ["300"], "300."),
        ]),
        speaking(["There's a switch on the wall which turns on the system.", "If the screen doesn't turn on, charge the remote.", "When the light is blue, people can hear you."]),
    ]))

# L9 Online meeting problems ---------------------------------------------------------------------------
k = lesson("l9")
lessons.append(a2_lesson(
    "a2-w7-l9-online-meeting-problems", "Online meeting problems",
    "Họp online với khách hàng: micro hỏng, khách không thấy màn hình chia sẻ; thống nhất cách làm nếu vẫn lỗi. Ôn tổng hợp G22 và G23.",
    [
        pronunciation("Ôn: nhấn mạnh và ngữ điệu khi họp", "Can you hear me NOW? ↗ — I can SEE you, but I can't HEAR you. If it doesn't WORK, I'll CALL you.", [], [
            stressed(k + "1", "I can see you, but I can't hear you.", ["see", "hear", "you"], 1, "Đối lập hear ↔ see, nhấn hear (và can't)."),
            intonation(k + "1", "Can you see my screen?", True, "Yes/No → lên."),
            intonation(k + "2", "What can you see?", False, "Wh- → xuống."),
            connected_dictation(k + "1", "If it doesn't work, I'll call you.", "/ɪf ɪt ˈdʌzən wɜːrk aɪl kɔːl juː/", "elision", "doesn't work → /t/ gần như mất."),
        ]),
        vocabulary("Sự cố họp online", ["a2-video-call", "a2-mute", "a2-microphone", "a2-share-your-screen", "a2-link", "a2-can-you-hear-me",
                                        "a2-cut-out", "a2-background-noise", "a2-headphones", "a2-reconnect", "a2-agenda", "a2-connection"], [
            mc("\"You're on mute\" nghĩa là gì?", ["Bạn đang tắt tiếng.", "Bạn đang mất mạng.", "Bạn đang chia sẻ màn hình."], 0, "mute = tắt tiếng.", "vocab:online"),
            mc("\"Can you share your screen?\" nghĩa là gì?", ["Bạn chia sẻ màn hình được không?", "Bạn cho mượn màn hình được không?", "Bạn tắt màn hình được không?"], 0, "share your screen = chia sẻ màn hình.", "vocab:online"),
            mc("\"There's a lot of background noise\" nghĩa là gì?", ["Có nhiều tiếng ồn xung quanh.", "Phông nền rất đẹp.", "Âm lượng quá nhỏ."], 0, "background noise = tiếng ồn xung quanh.", "vocab:online"),
            mc("\"I'll send you the link\" nghĩa là gì?", ["Tôi sẽ gửi bạn đường link.", "Tôi sẽ gửi bạn bài hát.", "Tôi sẽ gửi bạn tài liệu giấy."], 0, "link = đường dẫn.", "vocab:online"),
        ]),
        grammar("Ôn tập: nếu lỗi thì…; cái nào, ai",
                "If the sound doesn't work, I'll call you on the phone. As soon as I reconnect, I'll share my screen. "
                "Can you see the file which I sent? The person who's speaking is on mute.",
                "g22-first-conditional", [
            fill("If you ___ (not / hear) me, I'll type in the chat.", ["don't hear"], "Sau if → hiện tại đơn.", G22),
            fill("I'll share my screen as soon as I ___ (reconnect).", ["reconnect"], "Sau as soon as → hiện tại đơn.", G22),
            mc("Can you open the file ___ I sent this morning?", ["which", "who", "where"], 0, "Vật → which.", G23),
            mc("The person ___ is speaking now is on mute.", ["who", "which", "where"], 0, "Người → who.", G23),
            error_correction("If the connection are bad, turn off your camera.", 3, ["is"], "the connection (số ít) → is.", G22),
            transform("You'll send me the slides. Then I'll check them.", "Nối bằng as soon as", ["As soon as you send me the slides, I'll check them.", "I'll check the slides as soon as you send them."], "as soon as + hiện tại đơn, will.", G22),
            translate("Nếu micro không hoạt động, tôi sẽ gọi điện cho anh.", ["If the microphone doesn't work, I'll call you.", "If my microphone doesn't work, I'll phone you."], "If + hiện tại đơn, will.", G22),
        ]),
        listening(k, "Họp online với khách hàng", [
            ("A", "Hello? I can see you, but I can't hear anything."),
            ("B", "Hello, Mr Lee? Can you hear me now?"),
            ("A", "Yes, now I can. What happened?"),
            ("B", "Sorry, my microphone was on mute. OK, let me share my screen. Can you see the presentation?"),
            ("A", "No, I can only see a black screen."),
            ("B", "Hmm. If I share the whole desktop, it might work. Is that better?"),
            ("A", "Still black. And now your voice is cutting out."),
            ("B", "The connection in our office is bad today. Here's an idea. I'll send you the file which has the slides, and you can open it yourself."),
            ("A", "Good idea. Send it to my email."),
            ("B", "Done. Have you got it?"),
            ("A", "Yes, I'm opening it now. Which slide are we on?"),
            ("B", "Slide three, the one which shows the new prices."),
            ("A", "OK. And if the sound gets worse?"),
            ("B", "If it gets worse, I'll call you on your mobile, and we can continue by phone."),
            ("A", "Perfect. Let's continue."),
            ("B", "Thank you. So, on slide three you can see the prices which will start in January."),
            ("A", "They're higher than this year. Can you explain why?"),
        ], [
            mc("Lúc đầu vấn đề là gì?", ["Her microphone was on mute.", "Mr Lee's camera was off.", "The link didn't work."], 0, "Theo hội thoại.", "listening"),
            mc("Ông Lee thấy gì khi cô chia sẻ màn hình?", ["a black screen", "the presentation", "her face"], 0, "Theo hội thoại.", "listening"),
            mc("Họ giải quyết vấn đề màn hình thế nào?", ["She emails him the file.", "They cancel the meeting.", "She restarts her laptop."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "Slide three, the one which shows the new prices.", "Họ đang ở slide số mấy?", "NUMBER", ["3"], "slide three."),
            mc("Nếu âm thanh tệ hơn thì sao?", ["She'll call his mobile.", "She'll send a message.", "They'll meet tomorrow."], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: nguyên nhân chính của sự cố?", ["the bad connection in her office", "Mr Lee's computer", "the presentation file"], 0, "Suy luận: \"The connection in our office is bad today.\"", "listening"),
        ]),
        reading("Email sau cuộc họp", "Subject: Today's meeting — slides and next steps. Dear Mr Lee, thank you for your patience during today's meeting, and I'm sorry "
                "about the technical problems. The connection in our office was very slow because the building was doing work on the internet cables. "
                "I've attached the slides which we discussed, including slide three, which shows the new prices for next year. "
                "As we agreed, if your team accepts the new prices, we'll send the contract next week. The person who will prepare the contract is "
                "my colleague Hoa, who is in charge of sales. If you have any questions about the details, you can contact her directly. "
                "For our next meeting, I'll send a new link which works better on slow connections. If there are problems again, we'll continue by "
                "phone. I've also attached the notes which my colleague took during the meeting. Please let me know if anything is missing. Best regards, Thu", [
            mc("Vì sao mạng chậm?", ["The building was doing work on the internet cables.", "There was a storm.", "Mr Lee's laptop was old."], 0, "Theo email.", "reading"),
            mc("Slide ba nói về gì?", ["the new prices for next year", "the team", "the contract"], 0, "Theo email.", "reading"),
            mc("Ai chuẩn bị hợp đồng?", ["Hoa", "Thu", "Mr Lee"], 0, "Theo email.", "reading"),
            mc("Khi nào gửi hợp đồng?", ["next week, if they accept the prices", "today", "after the next meeting"], 0, "Theo email.", "reading"),
            true_false("They will use the same link for the next meeting.", False, "Thu sẽ gửi link mới.", "reading"),
        ]),
        speaking(["I can see you, but I can't hear you.", "I'll send you the file which has the slides.", "If the sound gets worse, I'll call you."]),
    ]))

# Checkpoint lesson (week review) ----------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a2-w7-review", "title": "Week 7 review", "estimatedMinutes": 30,
    "description": "Ôn tập tuần 7: câu điều kiện loại 1, when / as soon as / unless; mệnh đề quan hệ who / which / that / where; kế hoạch, thời tiết, tả người và họp online.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 7",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý, có một trục trặc cần xử lý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 8 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a2-w7-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "PRONUNCIATION"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("If you ___ (study) every day, you'll pass the exam.", ["study"], "Sau if → hiện tại đơn.", G22),
            fill("I'll text you when I ___ (get) home.", ["get"], "Sau when → hiện tại đơn.", G22),
            mc("We'll go to the beach ___ it's too cold.", ["unless", "if", "as soon as"], 0, "trừ khi → unless.", G22),
            mc("If she doesn't hurry, she ___ miss the train.", ["'ll", "is", "does"], 0, "Kết quả → will.", G22),
            fill("He's the doctor ___ helped my mother.", ["who", "that"], "Người → who / that.", G23),
            fill("That's the hotel ___ we stayed last year.", ["where"], "Nơi chốn → where.", G23),
            mc("I lost the bag ___ you gave me.", ["which", "who", "where"], 0, "Vật → which.", G23),
            error_correction("If it rain, we'll stay at home.", 2, ["rains"], "Sau if → hiện tại đơn: rains.", G22),
            error_correction("The woman which lives next door is a nurse.", 2, ["who"], "Người → who.", G23),
            transform("I have a cousin. She lives in Canada.", "Nối bằng who", ["I have a cousin who lives in Canada.", "I have a cousin that lives in Canada."], "Thay 'She' bằng who.", G23),
            reorder("As soon as I finish work, I'll call you.", "As soon as + hiện tại đơn, will.", G22),
            stressed(k + "1", "I said Tuesday, not Thursday.", ["said", "Tuesday", "Thursday"], 1, "Đối lập Tuesday ↔ Thursday: nhấn từ đúng."),
        ],
    }],
})

# AI role-play (Task D13): one scenario per situation lesson.
ROLE_PLAYS = {
    "a2-w7-l1-planning-a-trip": "a2-w7-planning-a-trip",
    "a2-w7-l2-making-suggestions": "a2-w7-making-suggestions",
    "a2-w7-l3-weather-and-plans": "a2-w7-weather-and-plans",
    "a2-w7-l4-booking-a-tour": "a2-w7-booking-a-tour",
    "a2-w7-l5-describing-people": "a2-w7-describing-people",
    "a2-w7-l6-recommending-places": "a2-w7-recommending-places",
    "a2-w7-l7-introducing-your-team": "a2-w7-introducing-your-team",
    "a2-w7-l8-explaining-how-something-works": "a2-w7-explaining-how-something-works",
    "a2-w7-l9-online-meeting-problems": "a2-w7-online-meeting-problems",
}

finish(lessons, {
    "slug": "a2-week-7", "title": "Week 7 · Plans and People", "track": "CORE", "orderIndex": 7,
    "description": "Lên kế hoạch chuyến đi, gợi ý, thời tiết và kế hoạch, đặt tour, tả người, giới thiệu địa điểm, giới thiệu đội nhóm, hướng dẫn cách dùng và sự cố họp online. "
                   "Ngữ pháp: câu điều kiện loại 1 và mệnh đề quan hệ.",
    "icon": "map", "emoji": "🗺️", "color": "cyan",
}, ROLE_PLAYS)
