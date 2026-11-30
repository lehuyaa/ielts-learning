"""Authoring source for A2 Week 5 · Home and Food (Task D22).

Grammar: G19 quantifiers (much / many / a lot of / a few / a little / too
much / enough; extends A1 G12) · G21 verb + -ing or to-infinitive (extends A1
G13). Sounds: initial clusters /str/ /spl/ /skr/ · weak to /tə/ · weak of
/əv/ (connected speech). Helpers: content/a1/lesson_kit.py (level A2).

Usage (from content/a2):
    python3 build_week5.py [--vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json]
Outputs: week-5.json, audio_manifest_week-5.tsv
"""
import os
import sys

sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: E402,F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week  # noqa: E402

start_week(
    5,
    dialogue_voices={"l1": "FM", "l2": "MF", "l3": "FF", "l4": "FM", "l5": "FM",
                     "l6": "FM", "l7": "MF", "l8": "FF", "l9": "FF"},
    reading_genres={"l1": "AD", "l2": "ARTICLE", "l3": "ARTICLE", "l4": "REVIEW", "l5": "AD",
                    "l6": "RULES", "l7": "ARTICLE", "l8": "MESSAGE", "l9": "NOTICE"},
    level="A2",
)

G12 = "grammar:g12-some-any-quantity"
G13 = "grammar:g13-like-ing-would-like"
G19 = "grammar:g19-quantifiers"
G21 = "grammar:g21-verb-ing-to"
CLUSTER = "sound:clusters"
WEAK = "sound:weak"
STRESS = "stress"
LESSON_MINUTES = 75
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


def weak(key, sentence, ipa, note):
    """Dictation with weak to / of / and (connected speech)."""
    return connected_dictation(key, sentence, ipa, "weak", note)


def a2_lesson(slug, title, description, activities):
    return {"slug": slug, "title": title, "description": description,
            "estimatedMinutes": LESSON_MINUTES, "activities": activities}


# L1 Grocery shopping ----------------------------------------------------------------------------
k = lesson("l1")
lessons.append(a2_lesson(
    "a2-w5-l1-grocery-shopping", "Grocery shopping",
    "Đi siêu thị với bạn cùng nhà: cần bao nhiêu, mua quá nhiều, bỏ bớt để vừa ngân sách. Ngữ pháp: How much / How many, too much / too many, a few / a little.",
    [
        pronunciation("of đọc yếu /əv/ trong cụm số lượng", "a lot of → /ə ˈlɑːtəv/ (nghe như 'a lotta'), a bottle of → /ə ˈbɑːtəl əv/, "
                      "a kilo of → /ə ˈkiːloʊ əv/. Khi nói nhanh, of chỉ còn /ə/: a cup of tea → /ə ˈkʌpə ˈtiː/.", ["weak", "ə"], [
            weak(k + "1", "We need a lot of eggs.", "/wi niːd ə ˈlɑːtəv eɡz/", "a lot of → /ə ˈlɑːtəv/."),
            weak(k + "2", "Get a bottle of fish sauce.", "/ɡet ə ˈbɑːtəl ə fɪʃ sɔːs/", "of trước phụ âm → /ə/."),
            connected_gap_fill(k + "1", "Half a kilo of pork, please.", "Half a kilo {{1}} pork, please.", {"1": ["of"]},
                               "/hæf ə ˈkiːloʊ ə pɔːrk pliːz/", "weak", "of rất nhẹ, gần như mất."),
            stress(k + "1", "supermarket", ["su", "per", "mar", "ket"], 0, "SU-per-mar-ket: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Đi siêu thị", ["a2-grocery", "a2-shopping-list", "a2-trolley", "a2-basket", "a2-checkout", "a2-discount",
                                   "a2-packet", "a2-tin", "a2-jar", "a2-kilo", "a2-too-much", "a2-too-many"], [
            mc("\"Trolley\" là gì?", ["xe đẩy siêu thị", "giỏ xách tay", "quầy thanh toán"], 0, "trolley = xe đẩy.", "vocab:shopping"),
            mc("\"A jar of honey\" là gì?", ["một hũ mật ong", "một gói mật ong", "một chai mật ong"], 0, "jar = hũ, lọ.", "vocab:shopping"),
            mc("\"We have too many snacks\" nghĩa là gì?", ["Chúng ta có quá nhiều đồ ăn vặt.", "Chúng ta có đủ đồ ăn vặt.", "Chúng ta không có đồ ăn vặt."], 0, "too many = quá nhiều (đếm được).", G19),
            mc("\"Checkout\" là gì?", ["quầy thanh toán", "lối ra khẩn cấp", "kho hàng"], 0, "checkout = nơi trả tiền.", "vocab:shopping"),
        ]),
        grammar("How much / How many; too much / too many",
                "Đếm được (eggs, onions): How many…? many, a few, too many. Không đếm được (rice, milk, money): How much…? much, a little, too much. "
                "a lot of dùng cho cả hai. Ôn A1: some trong câu khẳng định, any trong câu phủ định và câu hỏi.",
                "g19-quantifiers", [
            fill("How ___ eggs do we need?", ["many"], "eggs đếm được → many.", G19),
            fill("How ___ milk is in the fridge?", ["much"], "milk không đếm được → much.", G19),
            mc("We've got ___ rice. Don't buy any more.", ["a lot of", "many", "a few"], 0, "rice không đếm được → a lot of.", G19),
            mc("There are too ___ snacks in the trolley.", ["many", "much", "few"], 0, "snacks đếm được → too many.", G19),
            error_correction("We don't need much onions.", 3, ["many"], "onions đếm được → many.", G19),
            mc("Have we got ___ cooking oil?", ["any", "some a", "many"], 0, "Ôn A1: câu hỏi → any.", G12),
            translate("Chúng ta cần vài quả cà chua và một ít tỏi.", ["We need a few tomatoes and a little garlic.", "We need some tomatoes and a little garlic.", "We need a few tomatoes and some garlic."], "a few + đếm được; a little + không đếm được.", G19),
        ]),
        listening(k, "Xe đẩy quá đầy", [
            ("A", "OK, the trolley is full. Do we really need all this?"),
            ("B", "Let's check. We've only got five hundred thousand dong this week."),
            ("A", "Right. How many packets of instant noodles have you put in?"),
            ("B", "Ten. They're on special offer!"),
            ("A", "That's too many. We said we'd cook more. Let's take five."),
            ("B", "Fine. What about drinks? We've got six bottles of Coke."),
            ("A", "That's a lot of sugar. Let's just get two. And we need some milk."),
            ("B", "How much milk do we need?"),
            ("A", "Two litres is enough for the week. Have we got any rice at home?"),
            ("B", "A little. Maybe two kilos. Let's buy a five-kilo bag."),
            ("A", "OK. We need a few onions, some garlic and a lot of vegetables."),
            ("B", "And meat? Pork is cheaper than beef this week."),
            ("A", "Half a kilo of pork, then. Let's go to the checkout and see how much it is."),
            ("B", "Four hundred and sixty thousand. We did it!"),
            ("A", "And we've got forty thousand left. Let's buy a little fruit."),
            ("B", "Good idea. A few bananas and some oranges. Then we really have to stop!"),
        ], [
            numbers(k + "1", "We've only got five hundred thousand dong this week.", "Ngân sách tuần này là bao nhiêu?", "NUMBER", ["500000", "500,000"], "500,000 đồng."),
            mc("Họ bỏ lại bao nhiêu gói mì?", ["five", "ten", "two"], 0, "Lấy 10, giảm còn 5.", "listening"),
            mc("Vì sao họ mua ít Coca hơn?", ["too much sugar", "too expensive", "nobody likes it"], 0, "\"That's a lot of sugar.\"", "listening"),
            true_false("They have no rice at home.", False, "\"A little. Maybe two kilos.\"", "listening"),
            mc("Suy luận: cuối cùng họ có vượt ngân sách không?", ["No, they spent less than 500,000.", "Yes, a little.", "They didn't pay."], 0, "Suy luận: 460,000 < 500,000.", "listening"),
            numbers(k + "2", "Four hundred and sixty thousand.", "Tổng tiền là bao nhiêu?", "NUMBER", ["460000", "460,000"], "460,000."),
        ]),
        reading("Quảng cáo siêu thị", "FreshMart weekly offers — this week only! Fruit and vegetables: buy 2 kilos of tomatoes and get half a kilo "
                "free. Onions, garlic and herbs: 20% off. Meat and fish: pork is 120,000 dong a kilo (normal price 145,000). Fresh salmon: a "
                "little more expensive than last week because of the storm, but still great value. Store cupboard: rice (5-kilo bags) 95,000; "
                "instant noodles: buy 5 packets, get 1 free; cooking oil: 1-litre bottles 48,000. Drinks: a lot of choice, but remember: many "
                "soft drinks have too much sugar. Try our new low-sugar fruit juices. Frozen food: 2 bags of frozen dumplings for 99,000. "
                "Delivery: free for orders over 300,000 dong within 5 km. Members get extra points on Tuesdays. Don't have a card yet? Ask at "
                "any checkout. It only takes a few minutes, and there isn't a fee. Offers end on Sunday, so don't wait too long!", [
            mc("Mua 2 kg cà chua được tặng gì?", ["half a kilo free", "a free onion", "20% off"], 0, "Theo quảng cáo.", "reading"),
            numbers(k + "3", "Pork is one hundred and twenty thousand dong a kilo.", "Thịt lợn tuần này bao nhiêu một kg?", "NUMBER", ["120000", "120,000"], "120,000."),
            mc("Vì sao cá hồi đắt hơn tuần trước?", ["because of the storm", "because it's frozen", "because of a discount"], 0, "\"because of the storm\"", "reading"),
            true_false("Delivery is free for every order.", False, "Chỉ miễn phí cho đơn trên 300,000 trong 5 km.", "reading"),
            mc("Làm thẻ thành viên mất bao lâu?", ["a few minutes", "one day", "a week"], 0, "\"It only takes a few minutes\"", "reading"),
        ]),
        speaking(["How many eggs do we need?", "That's too many. Let's take five.", "We need a few onions and a little garlic."]),
    ]))

# L2 Following a recipe ------------------------------------------------------------------------------
k = lesson("l2")
lessons.append(a2_lesson(
    "a2-w5-l2-following-a-recipe", "Following a recipe",
    "Nấu ăn theo công thức: đọc các bước, cần bao nhiêu nguyên liệu, hết một nguyên liệu thì thay bằng gì. Ngữ pháp: much / many, a little / a few, enough.",
    [
        pronunciation("Cụm phụ âm đầu /str/ /spl/ /skr/", "Ba phụ âm đi liền, không chèn nguyên âm: stir /stɜːr/ (không phải 'xơ-tơ'), "
                      "strain /streɪn/, spring /sprɪŋ/, splash /splæʃ/, scrape /skreɪp/. Bắt đầu bằng /s/ dài một chút rồi nối ngay.", ["s", "r"], [
            minimal_pair(k + "1", [("stir", "/stɜːr/"), ("sir", "/sɜːr/")], 0, "stir có /st/ ở đầu.", CLUSTER),
            minimal_pair(k + "2", [("spring", "/sprɪŋ/"), ("sing", "/sɪŋ/")], 0, "spring có cụm /spr/.", CLUSTER),
            ipa_to_word("/skreɪp/", ["scrape", "escape", "grape"], 0, "scrape /skreɪp/: cụm /skr/.", CLUSTER),
            word_to_ipa(k + "1", "strong", ["/strɔːŋ/", "/səˈtrɔːŋ/", "/trɔːŋ/"], 0, "strong /strɔːŋ/: không chèn /ə/ giữa s và t.", CLUSTER),
        ]),
        vocabulary("Nấu ăn", ["a2-recipe", "a2-boil", "a2-fry", "a2-chop", "a2-slice", "a2-mix",
                              "a2-stir", "a2-pour", "a2-peel", "a2-pan", "a2-pot", "a2-ingredient"], [
            mc("\"Chop the onion\" nghĩa là gì?", ["thái hành", "luộc hành", "bóc hành"], 0, "chop = thái nhỏ.", "vocab:cooking"),
            mc("\"Stir the soup\" nghĩa là gì?", ["khuấy súp", "đổ súp", "nếm súp"], 0, "stir = khuấy.", "vocab:cooking"),
            mc("Dụng cụ để rán?", ["pan", "pot", "jar"], 0, "pan = chảo.", "vocab:cooking"),
            mc("\"Peel the potatoes\" nghĩa là gì?", ["gọt vỏ khoai", "luộc khoai", "thái khoai"], 0, "peel = gọt vỏ.", "vocab:cooking"),
        ]),
        grammar("Bao nhiêu nguyên liệu? Đủ chưa?",
                "Hỏi lượng: How much salt? How many onions? Trả lời: a little salt, a few onions, a lot of herbs. "
                "enough đứng trước danh từ: We haven't got enough rice noodles. Nhiều quá: There's too much water.",
                "g19-quantifiers", [
            fill("Add a ___ salt. Not too much!", ["little"], "salt không đếm được → a little.", G19),
            fill("Chop a ___ spring onions.", ["few"], "onions đếm được → a few.", G19),
            mc("We haven't got ___ noodles for six people.", ["enough", "too", "many enough"], 0, "enough + danh từ.", G19),
            mc("There's too ___ water in the pot.", ["much", "many", "few"], 0, "water không đếm được → too much.", G19),
            error_correction("How much onions do we need?", 1, ["many"], "onions đếm được → How many.", G19),
            reorder("Don't add too much fish sauce.", "too much + danh từ không đếm được.", G19),
            translate("Chúng ta có đủ gạo không?", ["Have we got enough rice?", "Do we have enough rice?", "Is there enough rice?"], "enough + rice.", G19),
        ]),
        listening(k, "Nấu phở ở nhà", [
            ("A", "OK, the recipe is open. What do we do first?"),
            ("B", "First, we boil the bones for three hours. I did that this morning, so the broth is ready."),
            ("A", "Great. What's next?"),
            ("B", "Next, we grill an onion and a piece of ginger. Can you do that?"),
            ("A", "Sure. How much ginger?"),
            ("B", "A small piece, about five centimetres. Then put them in the broth with the spices."),
            ("A", "How many star anise?"),
            ("B", "Three or four. Not too many, or the soup tastes too strong."),
            ("A", "Got it. Oh no, we've run out of fish sauce."),
            ("B", "Really? There isn't any in the cupboard?"),
            ("A", "None. Only a little soy sauce."),
            ("B", "Hmm. Let's use salt and a little sugar instead. It won't be perfect, but it'll be OK."),
            ("A", "And the noodles? Have we got enough?"),
            ("B", "Two packets. That's enough for four people."),
            ("A", "Then let's slice the beef very thin. Pass me the knife."),
            ("B", "Here you are. Be careful, it's very sharp. And don't forget the herbs."),
            ("A", "We've got plenty of basil, but only a few limes. Is that enough?"),
            ("B", "Three limes is enough. Everyone can add a little to their bowl."),
        ], [
            numbers(k + "1", "First, we boil the bones for three hours.", "Ninh xương bao lâu?", "NUMBER", ["3"], "three hours."),
            mc("Cần bao nhiêu gừng?", ["a small piece, about five centimetres", "a lot", "three pieces"], 0, "Theo hội thoại.", "listening"),
            mc("Vì sao không cho quá nhiều hoa hồi?", ["The soup tastes too strong.", "It's expensive.", "They don't have many."], 0, "\"or the soup tastes too strong\"", "listening"),
            true_false("They have a lot of fish sauce.", False, "\"we've run out of fish sauce\" — \"None.\"", "listening"),
            mc("Họ thay nước mắm bằng gì?", ["salt and a little sugar", "soy sauce", "nothing"], 0, "\"Let's use salt and a little sugar instead.\"", "listening"),
            mc("Suy luận: họ nấu cho bao nhiêu người?", ["four", "two", "six"], 0, "Suy luận: \"That's enough for four people.\"", "listening"),
        ]),
        reading("Công thức: nem rán", "How to make Vietnamese spring rolls (for 4 people). Ingredients: 300 grams of minced pork, a few dried mushrooms, "
                "a small bunch of glass noodles, 1 carrot, 1 onion, 2 eggs, a little salt and pepper, a lot of oil for frying, and about 20 rice "
                "papers. Steps: 1. Soak the mushrooms and noodles in warm water for 15 minutes, then chop them. 2. Peel and grate the carrot, and "
                "chop the onion. 3. Mix everything in a big bowl with the eggs, salt and pepper. Don't add too much salt, because you will eat "
                "the rolls with fish sauce. 4. Put a spoonful of the mixture on each rice paper and roll it tightly. 5. Heat enough oil to cover "
                "the rolls, and fry them for about 10 minutes until they are golden and crispy. Tip: if the oil is too hot, the rolls burn "
                "outside but stay raw inside. Serve with fresh herbs and rice noodles.", [
            mc("Cần bao nhiêu bánh tráng?", ["about 20", "4", "300"], 0, "\"about 20 rice papers\"", "reading"),
            numbers(k + "2", "Soak the mushrooms and noodles for fifteen minutes.", "Ngâm nấm và miến bao lâu?", "NUMBER", ["15"], "15 minutes."),
            mc("Vì sao không cho quá nhiều muối?", ["You eat the rolls with fish sauce.", "Salt makes them soft.", "It's bad for the oil."], 0, "Bước 3.", "reading"),
            true_false("If the oil is too hot, the rolls are perfect.", False, "Dầu quá nóng: ngoài cháy, trong sống.", "reading"),
            mc("Ăn kèm với gì?", ["fresh herbs and rice noodles", "bread", "soup"], 0, "\"Serve with fresh herbs and rice noodles.\"", "reading"),
        ]),
        speaking(["Add a little salt, but not too much.", "We've run out of fish sauce.", "Two packets of noodles are enough for four people."]),
    ]))

# L3 At the market -------------------------------------------------------------------------------------
k = lesson("l3")
lessons.append(a2_lesson(
    "a2-w5-l3-at-the-market", "At the market",
    "Đi chợ: hỏi giá, mua đúng lượng mình cần, mặc cả nhẹ nhàng. Ngữ pháp: a few / a little / a lot of, too much; ôn would like.",
    [
        pronunciation("Cụm /str/ /spl/ và giá tiền", "strawberries /ˈstrɔːberiz/, street /striːt/, split /splɪt/. Không thêm âm 'ơ': s-trawberries ✗. "
                      "Giá: forty thousand → /ˈfɔːrti ˈθaʊzənd/; fourteen /fɔːrˈtiːn/ ≠ forty /ˈfɔːrti/ (trọng âm khác).", ["s"], [
            minimal_pair(k + "1", [("street", "/striːt/"), ("treat", "/triːt/")], 0, "street có /str/.", CLUSTER),
            numbers(k + "1", "Mangoes are forty thousand a kilo.", "Xoài bao nhiêu một kg?", "NUMBER", ["40000", "40,000"], "forty thousand = 40,000."),
            numbers(k + "2", "These ones are fourteen thousand.", "Loại này bao nhiêu?", "NUMBER", ["14000", "14,000"], "fourteen /fɔːrˈtiːn/ = 14."),
            stress(k + "1", "strawberries", ["straw", "ber", "ries"], 0, "STRAW-ber-ries: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Ở chợ", ["a2-fresh", "a2-kilo", "a2-bargain", "a2-reasonable", "a2-lower", "a2-final-price",
                             "a2-a-few", "a2-a-bit", "a2-plenty-of", "a2-herb", "a2-seafood", "a2-lemon"], [
            mc("\"Can you lower the price?\" nghĩa là gì?", ["Bớt giá được không?", "Giá bao nhiêu?", "Tăng giá được không?"], 0, "lower = hạ xuống.", "vocab:market"),
            mc("\"That's a bargain!\" nghĩa là gì?", ["Món hời quá!", "Đắt quá!", "Hết hàng rồi!"], 0, "bargain = món hời.", "vocab:market"),
            mc("\"Plenty of\" nghĩa là gì?", ["nhiều, dư dả", "rất ít", "không có"], 0, "plenty of = nhiều hơn mức cần.", G19),
            mc("\"Reasonable price\" là giá thế nào?", ["phải chăng", "rất đắt", "giảm giá"], 0, "reasonable = hợp lý.", "vocab:market"),
        ]),
        grammar("Mua đúng lượng mình cần",
                "a few + đếm được (a few mangoes), a little + không đếm được (a little ginger), a lot of / plenty of cho cả hai. "
                "Từ chối khéo: That's too much for me. I only need a few. Ôn A1: I'd like half a kilo, please.",
                "g19-quantifiers", [
            fill("I only need a ___ mangoes, not a whole kilo.", ["few"], "mangoes đếm được → a few.", G19),
            fill("Can I have a ___ ginger, please?", ["little"], "ginger không đếm được → a little.", G19),
            mc("That's too ___ for one person.", ["much", "many", "few"], 0, "Nói chung về lượng → too much.", G19),
            mc("I'd ___ half a kilo of prawns, please.", ["like", "liking", "to like"], 0, "Ôn A1: I'd like…", G13),
            error_correction("There are a little customers today.", 3, ["few"], "customers đếm được → a few.", G19),
            reorder("We've got plenty of herbs at home.", "plenty of + danh từ.", G19),
            translate("Cho tôi vài quả chanh.", ["Can I have a few lemons, please?", "I'd like a few lemons, please.", "A few lemons, please."], "a few + lemons.", G19),
        ]),
        listening(k, "Sạp trái cây", [
            ("A", "Fresh mangoes, very sweet! One kilo for you?"),
            ("B", "How much are they?"),
            ("A", "Forty thousand a kilo. They're from Cat Chu, the best mangoes."),
            ("B", "They look nice, but a kilo is too much. I live alone. I only need a few."),
            ("A", "OK, how many?"),
            ("B", "Three, please. Are they ripe? I want to eat them today."),
            ("A", "These ones are ready. Smell them!"),
            ("B", "Mmm. And how much are the strawberries?"),
            ("A", "Sixty thousand for a small box. They're from Da Lat."),
            ("B", "That's a bit expensive. Can you lower the price a little?"),
            ("A", "For you, fifty-five. Final price."),
            ("B", "OK, one box. And do you have any limes?"),
            ("A", "Plenty! Take a few for free. You're a good customer."),
            ("B", "Thank you so much. How much is that altogether?"),
            ("A", "Three mangoes and the strawberries: eighty thousand."),
            ("B", "Here's a hundred thousand."),
            ("A", "And twenty thousand change. Come back next week. We'll have lychees from Bac Giang."),
            ("B", "Lovely. I'll buy a whole kilo of those!"),
        ], [
            numbers(k + "3", "Forty thousand a kilo.", "Xoài giá bao nhiêu một kg?", "NUMBER", ["40000", "40,000"], "40,000."),
            mc("Vì sao chị ấy không mua cả kg?", ["She lives alone.", "She has no money.", "They aren't ripe."], 0, "\"I live alone. I only need a few.\"", "listening"),
            mc("Dâu tây từ đâu?", ["Da Lat", "Cat Chu", "Sa Pa"], 0, "\"They're from Da Lat.\"", "listening"),
            numbers(k + "4", "For you, fifty-five. Final price.", "Giá dâu sau khi mặc cả?", "NUMBER", ["55000", "55,000", "55"], "fifty-five thousand."),
            true_false("She paid for the limes.", False, "\"Take a few for free.\"", "listening"),
            mc("Suy luận: vì sao người bán tặng chanh?", ["She is a regular customer.", "The limes are old.", "It's a special offer for everyone."], 0, "Suy luận: \"You're a good customer.\"", "listening"),
        ]),
        reading("Bài viết: mẹo đi chợ", "How to shop like a local at a Vietnamese market. Many visitors feel nervous at a busy market, but with a "
                "few simple tips it can be the best part of your day. First, go early. The best fish and vegetables are gone by nine, and there "
                "are too many people after that. Second, buy only what you need. Sellers often say \"one kilo?\", but it's fine to ask for a few "
                "tomatoes or a little ginger. Third, check the price before you buy. If something has no price, ask \"How much is it?\" and "
                "compare with other stalls. Fourth, you can bargain a little, especially for fruit and clothes, but not too much: a few thousand "
                "dong means a lot to the seller. Finally, become a regular. If you go to the same stall every week, the seller will give you "
                "the freshest things, and sometimes a few extra herbs for free. Bring your own bags, because markets use too much plastic.", [
            mc("Vì sao nên đi chợ sớm?", ["The best food is gone by nine.", "It's cheaper in the morning.", "Sellers are friendlier."], 0, "Theo bài viết.", "reading"),
            mc("Lời khuyên thứ hai là gì?", ["buy only what you need", "always buy a kilo", "never bargain"], 0, "\"buy only what you need\"", "reading"),
            true_false("You should bargain a lot for everything.", False, "\"you can bargain a little… but not too much\"", "reading"),
            mc("Làm khách quen có lợi gì?", ["fresher things and free herbs", "a discount card", "free delivery"], 0, "Theo bài viết.", "reading"),
            mc("Vì sao nên mang túi riêng?", ["Markets use too much plastic.", "Sellers don't have bags.", "It's cheaper."], 0, "\"markets use too much plastic\"", "reading"),
        ]),
        speaking(["A kilo is too much. I only need a few.", "Can you lower the price a little?", "Do you have any limes?"]),
    ]))

# L4 Ordering food online --------------------------------------------------------------------------------
k = lesson("l4")
lessons.append(a2_lesson(
    "a2-w5-l4-ordering-food-online", "Ordering food online",
    "Đặt đồ ăn qua ứng dụng và gọi nhà hàng khi bị giao nhầm, thiếu món. Ngữ pháp: too much / not enough, a few / none; ôn hiện tại hoàn thành (has arrived).",
    [
        pronunciation("to đọc yếu /tə/", "to không nhấn đọc /tə/: I want to order → /aɪ ˈwɑːntə ˈɔːrdər/ (nghe như 'wanna'), "
                      "I'd like to change → /aɪd ˈlaɪktə tʃeɪndʒ/. Khi viết vẫn viết đủ 'want to'.", ["weak", "gonna"], [
            weak(k + "1", "I'd like to change my order.", "/aɪd ˈlaɪktə tʃeɪndʒ maɪ ˈɔːrdər/", "to → /tə/."),
            connected_dictation(k + "2", "I want to order some noodles.", "/aɪ ˈwɑːnə ˈɔːrdər səm ˈnuːdəlz/", "gonna", "want to nói nhanh → 'wanna' /ˈwɑːnə/; trong bài viết dùng want to."),
            connected_gap_fill(k + "1", "We need to call the restaurant.", "We need {{1}} call the restaurant.", {"1": ["to"]},
                               "/wi ˈniːtə kɔːl ðə ˈrestərɑːnt/", "weak", "need to → /ˈniːtə/."),
            stress(k + "1", "restaurant", ["res", "tau", "rant"], 0, "RES-tau-rant: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Đặt đồ ăn online", ["a2-delivery", "a2-app", "a2-place-an-order", "a2-add-to-cart", "a2-delivery-fee", "a2-on-the-way",
                                        "a2-track", "a2-wrong-order", "a2-cutlery", "a2-takeaway", "a2-rating", "a2-none"], [
            mc("\"Your food is on the way\" nghĩa là gì?", ["Đồ ăn đang được giao đến.", "Đồ ăn đã nguội.", "Đồ ăn bị hủy."], 0, "on the way = đang trên đường.", "vocab:delivery"),
            mc("\"Track your order\" nghĩa là gì?", ["theo dõi đơn hàng", "hủy đơn hàng", "đổi đơn hàng"], 0, "track = theo dõi.", "vocab:delivery"),
            mc("\"Cutlery\" là gì?", ["dao, dĩa, thìa", "hộp đựng", "túi nilon"], 0, "cutlery = đồ dùng ăn uống.", "vocab:delivery"),
            mc("\"None of the drinks came\" nghĩa là gì?", ["Không có cốc nước nào được giao.", "Tất cả nước đã đến.", "Một vài cốc nước đã đến."], 0, "none = không cái nào.", G19),
        ]),
        grammar("Thiếu, thừa, không có",
                "too much / too many = thừa; not enough = thiếu; none (of) = không cái nào. "
                "Ví dụ: There's too much ice in my drink. There aren't enough spring rolls. None of the sauces are in the bag. "
                "Ôn: The food hasn't arrived yet.",
                "g19-quantifiers", [
            fill("There aren't ___ spring rolls. I ordered ten, but there are six.", ["enough"], "Thiếu → not enough.", G19),
            fill("___ of the drinks are in the bag. (không cái nào)", ["None"], "none of = không cái nào.", G19),
            mc("There's too ___ ice in my coffee.", ["much", "many", "few"], 0, "ice không đếm được → too much.", G19),
            mc("The driver ___ yet. It's been an hour.", ["hasn't arrived", "didn't arrive", "doesn't arrive"], 0, "yet → hasn't arrived.", "grammar:g17-present-perfect"),
            error_correction("There isn't enough chopsticks for everyone.", 1, ["aren't"], "chopsticks số nhiều → aren't.", G19),
            reorder("We ordered too much food again.", "too much + food.", G19),
            translate("Thiếu hai hộp cơm.", ["Two boxes of rice are missing.", "There are two boxes of rice missing.", "We are missing two boxes of rice."], "missing = bị thiếu.", G19),
        ]),
        listening(k, "Gọi nhà hàng vì giao nhầm", [
            ("A", "Hello, Pho 24 online. How can I help?"),
            ("B", "Hi. I ordered from your restaurant about an hour ago, and there's a problem."),
            ("A", "I'm sorry to hear that. What's your order number?"),
            ("B", "It's 3307. I ordered four bowls of pho and ten spring rolls."),
            ("A", "Yes, I can see it. What's wrong?"),
            ("B", "Well, you sent the wrong pho. We wanted beef, but you sent chicken. And there aren't enough spring rolls. There are only six."),
            ("A", "I'm very sorry. Did the drinks arrive?"),
            ("B", "No. None of the drinks are in the bag."),
            ("A", "OK. We'll send four bowls of beef pho, four spring rolls and the drinks right away."),
            ("B", "Thank you. How long will it take? My guests are hungry."),
            ("A", "About twenty-five minutes. You can track the driver in the app."),
            ("B", "And what should we do with the chicken pho?"),
            ("A", "Please keep it. It's free. We won't charge you for the delivery fee either."),
            ("B", "That's very kind. I'll give you a good rating."),
        ], [
            numbers(k + "1", "It's 3307.", "Mã đơn hàng là gì?", "NUMBER", ["3307"], "three three oh seven."),
            mc("Nhà hàng giao nhầm thế nào?", ["chicken pho instead of beef", "beef instead of chicken", "noodles instead of rice"], 0, "\"We wanted beef, but you sent chicken.\"", "listening"),
            mc("Có bao nhiêu nem trong túi?", ["six", "ten", "four"], 0, "\"There are only six.\"", "listening"),
            true_false("The drinks arrived.", False, "\"None of the drinks are in the bag.\"", "listening"),
            numbers(k + "2", "About twenty-five minutes.", "Bao lâu thì giao lại?", "NUMBER", ["25"], "twenty-five minutes."),
            mc("Suy luận: khách hàng hài lòng không?", ["Yes, she will give a good rating.", "No, she will complain online.", "She will cancel the order."], 0, "Suy luận: \"I'll give you a good rating.\"", "listening"),
        ]),
        reading("Đánh giá trên ứng dụng", "★★★★☆ — Great food, slow delivery. We ordered dinner for six people on Saturday evening. The app was easy to use: "
                "we added everything to the cart, paid by card and tracked the driver on the map. Unfortunately, the order took an hour and twenty "
                "minutes, because the restaurant had too many orders. When the food arrived, there weren't enough spring rolls and none of the "
                "drinks were in the bag. I called the restaurant, and the manager was very polite. They sent the missing things in thirty minutes "
                "and didn't charge us for delivery. The food itself was excellent: the beef pho had a lot of flavour, and the portions were big. "
                "My only advice: if you order on a busy evening, order early and check the bag before the driver leaves. We will order again, "
                "but maybe on a weekday. Next time I'll also ask for less ice, because there was too much in the iced tea.", [
            mc("Họ đặt cho bao nhiêu người?", ["six", "four", "ten"], 0, "\"dinner for six people\"", "reading"),
            mc("Vì sao giao chậm?", ["The restaurant had too many orders.", "The driver got lost.", "The app didn't work."], 0, "Theo bài đánh giá.", "reading"),
            true_false("All the drinks arrived with the food.", False, "\"none of the drinks were in the bag\"", "reading"),
            mc("Nhà hàng xử lý thế nào?", ["sent the missing things and didn't charge delivery", "gave a full refund", "did nothing"], 0, "Theo bài đánh giá.", "reading"),
            mc("Lời khuyên của người viết?", ["order early and check the bag", "never order on weekends", "pay in cash"], 0, "Theo bài đánh giá.", "reading"),
        ]),
        speaking(["You sent the wrong order.", "There aren't enough spring rolls.", "None of the drinks are in the bag."]),
    ]))

# L5 Renting a flat ---------------------------------------------------------------------------------------
k = lesson("l5")
lessons.append(a2_lesson(
    "a2-w5-l5-renting-a-flat", "Renting a flat",
    "Đi xem căn hộ cho thuê: hỏi giá, hóa đơn, nội quy; nhắc giá trong quảng cáo và thương lượng. Ngữ pháp: động từ + to V (want, hope, need, decide, plan).",
    [
        pronunciation("to yếu sau động từ", "want to /ˈwɑːntə/, need to /ˈniːdtə/, hope to /ˈhoʊptə/, decided to /dɪˈsaɪdɪdtə/. "
                      "Nhấn động từ chính phía sau: I'm hoping to PAY six million.", ["weak"], [
            weak(k + "1", "We're hoping to move next month.", "/wɪr ˈhoʊpɪŋ tə muːv nekst mʌnθ/", "to → /tə/."),
            heard(k + "1", "I need to see the bedroom.", ["I need to see the bedroom.", "I need see the bedroom.", "I needed to see the bedroom."], 0, "need to → /ˈniːtə/.", WEAK),
            heard(k + "2", "We decided to rent it.", ["We decided to rent it.", "We decide to rent it.", "We decided rent it."], 0, "decided to → /dɪˈsaɪdɪtə/.", WEAK),
            stress(k + "1", "available", ["a", "vail", "a", "ble"], 1, "a-VAIL-a-ble: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Thuê nhà", ["a2-landlord", "a2-tenant", "a2-rent-noun", "a2-flat", "a2-furnished", "a2-lease",
                                "a2-security-deposit", "a2-location", "a2-spacious", "a2-electricity", "a2-included", "a2-negotiate"], [
            mc("\"Are bills included?\" hỏi gì?", ["Giá đã gồm tiền điện nước chưa?", "Hóa đơn ở đâu?", "Có bao nhiêu hóa đơn?"], 0, "included = đã bao gồm.", "vocab:renting"),
            mc("\"Security deposit\" là gì?", ["tiền đặt cọc", "tiền thuê tháng", "phí bảo vệ"], 0, "deposit = tiền cọc.", "vocab:renting"),
            mc("\"Furnished flat\" là căn hộ thế nào?", ["có sẵn nội thất", "chưa có gì", "mới xây"], 0, "furnished = có đồ đạc.", "vocab:renting"),
            mc("\"A twelve-month lease\" là gì?", ["hợp đồng thuê 12 tháng", "12 tháng tiền cọc", "12 phòng"], 0, "lease = hợp đồng thuê.", "vocab:renting"),
        ]),
        grammar("Động từ + to V",
                "Sau want, need, hope, plan, decide, promise, agree, would like dùng to + V: We want to rent a flat. I'm hoping to pay less. "
                "We've decided to take it. Ôn A1: like / love / enjoy + V-ing.",
                "g21-verb-ing-to", [
            fill("We want ___ (rent) a flat near the office.", ["to rent"], "want + to V.", G21),
            fill("I'm hoping ___ (pay) six million a month.", ["to pay"], "hope + to V.", G21),
            mc("We've decided ___ the flat on the fifth floor.", ["to take", "taking", "take"], 0, "decide + to V.", G21),
            mc("The landlord agreed ___ the price.", ["to lower", "lowering", "lower"], 0, "agree + to V.", G21),
            error_correction("We need finding a flat before June.", 2, ["to find"], "need + to V: to find.", G21),
            mc("My flatmate enjoys ___ for everyone.", ["cooking", "to cook", "cook"], 0, "Ôn A1: enjoy + V-ing.", G13),
            translate("Chúng tôi định chuyển nhà tháng sau.", ["We plan to move next month.", "We're planning to move next month.", "We are planning to move house next month."], "plan + to V.", G21),
        ]),
        listening(k, "Đi xem căn hộ", [
            ("A", "Come in! So, this is the flat. What do you think?"),
            ("B", "It's bright and spacious. I really like the balcony."),
            ("A", "It's on the eighth floor, so the view is great. It's fully furnished, too."),
            ("B", "Can I ask about the price? The ad said five and a half million a month."),
            ("A", "Ah, that was last month. Now it's six and a half."),
            ("B", "Six and a half? That's a lot more. Are bills included?"),
            ("A", "Water and internet, yes. Electricity, no."),
            ("B", "I see. I need to think about my budget. I was hoping to pay less than six."),
            ("A", "How long do you want to stay?"),
            ("B", "At least two years. I've just started a job nearby, and I don't want to move again soon."),
            ("A", "Well, if you agree to sign a two-year lease, I can do six million."),
            ("B", "That sounds fair. What about the deposit?"),
            ("A", "One month's rent. And you need to pay on the first of every month."),
            ("B", "OK. I've decided to take it. When can I move in?"),
            ("A", "On Saturday, if you like."),
        ], [
            numbers(k + "1", "The ad said five and a half million a month.", "Giá trong quảng cáo là bao nhiêu triệu? (viết số)", "NUMBER", ["5.5"], "five and a half = 5.5."),
            mc("Giá chủ nhà nói lúc đầu?", ["six and a half million", "five and a half million", "six million"], 0, "\"Now it's six and a half.\"", "listening"),
            true_false("Electricity is included in the rent.", False, "\"Electricity, no.\"", "listening"),
            mc("Vì sao chủ nhà giảm giá?", ["She agreed to sign a two-year lease.", "The flat is old.", "She paid in cash."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "2", "If you agree to sign a two-year lease, I can do six million.", "Giá cuối cùng là bao nhiêu triệu?", "NUMBER", ["6"], "six million."),
            mc("Suy luận: vì sao cô ấy muốn ở lâu?", ["She has just started a job nearby.", "She loves the view.", "She has a family there."], 0, "Suy luận từ hội thoại.", "listening"),
        ]),
        reading("Quảng cáo cho thuê", "For rent: bright 1-bedroom flat in Cau Giay. 55 m², 8th floor, with a large balcony and a lovely view of the park. "
                "Fully furnished: double bed, wardrobe, sofa, dining table, washing machine and a new air conditioner. The kitchen has an "
                "oven and a microwave. Price: 6,500,000 dong a month, including water, internet and cleaning of the shared areas. Electricity "
                "is paid by the meter (about 3,500 dong per unit). Deposit: one month. Minimum lease: 12 months; a lower price is possible for "
                "a 2-year lease. Location: a 5-minute walk to the bus stop and a 10-minute ride to the metro. There's a supermarket and a gym "
                "nearby. Building rules: no smoking inside, quiet hours from 10 p.m. to 6 a.m., small pets allowed. Available from 1 June. "
                "If you would like to see the flat, please call Mr Hung after 5 p.m.", [
            numbers(k + "3", "The flat is fifty-five square metres.", "Căn hộ rộng bao nhiêu m²?", "NUMBER", ["55"], "55 m²."),
            mc("Giá thuê đã gồm những gì?", ["water, internet and cleaning", "electricity and water", "everything"], 0, "Theo quảng cáo.", "reading"),
            mc("Khi nào có thể được giá thấp hơn?", ["with a 2-year lease", "if you pay in cash", "if you have no pets"], 0, "Theo quảng cáo.", "reading"),
            true_false("Pets are not allowed in the building.", False, "\"small pets allowed\"", "reading"),
            mc("Nên gọi chủ nhà khi nào?", ["after 5 p.m.", "before 10 a.m.", "at weekends only"], 0, "\"call Mr Hung after 5 p.m.\"", "reading"),
        ]),
        speaking(["The ad said five and a half million a month.", "I was hoping to pay less than six.", "I've decided to take it."]),
    ]))

# L6 Asking for repairs ---------------------------------------------------------------------------------
k = lesson("l6")
lessons.append(a2_lesson(
    "a2-w5-l6-asking-for-repairs", "Asking for repairs",
    "Gọi chủ nhà báo hỏng hóc: rò nước, bồn cầu tắc, máy lạnh hỏng; hẹn giờ thợ đến. Ngữ pháp: need to, promise to, forget to; would you mind + V-ing.",
    [
        pronunciation("Cụm /spl/ /skr/ và to yếu", "splash /splæʃ/, screw /skruː/, screen /skriːn/. Câu nhờ: Could you ask him to come → /tə kʌm/. "
                      "Would you mind → /wʊdʒə maɪnd/.", ["s", "weak"], [
            minimal_pair(k + "1", [("screw", "/skruː/"), ("crew", "/kruː/")], 0, "screw có /skr/.", CLUSTER),
            minimal_pair(k + "2", [("splash", "/splæʃ/"), ("slash", "/slæʃ/")], 0, "splash có /spl/.", CLUSTER),
            weak(k + "1", "Could you ask the plumber to come today?", "/kʊdʒə æsk ðə ˈplʌmər tə kʌm təˈdeɪ/", "to → /tə/; Could you → /kʊdʒə/."),
            ipa_to_word("/ˈplʌmər/", ["plumber", "number", "plum"], 0, "plumber: chữ b câm.", "sound:silent"),
        ]),
        vocabulary("Sửa chữa trong nhà", ["a2-leak", "a2-tap", "a2-pipe", "a2-plumber", "a2-electrician", "a2-blocked",
                                          "a2-damp", "a2-urgent", "a2-as-soon-as-possible", "a2-switch", "a2-socket", "a2-turn-off"], [
            mc("\"There's a leak in the bathroom\" nghĩa là gì?", ["Phòng tắm bị rò nước.", "Phòng tắm bị bẩn.", "Phòng tắm bị khóa."], 0, "leak = chỗ rò rỉ.", "vocab:repairs"),
            mc("\"The toilet is blocked\" nghĩa là gì?", ["Bồn cầu bị tắc.", "Bồn cầu bị khóa.", "Bồn cầu bị vỡ."], 0, "blocked = bị tắc.", "vocab:repairs"),
            mc("Gọi ai khi ống nước bị vỡ?", ["a plumber", "an electrician", "a mechanic"], 0, "plumber = thợ sửa ống nước.", "vocab:repairs"),
            mc("\"It's urgent\" nghĩa là gì?", ["Việc này khẩn cấp.", "Việc này đắt.", "Việc này dễ."], 0, "urgent = cần làm ngay.", "vocab:repairs"),
        ]),
        grammar("Nhờ, hứa, quên: to V và V-ing",
                "need to / promise to / forget to / try to + V: Please remember to turn off the water. He promised to come at nine. "
                "Would you mind + V-ing? = Bạn có phiền…? → Would you mind checking the pipe? mind / finish / stop + V-ing.",
                "g21-verb-ing-to", [
            fill("The plumber promised ___ (come) before ten.", ["to come"], "promise + to V.", G21),
            fill("Would you mind ___ (call) him again?", ["calling"], "mind + V-ing.", G21),
            mc("Don't forget ___ off the water before you leave.", ["to turn", "turning", "turn"], 0, "forget + to V (việc cần làm).", G21),
            mc("Has he finished ___ the pipe yet?", ["fixing", "to fix", "fix"], 0, "finish + V-ing.", G21),
            error_correction("Would you mind send someone today?", 3, ["sending"], "mind + V-ing: sending.", G21),
            reorder("We need to call an electrician as soon as possible.", "need + to V.", G21),
            translate("Anh có phiền mở cửa sổ không?", ["Would you mind opening the window?", "Do you mind opening the window?"], "mind + V-ing.", G21),
        ]),
        listening(k, "Gọi chủ nhà báo rò nước", [
            ("A", "Hello? Is everything OK with the flat?"),
            ("B", "Hi, Mr Hung. I'm sorry to call so late, but there's a leak in the bathroom."),
            ("A", "Oh no. How bad is it?"),
            ("B", "Water is coming from the pipe under the sink. It started about an hour ago."),
            ("A", "Have you turned off the water?"),
            ("B", "Yes, I've turned off the tap under the sink, but the floor is wet."),
            ("A", "Good. I'll call the plumber. Would you mind waiting at home tomorrow morning?"),
            ("B", "That's the problem. I'm going away for the weekend. My train leaves at eight."),
            ("A", "Hmm. Can you leave a key with your neighbour?"),
            ("B", "Yes, Mrs Lien downstairs has a spare key. I'll ask her to open the door."),
            ("A", "Perfect. I'll ask the plumber to come at nine."),
            ("B", "Thank you. And one more thing. The light switch in the kitchen doesn't work."),
            ("A", "I'll ask the electrician to check it next week. Please remember to send me a photo of the pipe."),
            ("B", "Sure. I'll send it now."),
        ], [
            mc("Nước rò ở đâu?", ["from the pipe under the sink", "from the roof", "from the shower"], 0, "\"from the pipe under the sink\"", "listening"),
            mc("Chuyện bắt đầu khi nào?", ["about an hour ago", "this morning", "yesterday"], 0, "\"It started about an hour ago.\"", "listening"),
            true_false("She will be at home tomorrow morning.", False, "\"I'm going away for the weekend.\"", "listening"),
            mc("Ai sẽ mở cửa cho thợ?", ["Mrs Lien, the neighbour", "Mr Hung", "the plumber himself"], 0, "\"Mrs Lien downstairs has a spare key.\"", "listening"),
            numbers(k + "1", "I'll ask the plumber to come at nine.", "Thợ sẽ đến lúc mấy giờ?", "TIME", ["9:00", "09:00"], "at nine."),
            mc("Suy luận: vì sao chủ nhà muốn ảnh?", ["to see the problem before the plumber comes", "to check the neighbour", "to sell the flat"], 0, "Suy luận từ \"send me a photo of the pipe\".", "listening"),
        ]),
        reading("Quy định sửa chữa trong tòa nhà", "Rules for repairs — Green Tower apartments. 1. Report problems to the building office as soon as "
                "possible. Use the form in the app or call 024 3999 1234. 2. Urgent problems (water leaks, no electricity, a blocked toilet, a "
                "broken front door lock) are fixed within 24 hours, at any time of day. 3. Other repairs are done from Monday to Saturday, "
                "8 a.m. to 5 p.m. 4. If you are not at home, please arrange to leave a key with a neighbour or at reception. 5. Do not try to "
                "repair electrical problems yourself. 6. If there is a leak, remember to turn off the water at the tap under the sink or next "
                "to the meter. 7. Tenants must pay for damage that they caused, for example a blocked toilet from wet wipes. "
                "8. The building office will not pay for repairs by workers you choose yourself, unless the office has agreed to it first.", [
            mc("Sự cố khẩn cấp được sửa trong bao lâu?", ["within 24 hours", "within a week", "on Saturday"], 0, "Rule 2.", "reading"),
            mc("Ví dụ nào là sự cố khẩn cấp?", ["a water leak", "a broken lamp", "a dirty carpet"], 0, "Rule 2.", "reading"),
            true_false("You can fix electrical problems yourself.", False, "Rule 5.", "reading"),
            mc("Ai trả tiền khi bồn cầu tắc vì khăn ướt?", ["the tenant", "the building office", "the landlord"], 0, "Rule 7.", "reading"),
            mc("Nếu không có nhà khi thợ đến?", ["leave a key with a neighbour or at reception", "cancel the repair", "pay extra"], 0, "Rule 4.", "reading"),
        ]),
        speaking(["There's a leak under the sink.", "Would you mind waiting at home tomorrow?", "I'll ask my neighbour to open the door."]),
    ]))

# L7 Moving house -----------------------------------------------------------------------------------
k = lesson("l7")
lessons.append(a2_lesson(
    "a2-w5-l7-moving-house", "Moving house",
    "Thuê xe chuyển nhà: chuyển bao nhiêu đồ, ngày nào, xe kín lịch thì xoay xở thế nào. Ngữ pháp: decide / plan / hope to; finish / start + V-ing; how much / how many.",
    [
        pronunciation("Ôn to yếu và cụm /str/", "We're planning to move → /ˈplænɪŋ tə muːv/; a lot of boxes → /ə ˈlɑːtəv ˈbɑːksɪz/. "
                      "Cụm /str/: street /striːt/, straight /streɪt/ — không chèn âm 'ơ'.", ["weak", "s"], [
            weak(k + "1", "We're planning to move on Saturday.", "/wɪr ˈplænɪŋ tə muːv ɑːn ˈsætərdeɪ/", "to → /tə/."),
            weak(k + "2", "I've got a lot of boxes.", "/aɪv ɡɑːt ə ˈlɑːtəv ˈbɑːksɪz/", "a lot of → /ə ˈlɑːtəv/."),
            minimal_pair(k + "1", [("straight", "/streɪt/"), ("trait", "/treɪt/")], 0, "straight có /str/.", CLUSTER),
            stress(k + "1", "furniture", ["fur", "ni", "ture"], 0, "FUR-ni-ture: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Chuyển nhà", ["a2-pack", "a2-unpack", "a2-van", "a2-move-in", "a2-move-out", "a2-fully-booked",
                                  "a2-washing-machine", "a2-wardrobe", "a2-lease", "a2-several", "a2-whole", "a2-hardly-any"], [
            mc("\"Move out\" nghĩa là gì?", ["dọn đi", "dọn đến", "dọn dẹp"], 0, "move out = rời nhà cũ.", "vocab:moving"),
            mc("\"Van\" là gì?", ["xe tải nhỏ", "xe máy", "xe buýt"], 0, "van = xe tải nhỏ.", "vocab:moving"),
            mc("\"Saturday is fully booked\" nghĩa là gì?", ["Thứ Bảy đã kín lịch.", "Thứ Bảy còn trống.", "Thứ Bảy nghỉ."], 0, "fully booked = hết chỗ.", "vocab:moving"),
            mc("\"I've got hardly any furniture\" nghĩa là gì?", ["Tôi hầu như không có đồ đạc.", "Tôi có rất nhiều đồ.", "Tôi vừa mua đồ."], 0, "hardly any = gần như không có.", G19),
        ]),
        grammar("Kế hoạch chuyển nhà: to V hay V-ing?",
                "plan / decide / hope / need / want + to V: We've decided to hire a van. start / finish / stop / avoid + V-ing: "
                "I've finished packing. Let's avoid moving on Saturday. Ôn số lượng: How many boxes? How much furniture?",
                "g21-verb-ing-to", [
            fill("We've decided ___ (hire) a van.", ["to hire"], "decide + to V.", G21),
            fill("Have you finished ___ (pack) the kitchen?", ["packing"], "finish + V-ing.", G21),
            mc("Let's avoid ___ on Saturday. It's very busy.", ["moving", "to move", "move"], 0, "avoid + V-ing.", G21),
            mc("How ___ furniture do you have?", ["much", "many", "few"], 0, "furniture không đếm được → much.", G19),
            error_correction("I hope finishing everything by Sunday.", 2, ["to finish"], "hope + to V: to finish.", G21),
            reorder("We started packing three days ago.", "start + V-ing.", G21),
            translate("Tôi cần thuê một chiếc xe tải nhỏ.", ["I need to hire a van.", "I need to rent a van."], "need + to V.", G21),
        ]),
        listening(k, "Gọi công ty chuyển nhà", [
            ("A", "Good morning, QuickMove. When do you want to move?"),
            ("B", "Hi. I need to move out of my flat on Saturday the twentieth. My lease ends that day."),
            ("A", "Let me check. I'm sorry, Saturday is fully booked. We have a lot of moves at the end of the month."),
            ("B", "Oh no. What about Friday?"),
            ("A", "Friday afternoon is free. How much furniture do you have?"),
            ("B", "Not much. A bed, a sofa, a wardrobe and a washing machine. And about twenty boxes."),
            ("A", "Then a small van is enough. Is there a lift in both buildings?"),
            ("B", "In the old one, yes. The new flat is on the third floor, and there's no lift."),
            ("A", "OK, we'll send three workers. Carrying a wardrobe up the stairs takes time."),
            ("B", "How much does it cost?"),
            ("A", "One million eight hundred thousand for the van and three workers."),
            ("B", "Can I move on Friday if my new flat isn't ready until Saturday?"),
            ("A", "We can keep your things in the van overnight for an extra three hundred thousand."),
            ("B", "Hmm. I'll ask the new landlord. Maybe he'll agree to give me the key on Friday."),
        ], [
            mc("Vì sao anh ấy phải chuyển vào thứ Bảy ngày 20?", ["His lease ends that day.", "He starts a new job.", "It's cheaper."], 0, "\"My lease ends that day.\"", "listening"),
            true_false("Saturday is available.", False, "\"Saturday is fully booked.\"", "listening"),
            numbers(k + "1", "And about twenty boxes.", "Anh ấy có khoảng bao nhiêu thùng đồ?", "NUMBER", ["20"], "twenty boxes."),
            mc("Vì sao cần ba người khuân vác?", ["There's no lift in the new building.", "He has a lot of furniture.", "It's raining."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "2", "One million eight hundred thousand.", "Giá thuê xe và người là bao nhiêu?", "NUMBER", ["1800000", "1,800,000"], "1,800,000."),
            mc("Suy luận: anh ấy sẽ làm gì tiếp theo?", ["ask the new landlord for the key on Friday", "move on Saturday with another company", "cancel the move"], 0, "Suy luận từ câu cuối.", "listening"),
        ]),
        reading("Bài viết: 10 mẹo chuyển nhà", "Ten tips for an easy move. Moving house is one of the most stressful things in life, but good planning helps. "
                "1. Start packing at least two weeks before. Don't leave everything until the last night! 2. Avoid moving at the end of the month "
                "if you can; vans are expensive and fully booked. 3. Decide what to throw away before you pack. 4. Use a few strong boxes, not a lot "
                "of weak ones. 5. Write the room on every box, for example \"kitchen\" or \"bedroom\". 6. Pack a small bag with things you need on "
                "the first night: a towel, a phone charger, some snacks and a little money. 7. Take photos of the old flat before you leave, so the "
                "landlord can't keep your deposit without a reason. 8. Ask a friend to help you, and promise to buy them dinner. 9. Remember to "
                "change your address at the bank. 10. Don't try to unpack everything on the first day.", [
            mc("Nên bắt đầu đóng gói khi nào?", ["at least two weeks before", "the night before", "one month before"], 0, "Tip 1.", "reading"),
            mc("Vì sao nên tránh chuyển nhà cuối tháng?", ["Vans are expensive and fully booked.", "It's too hot.", "Banks are closed."], 0, "Tip 2.", "reading"),
            mc("Nên viết gì lên mỗi thùng?", ["the room", "your name", "the price"], 0, "Tip 5.", "reading"),
            mc("Vì sao nên chụp ảnh căn hộ cũ?", ["so the landlord can't keep your deposit without a reason", "to post on social media", "to sell the furniture"], 0, "Tip 7.", "reading"),
            true_false("You should unpack everything on the first day.", False, "Tip 10.", "reading"),
        ]),
        speaking(["I need to move out on Saturday.", "Saturday is fully booked, so I've decided to move on Friday.", "We started packing three days ago."]),
    ]))

# L8 Planning a party ----------------------------------------------------------------------------------
k = lesson("l8")
lessons.append(a2_lesson(
    "a2-w5-l8-planning-a-party", "Planning a party",
    "Lên kế hoạch tiệc sinh nhật cho đồng nghiệp: bao nhiêu khách, mua bao nhiêu đồ, ngân sách ít thì làm sao. Ngữ pháp: quantifiers + enough; ôn G21.",
    [
        pronunciation("of và and đọc yếu trong danh sách", "Khi liệt kê: a box of cakes and a few bottles of juice → /ə ˈbɑːks əv keɪks ən ə fjuː ˈbɑːtəlz ə dʒuːs/. "
                      "Giọng lên ở từng món, xuống ở món cuối.", ["weak"], [
            weak(k + "1", "We need a box of cakes and some juice.", "/wi niːd ə ˈbɑːks ə keɪks ən səm dʒuːs/", "of → /ə/, and → /ən/."),
            mc("Khi đọc danh sách \"cakes, fruit and juice\", giọng ở 'juice' thế nào?", ["xuống ↘", "lên ↗"], 0, "Món cuối danh sách → xuống giọng.", "stress:intonation"),
            connected_gap_fill(k + "1", "Let's buy a few bags of ice.", "Let's buy a few bags {{1}} ice.", {"1": ["of"]}, "/lets baɪ ə fjuː bæɡz ə vaɪs/", "linking", "of + ice nối: /ə vaɪs/."),
            stress(k + "1", "decoration", ["dec", "o", "ra", "tion"], 2, "dec-o-RA-tion: nhấn âm trước -tion.", STRESS),
        ]),
        vocabulary("Tổ chức tiệc", ["a2-invitation", "a2-host", "a2-decorate", "a2-decoration", "a2-balloon", "a2-snack",
                                    "a2-budget", "a2-organize", "a2-surprise-party", "a2-bring-a-dish", "a2-plenty-of", "a2-extra"], [
            mc("\"Our budget is two million\" nghĩa là gì?", ["Ngân sách là hai triệu.", "Chúng ta tiêu hai triệu rồi.", "Bữa tiệc giá hai triệu."], 0, "budget = ngân sách.", "vocab:party"),
            mc("\"Everyone can bring a dish\" nghĩa là gì?", ["Mỗi người mang một món.", "Mỗi người mang một cái đĩa.", "Mỗi người rửa một cái bát."], 0, "bring a dish = mang theo món ăn.", "vocab:party"),
            mc("\"Surprise party\" là gì?", ["tiệc bất ngờ", "tiệc chia tay", "tiệc cưới"], 0, "surprise party = người được tổ chức không biết trước.", "vocab:party"),
            mc("\"Who's organizing the party?\" hỏi gì?", ["Ai tổ chức bữa tiệc?", "Ai đến bữa tiệc?", "Ai trả tiền?"], 0, "organize = tổ chức.", "vocab:party"),
        ]),
        grammar("Đủ chưa? Bao nhiêu?",
                "enough + danh từ: Have we got enough chairs? not enough money. too much / too many: That's too many cakes for twenty people. "
                "plenty of = nhiều, dư: We've got plenty of cups. Ôn G21: Let's plan to start at six. Who wants to buy the cake?",
                "g19-quantifiers", [
            fill("We don't have ___ money for a restaurant.", ["enough"], "Thiếu → not enough.", G19),
            fill("We've got ___ of cups. Don't buy any more. (dư)", ["plenty"], "plenty of = dư dả.", G19),
            mc("Three cakes for twenty people? That's too ___.", ["many", "much", "few"], 0, "cakes đếm được → too many.", G19),
            mc("Who wants ___ the balloons?", ["to buy", "buying", "buy"], 0, "Ôn G21: want + to V.", G21),
            error_correction("We need a few ice for the drinks.", 3, ["little"], "ice không đếm được → a little.", G19),
            reorder("How many people are coming to the party?", "How many + danh từ số nhiều…?", G19),
            translate("Chúng ta không có đủ ghế.", ["We don't have enough chairs.", "We haven't got enough chairs.", "There aren't enough chairs."], "not enough + chairs.", G19),
        ]),
        listening(k, "Tiệc sinh nhật chị Hoa", [
            ("A", "So, twenty people are coming to Hoa's party. What should we buy?"),
            ("B", "Our budget is only two million. A restaurant is too expensive, so let's have it in the meeting room."),
            ("A", "Good idea. Have we got enough chairs?"),
            ("B", "There are twelve in the meeting room. We can take a few more from the office."),
            ("A", "What about food? Pizza for twenty people costs a lot of money."),
            ("B", "Let's ask everyone to bring a dish. Then we only need to buy the cake and drinks."),
            ("A", "Perfect. How many cakes? Three?"),
            ("B", "That's too many. One big cake is enough. Hoa doesn't like very sweet things anyway."),
            ("A", "And drinks?"),
            ("B", "A few bottles of juice, some tea and plenty of water. No beer. It's at work."),
            ("A", "Decorations?"),
            ("B", "Just a few balloons. I've got plenty at home from my son's birthday."),
            ("A", "Great. Who's going to keep Hoa busy at four?"),
            ("B", "Her manager. He promised to take her to a fake meeting."),
            ("A", "Ha! And what time should people arrive?"),
            ("B", "Four fifteen. That gives us fifteen minutes to get everything ready."),
            ("A", "Is that enough time? We need to put out the food and the balloons."),
            ("B", "If a few people help, it's plenty."),
        ], [
            numbers(k + "1", "Our budget is only two million.", "Ngân sách là bao nhiêu?", "NUMBER", ["2000000", "2,000,000"], "two million."),
            mc("Tiệc tổ chức ở đâu?", ["in the meeting room", "at a restaurant", "at Hoa's house"], 0, "\"let's have it in the meeting room\"", "listening"),
            mc("Họ giải quyết chuyện đồ ăn thế nào?", ["Everyone brings a dish.", "They order pizza.", "The company pays."], 0, "\"ask everyone to bring a dish\"", "listening"),
            mc("Họ mua mấy cái bánh?", ["one big cake", "three cakes", "no cake"], 0, "\"One big cake is enough.\"", "listening"),
            true_false("They will buy a lot of balloons.", False, "Chị ấy có sẵn bóng ở nhà.", "listening"),
            mc("Suy luận: đây là loại tiệc gì?", ["a surprise party", "a farewell party", "a wedding"], 0, "Suy luận: quản lý đưa Hoa vào 'cuộc họp giả'.", "listening"),
        ]),
        reading("Tin nhắn nhóm", "Hi team! Secret message — please don't show Hoa! We're organizing a surprise party for her 30th birthday on Friday "
                "at 4:30 p.m. in Meeting Room 2. We have a small budget, so here's the plan: everyone, please bring a dish (something easy to eat "
                "without a knife). We already have plenty of rice and spring rolls, so maybe bring fruit, salad or snacks. Lan has agreed to buy "
                "the cake, and I'll get the drinks. We need a few more chairs — can people from the sales team bring theirs? Mr Duc has promised "
                "to keep Hoa in a \"meeting\" until 4:30. When you arrive, please be quiet and don't turn on the lights. We'd also like to give "
                "her a present. If you want to join, please put 50,000 dong in the envelope on my desk before Thursday. "
                "We're planning to buy her a cooking class, because she loves making cakes. Thanks! Trang", [
            mc("Hoa bao nhiêu tuổi?", ["30", "25", "40"], 0, "\"her 30th birthday\"", "reading"),
            mc("Nên mang món gì?", ["fruit, salad or snacks", "rice", "spring rolls"], 0, "Đã có cơm và nem.", "reading"),
            mc("Ai mua bánh?", ["Lan", "Trang", "Mr Duc"], 0, "\"Lan has agreed to buy the cake\"", "reading"),
            numbers(k + "2", "Please put fifty thousand dong in the envelope.", "Góp tiền quà bao nhiêu?", "NUMBER", ["50000", "50,000"], "50,000."),
            true_false("Guests should turn on the lights when they arrive.", False, "\"don't turn on the lights\"", "reading"),
        ]),
        speaking(["We don't have enough money for a restaurant.", "One big cake is enough.", "Let's ask everyone to bring a dish."]),
    ]))

# L9 Asking a neighbour for a favour -----------------------------------------------------------------------
k = lesson("l9")
lessons.append(a2_lesson(
    "a2-w5-l9-asking-a-neighbour", "Asking a neighbour for a favour",
    "Nhờ hàng xóm cho mèo ăn khi đi vắng: hỏi khéo, giải thích việc cần làm, đề nghị đáp lại. Ôn G21 (would you mind + V-ing, need to) và G19.",
    [
        pronunciation("Ôn: Would you mind…? và to yếu", "Would you mind → /ˈwʊdʒə maɪnd/; I need you to → /aɪ niːd juː tə/. "
                      "Lời nhờ lịch sự lên giọng cuối câu.", ["weak", "linking"], [
            connected_dictation(k + "1", "Would you mind feeding my cat?", "/ˈwʊdʒə maɪnd ˈfiːdɪŋ maɪ kæt/", "linking", "Would you → /ˈwʊdʒə/."),
            weak(k + "2", "You only need to give her a little food.", "/juː ˈoʊnli niːd tə ɡɪv ər ə ˈlɪtəl fuːd/", "to → /tə/; her → /ər/."),
            mc("Cuối câu \"Would you mind watering my plants?\" giọng thế nào?", ["lên ↗", "xuống ↘"], 0, "Lời nhờ dạng Yes/No → lên.", "stress:intonation"),
            stress(k + "1", "appreciate", ["ap", "pre", "ci", "ate"], 1, "ap-PRE-ci-ate: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Nhờ hàng xóm", ["a2-favor", "a2-water-the-plants", "a2-spare-key", "a2-parcel", "a2-keep-an-eye-on", "a2-upstairs",
                                    "a2-downstairs", "a2-pet-sitter", "a2-appreciate", "a2-in-return", "a2-feed", "a2-ladder"], [
            mc("\"Can you do me a favor?\" nghĩa là gì?", ["Bạn giúp tôi một việc được không?", "Bạn thích tôi không?", "Bạn làm ơn đi đi."], 0, "favor = việc giúp đỡ.", "vocab:neighbours"),
            mc("\"Keep an eye on my flat\" nghĩa là gì?", ["trông giúp căn hộ", "nhìn vào căn hộ", "khóa căn hộ"], 0, "keep an eye on = để mắt đến.", "vocab:neighbours"),
            mc("\"I really appreciate it\" nghĩa là gì?", ["Tôi rất cảm kích.", "Tôi rất tiếc.", "Tôi rất bận."], 0, "appreciate = biết ơn.", "vocab:neighbours"),
            mc("\"In return\" nghĩa là gì?", ["để đáp lại", "để trả lại tiền", "quay lại"], 0, "in return = đáp lễ.", "vocab:neighbours"),
        ]),
        grammar("Ôn: nhờ vả bằng to V và V-ing",
                "Would you mind + V-ing…? Could you…? I need you to + V. Don't forget to + V. Đề nghị đáp lại: I'm happy to + V… in return. "
                "Số lượng: just a little food, a few times a day.",
                "g21-verb-ing-to", [
            fill("Would you mind ___ (water) my plants this weekend?", ["watering"], "mind + V-ing.", G21),
            fill("You only need ___ (feed) her twice a day.", ["to feed"], "need + to V.", G21),
            mc("Please remember ___ the balcony door closed.", ["to keep", "keeping", "keep"], 0, "remember + to V (việc cần làm).", G21),
            mc("Just give her a ___ dry food in the morning.", ["little", "few", "many"], 0, "food không đếm được → a little.", G19),
            error_correction("I'm happy helping you in return.", 2, ["to help"], "happy + to V: to help.", G21),
            reorder("Could you take my parcel if I'm out?", "Could you + V…?", G21),
            translate("Cảm ơn chị rất nhiều. Tôi rất cảm kích.", ["Thank you so much. I really appreciate it.", "Thanks a lot. I really appreciate it."], "appreciate it.", G21),
        ]),
        listening(k, "Gõ cửa nhà bà Liên", [
            ("A", "Oh, hello! What can I do for you?"),
            ("B", "Hi, Mrs Lien. I'm sorry to bother you. Can I ask you a favour?"),
            ("A", "Of course. What is it?"),
            ("B", "I'm going to Da Nang for a work trip from Thursday to Sunday. Would you mind feeding my cat?"),
            ("A", "Hmm, I'd like to help, but I'm very busy this week. My grandchildren are visiting."),
            ("B", "I understand. It doesn't take long. You only need to give her a little food twice a day."),
            ("A", "Does she need anything else?"),
            ("B", "Some fresh water, and please check that the balcony door is closed."),
            ("A", "Twice a day is difficult for me. What about once, in the morning?"),
            ("B", "That's fine. I'll leave a lot of dry food in her bowl for the evening."),
            ("A", "OK then. Can your cat get along with children? Mine might want to play with her."),
            ("B", "She's very friendly. They're welcome to play with her."),
            ("A", "Good. Leave me the spare key tomorrow."),
            ("B", "Thank you so much. I really appreciate it. I'll bring you some dried squid from Da Nang in return!"),
        ], [
            mc("Anh ấy đi Đà Nẵng bao lâu?", ["from Thursday to Sunday", "one week", "the weekend only"], 0, "Theo hội thoại.", "listening"),
            mc("Vì sao bà Liên bận tuần này?", ["Her grandchildren are visiting.", "She is going away too.", "She is ill."], 0, "\"My grandchildren are visiting.\"", "listening"),
            mc("Cuối cùng bà Liên cho mèo ăn mấy lần một ngày?", ["once, in the morning", "twice a day", "three times"], 0, "\"What about once, in the morning?\" — \"That's fine.\"", "listening"),
            true_false("The cat is unfriendly with children.", False, "\"She's very friendly.\"", "listening"),
            mc("Anh ấy sẽ cảm ơn bằng gì?", ["some dried squid from Da Nang", "money", "a cake"], 0, "\"I'll bring you some dried squid\"", "listening"),
            mc("Suy luận: vì sao anh ấy để nhiều thức ăn khô trong bát?", ["for the evening meal", "because the cat is hungry", "to save money"], 0, "Suy luận: bà Liên chỉ đến buổi sáng.", "listening"),
        ]),
        reading("Thông báo trên bảng tin chung cư", "Notice board — Block B. Neighbours helping neighbours! Many of us travel for work or go back to our "
                "hometowns at Tet, and we all need help sometimes. This board is for small favours. Need someone to water your plants, feed your pet, "
                "take in a parcel or keep an eye on your flat? Write your name, flat number and dates on a card and pin it here. Want to help? "
                "Write \"I'm happy to help\" and your flat number on the card. A few rules: only ask for small, free favours — this is not a "
                "business; never leave a spare key with someone you don't know well; and please remember to say thank you. Last month, more "
                "than fifteen neighbours helped each other. Mrs Lien in B12 has looked after six cats this year! If you have any questions, "
                "talk to the building office on the ground floor. The office is open every day from 8 a.m. to 6 p.m.", [
            mc("Bảng tin dùng để làm gì?", ["small favours between neighbours", "selling things", "renting flats"], 0, "Theo thông báo.", "reading"),
            mc("Nếu muốn giúp, viết gì lên thẻ?", ["\"I'm happy to help\" and your flat number", "your phone number and price", "nothing"], 0, "Theo thông báo.", "reading"),
            true_false("You can charge money for a favour.", False, "\"this is not a business\"", "reading"),
            numbers(k + "1", "Mrs Lien has looked after six cats this year.", "Bà Liên đã trông bao nhiêu con mèo năm nay?", "NUMBER", ["6"], "six cats."),
            mc("Quy tắc về chìa khóa dự phòng?", ["Never leave it with someone you don't know well.", "Always leave it at the office.", "Give it to everyone."], 0, "Theo thông báo.", "reading"),
        ]),
        speaking(["Would you mind feeding my cat?", "You only need to give her a little food.", "I really appreciate it."]),
    ]))

# Checkpoint lesson (week review) ----------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a2-w5-review", "title": "Week 5 review", "estimatedMinutes": 30,
    "description": "Ôn tập tuần 5: much / many / a few / a little / too much / enough, động từ + to V hay V-ing; mua sắm, nấu ăn, thuê nhà và nhờ vả.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 5",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý, có một trục trặc cần xử lý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 6 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a2-w5-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "PRONUNCIATION"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("How ___ sugar do you take in your coffee?", ["much"], "sugar không đếm được → much.", G19),
            fill("I've only got a ___ friends in this city.", ["few"], "friends đếm được → a few.", G19),
            mc("There are too ___ people on this bus.", ["many", "much", "little"], 0, "people → too many.", G19),
            mc("Is there ___ milk for everyone?", ["enough", "too", "a few"], 0, "enough + danh từ.", G19),
            mc("I enjoy ___ for my friends.", ["cooking", "to cook", "cook"], 0, "enjoy + V-ing.", G21),
            mc("We've decided ___ a bigger flat.", ["to rent", "renting", "rent"], 0, "decide + to V.", G21),
            fill("Would you mind ___ (close) the window?", ["closing"], "mind + V-ing.", G21),
            error_correction("I want buying a new sofa.", 2, ["to buy"], "want + to V.", G21),
            error_correction("We haven't got many rice left.", 3, ["much"], "rice không đếm được → much.", G19),
            reorder("Have you finished packing your boxes?", "finish + V-ing.", G21),
            translate("Tôi định nấu một ít súp.", ["I'm planning to cook a little soup.", "I plan to make some soup.", "I'm going to make some soup."], "plan + to V.", G21),
            weak(k + "1", "We need to buy a lot of ice.", "/wi niːd tə baɪ ə ˈlɑːtə vaɪs/", "need to → /tə/; a lot of ice → nối liền."),
        ],
    }],
})

# AI role-play (Task D13): one scenario per situation lesson.
ROLE_PLAYS = {
    "a2-w5-l1-grocery-shopping": "a2-w5-grocery-shopping",
    "a2-w5-l2-following-a-recipe": "a2-w5-following-a-recipe",
    "a2-w5-l3-at-the-market": "a2-w5-at-the-market",
    "a2-w5-l4-ordering-food-online": "a2-w5-ordering-food-online",
    "a2-w5-l5-renting-a-flat": "a2-w5-renting-a-flat",
    "a2-w5-l6-asking-for-repairs": "a2-w5-asking-for-repairs",
    "a2-w5-l7-moving-house": "a2-w5-moving-house",
    "a2-w5-l8-planning-a-party": "a2-w5-planning-a-party",
    "a2-w5-l9-asking-a-neighbour": "a2-w5-asking-a-neighbour",
}

finish(lessons, {
    "slug": "a2-week-5", "title": "Week 5 · Home and Food", "track": "CORE", "orderIndex": 5,
    "description": "Đi siêu thị, nấu theo công thức, đi chợ, đặt đồ ăn online, thuê nhà, gọi sửa chữa, chuyển nhà, tổ chức tiệc và nhờ hàng xóm. "
                   "Ngữ pháp: much / many / a few / a little / too much / enough và động từ + to V hay V-ing.",
    "icon": "utensils", "emoji": "🍳", "color": "rose",
}, ROLE_PLAYS)
