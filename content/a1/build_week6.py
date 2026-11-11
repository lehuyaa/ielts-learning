"""Authoring source for A1 Week 6 · Food, Clothes and Health.

Grammar: G12 some / any, countable and uncountable nouns, How much / How many ·
G13 like / love + -ing and would like · review G3-G4, G6. Sounds: diphthongs
in sentences (/eɪ/, /aɪ/, /oʊ/, /aʊ/) · final /p/–/b/, /t/–/d/, /k/–/ɡ/ ·
consonant clusters. Helpers: lesson_kit.py.

Usage (from content/a1):
    python3 build_week6.py [--vocab ../a1-vocabulary/out/a1_rows.json]
Outputs: week-6.json, audio_manifest_week-6.tsv
"""
from lesson_kit import *  # noqa: F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week

start_week(
    6,
    # Speaker genders per dialogue (A, B, C…), for the TTS voices.
    dialogue_voices={"l1": "FM", "l2": "MF", "l3": "MF", "l4": "FM", "l5": "FM",
                     "l6": "MF", "l7": "FM", "l8": "MF", "l9": "FM"},
    reading_genres={"l1": "ARTICLE", "l2": "ARTICLE", "l3": "MENU", "l4": "NOTICE", "l5": "MESSAGE",
                    "l6": "NOTICE", "l7": "MESSAGE", "l8": "EMAIL", "l9": "ARTICLE"},
)

G3 = "grammar:g3-present-simple"
G4 = "grammar:g4-present-continuous"
G6 = "grammar:g6-adjectives-comparison"
G7 = "grammar:g7-can-must-should"
G12 = "grammar:g12-some-any-quantity"
G13 = "grammar:g13-like-ing-would-like"
FINAL = "sound:final-consonants"
CLUSTERS = "sound:clusters"
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence / word was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


# L1 Cooking at home ------------------------------------------------------------
k = lesson("l1")
lessons.append({
    "slug": "a1-w6-l1-cooking-at-home", "title": "Cooking at home",
    "description": "Nấu ăn ở nhà: cần gì, còn gì trong bếp. some / any, danh từ đếm được và không đếm được.",
    "activities": [
        pronunciation("/eɪ/ và /e/", "/eɪ/ là nguyên âm đôi: bắt đầu từ /e/ rồi lướt sang /ɪ/ (như 'ây'); /e/ ngắn, không lướt. taste ≠ test, late ≠ let.", ["eɪ", "e"], [
            minimal_pair(k + "1", [("taste", "/teɪst/"), ("test", "/test/")], 0, "'taste' có /eɪ/: lướt 'ây'.", "sound:eɪ"),
            minimal_pair(k + "2", [("late", "/leɪt/"), ("let", "/let/")], 1, "'let' có /e/ ngắn.", "sound:e"),
            heard(k + "1", "Bake the cake for an hour.", ["Bake the cake for an hour.", "Back the cake for an hour."], 0, "bake /beɪk/ và cake /keɪk/ đều có /eɪ/.", "sound:eɪ"),
            ipa_to_word("/pleɪt/", ["plate", "plat", "plot"], 0, "plate /pleɪt/ có /eɪ/.", "sound:eɪ"),
        ]),
        vocabulary("Trong bếp", ["a1-kitchen", "a1-cook-verb", "a1-egg", "a1-rice", "a1-meat", "a1-chicken",
                                 "a1-vegetable", "a1-tomato", "a1-sugar", "a1-knife", "a1-bowl", "a1-plate"], [
            mc("\"Chop the onions\" nghĩa là gì?", ["thái hành", "rửa hành", "rán hành"], 0, "chop = thái, băm.", "vocab:cooking"),
            mc("\"Fry the eggs\" nghĩa là gì?", ["rán trứng", "luộc trứng", "đánh trứng"], 0, "fry = rán; boil = luộc.", "vocab:cooking"),
            mc("Từ nào KHÔNG đếm được?", ["rice", "egg", "tomato"], 0, "rice (gạo) không đếm được: some rice, không nói a rice.", G12),
        ]),
        grammar("some / any trong bếp", "some + danh từ số nhiều / không đếm được trong câu khẳng định; any trong câu phủ định và câu hỏi. Danh từ không đếm được (rice, milk, water, sugar) không có số nhiều, không đi với a/an.", "g12-some-any-quantity", [
            fill("We need ___ eggs for the cake.", ["some"], "Câu khẳng định → some.", G12),
            fill("Is there ___ milk in the fridge?", ["any"], "Câu hỏi → any.", G12),
            mc("We don't have ___ rice. Can you buy some?", ["any", "some", "a"], 0, "Câu phủ định → any.", G12),
            error_correction("I need a sugar for my coffee.", 2, ["some"], "sugar không đếm được, không dùng a: some sugar.", G12),
            translate("Trong tủ lạnh có ít rau.", ["There are some vegetables in the fridge.", "There are some vegetables in the refrigerator.", "We have some vegetables in the fridge."], "There are + some vegetables.", G12),
        ]),
        listening(k, "Nấu bữa tối", [
            ("A", "What are you cooking tonight?"), ("B", "Fried rice with chicken. Is there any rice?"),
            ("A", "Yes, there's some in the cupboard. But there isn't any chicken."), ("B", "Oh no. Are there any eggs?"),
            ("A", "Yes, there are six eggs."), ("B", "OK, let's make egg fried rice. Can you chop some onions?"),
            ("A", "Sure. How many do you need?"), ("B", "Just two, please."),
        ], [
            mc("Họ định nấu món gì lúc đầu?", ["fried rice with chicken", "chicken soup", "an omelette"], 0, "\"Fried rice with chicken.\"", "listening"),
            true_false("There is some chicken.", False, "\"there isn't any chicken\"", "listening"),
            numbers(k + "1", "Yes, there are six eggs.", "Còn mấy quả trứng?", "NUMBER", ["6"], "six = 6."),
            mc("Cần mấy củ hành?", ["two", "six", "one"], 0, "\"Just two, please.\"", "listening"),
        ]),
        reading("Công thức trứng rán cà chua", "Tomato eggs (for 2 people). You need: 3 eggs, 2 tomatoes, some spring onions, a little salt and sugar, some oil. 1. Cut the tomatoes into small pieces. 2. Beat the eggs in a bowl with a little salt. 3. Fry the eggs for one minute and put them on a plate. 4. Fry the tomatoes for three minutes and add some sugar. 5. Put the eggs back in and add the spring onions. Eat it with rice!", [
            mc("Món này cho mấy người?", ["2 people", "3 people", "4 people"], 0, "\"for 2 people\"", "reading"),
            mc("Cần mấy quả trứng?", ["3", "2", "5"], 0, "\"3 eggs\"", "reading"),
            true_false("You fry the tomatoes first.", False, "Rán trứng trước (bước 3), rồi mới đến cà chua (bước 4).", "reading"),
            true_false("You eat it with rice.", True, "\"Eat it with rice!\"", "reading"),
        ]),
        speaking(["Is there any rice?", "We need some eggs.", "There isn't any chicken."]),
    ],
})

# L2 Healthy habits -------------------------------------------------------------
k = lesson("l2")
lessons.append({
    "slug": "a1-w6-l2-healthy-habits", "title": "Healthy habits",
    "description": "Thói quen tốt cho sức khỏe: ăn uống, ngủ, tập thể dục. like / love / hate + V-ing.",
    "activities": [
        pronunciation("/aɪ/ và /eɪ/", "/aɪ/: mở rộng miệng 'a' rồi lướt sang 'i' (như 'ai'); /eɪ/: từ 'e' lướt sang 'i' (như 'ây'). bike ≠ bake, white ≠ wait.", ["aɪ", "eɪ"], [
            minimal_pair(k + "1", [("bike", "/baɪk/"), ("bake", "/beɪk/")], 0, "'bike' có /aɪ/.", "sound:aɪ"),
            minimal_pair(k + "2", [("white", "/waɪt/"), ("wait", "/weɪt/")], 1, "'wait' có /eɪ/.", "sound:eɪ"),
            minimal_pair(k + "3", [("line", "/laɪn/"), ("lane", "/leɪn/")], 0, "'line' có /aɪ/.", "sound:aɪ"),
            heard(k + "1", "I like cycling at night.", ["I like cycling at night.", "I lake cycling at night."], 0, "like, cycling, night: đều có /aɪ/.", "sound:aɪ"),
        ]),
        vocabulary("Sống khỏe", ["a1-healthy", "a1-health", "a1-exercise", "a1-sleep", "a1-water", "a1-fruit",
                                 "a1-vegetable", "a1-gym", "a1-swimming", "a1-walk", "a1-early", "a1-every"], [
            mc("\"Healthy food\" là gì?", ["đồ ăn tốt cho sức khỏe", "đồ ăn nhanh", "đồ ăn ngon"], 0, "healthy = khỏe mạnh, tốt cho sức khỏe.", "vocab:health"),
            mc("\"I work out three times a week\" nghĩa là gì?", ["Tôi tập thể dục ba lần một tuần", "Tôi làm việc ba ngày một tuần", "Tôi ra ngoài ba lần một tuần"], 0, "work out = tập luyện.", "vocab:health"),
            mc("\"Junk food\" là gì?", ["đồ ăn vặt không tốt cho sức khỏe", "đồ ăn thừa", "đồ ăn chay"], 0, "junk food: khoai tây chiên, nước ngọt…", "vocab:health"),
        ]),
        grammar("like / love / hate + V-ing", "Nói sở thích chung: like, love, enjoy, hate, don't mind + V-ing. I love swimming. She hates getting up early. Câu hỏi: Do you like running?", "g13-like-ing-would-like", [
            fill("I love ___ (swim) in the morning.", ["swimming"], "love + V-ing: swimming (gấp đôi m).", G13),
            fill("My husband hates ___ (get) up early.", ["getting"], "hate + V-ing: getting.", G13),
            mc("Do you enjoy ___?", ["running", "run", "to running"], 0, "enjoy + V-ing.", G13),
            error_correction("She likes walk to work.", 2, ["walking"], "likes + V-ing: walking.", G13),
            transform("He likes cooking.", "NEGATIVE", ["He doesn't like cooking.", "He does not like cooking."], "likes → doesn't like.", G13),
        ]),
        listening(k, "Bí quyết khỏe mạnh", [
            ("A", "You look great, Dad! What's your secret?"), ("B", "I go to bed early and I get up at six."),
            ("A", "Every day?"), ("B", "Yes. Then I walk in the park for forty minutes. I love walking."),
            ("A", "What about food?"), ("B", "I eat a lot of vegetables and I don't drink soft drinks."),
            ("A", "Do you like going to the gym?"), ("B", "No, I hate it! It's too noisy."),
        ], [
            numbers(k + "1", "I go to bed early and I get up at six.", "Ông dậy lúc mấy giờ?", "TIME", ["6:00"], "six = 6 giờ."),
            numbers(k + "2", "Then I walk in the park for forty minutes.", "Ông đi bộ bao nhiêu phút?", "NUMBER", ["40"], "FOR-ty = 40."),
            true_false("He loves going to the gym.", False, "\"No, I hate it! It's too noisy.\"", "listening"),
        ]),
        reading("5 thói quen tốt", "Five healthy habits. 1. Drink a lot of water — about two litres a day. 2. Sleep seven or eight hours. Don't use your phone in bed. 3. Move every day. You don't need a gym: walking and cycling are great. 4. Eat fruit and vegetables at every meal. 5. Eat less sugar. Many people love drinking milk tea, but it has a lot of sugar. Try one habit this week!", [
            mc("Nên uống bao nhiêu nước mỗi ngày?", ["about two litres", "one glass", "five litres"], 0, "\"about two litres a day\"", "reading"),
            mc("Nên ngủ bao nhiêu tiếng?", ["seven or eight hours", "five hours", "ten hours"], 0, "\"Sleep seven or eight hours.\"", "reading"),
            true_false("You need a gym to move every day.", False, "\"You don't need a gym\"", "reading"),
            true_false("Milk tea has a lot of sugar.", True, "\"it has a lot of sugar\"", "reading"),
        ]),
        speaking(["I love walking in the park.", "I hate getting up early.", "I drink a lot of water."]),
    ],
})

# L3 Breakfast at a café --------------------------------------------------------
k = lesson("l3")
lessons.append({
    "slug": "a1-w6-l3-breakfast-at-a-cafe", "title": "Breakfast at a café",
    "description": "Gọi đồ ăn sáng ở quán cà phê: I'd like…, Would you like…? some / any. Âm cuối /t/ và /d/.",
    "activities": [
        pronunciation("Âm cuối /t/ và /d/", "/t/ cuối từ: bật nhẹ, không rung cổ; /d/ cuối từ: rung cổ, nguyên âm trước nó dài hơn một chút. Người Việt hay nuốt mất âm cuối: write ≠ ride, white ≠ wide.", ["t", "d"], [
            minimal_pair(k + "1", [("write", "/raɪt/"), ("ride", "/raɪd/")], 1, "'ride' kết thúc bằng /d/: rung cổ, nguyên âm dài hơn.", FINAL),
            minimal_pair(k + "2", [("seat", "/siːt/"), ("seed", "/siːd/")], 0, "'seat' kết thúc bằng /t/.", FINAL),
            minimal_pair(k + "3", [("bet", "/bet/"), ("bed", "/bed/")], 1, "'bed' kết thúc bằng /d/.", FINAL),
            heard(k + "1", "I'd like some bread.", ["I'd like some bread.", "I like some bread."], 0, "I'd: có /d/ rất nhẹ — nghe kỹ để phân biệt I'd like (muốn) và I like (thích).", FINAL),
        ]),
        vocabulary("Bữa sáng", ["a1-breakfast", "a1-cafe", "a1-coffee", "a1-tea", "a1-milk", "a1-bread",
                                "a1-butter", "a1-cheese", "a1-sandwich", "a1-juice", "a1-menu", "a1-order"], [
            mc("\"Black coffee\" là gì?", ["cà phê không sữa", "cà phê đá", "cà phê đen có sữa"], 0, "black coffee = cà phê đen, không sữa.", "vocab:cafe"),
            mc("\"For here or to go?\" nghĩa là gì?", ["Dùng ở đây hay mang đi?", "Ở đây hay chỗ khác?", "Bạn đến đây chưa?"], 0, "Câu nhân viên hay hỏi khi gọi đồ.", "vocab:cafe"),
            mc("\"Toast\" là gì?", ["bánh mì nướng", "bánh ngọt", "bánh quy"], 0, "toast = bánh mì nướng lát.", "vocab:cafe"),
        ]),
        grammar("would like: gọi món và mời", "I'd like + danh từ (I'd like a coffee) hoặc I'd like + to + động từ (I'd like to order). Mời: Would you like some…? — Yes, please. / No, thank you. Khác với Do you like…? (hỏi sở thích).", "g13-like-ing-would-like", [
            fill("I'd ___ a cup of tea, please.", ["like"], "I'd like + danh từ.", G13),
            fill("Would you like ___ milk in your coffee? (mời)", ["some"], "Lời mời dùng some, kể cả là câu hỏi.", G12),
            mc("___ you like some toast? — Yes, please.", ["Would", "Do", "Are"], 0, "Lời mời → Would you like…?", G13),
            error_correction("I'd like to ordering now, please.", 3, ["order"], "would like + to + động từ nguyên mẫu: to order.", G13),
            translate("Cho tôi một ly nước cam.", ["I'd like an orange juice, please.", "I'd like a glass of orange juice, please.", "I would like an orange juice.", "Can I have an orange juice, please?"], "I'd like + an orange juice.", G13),
        ]),
        listening(k, "Gọi đồ ăn sáng", [
            ("A", "Good morning. What would you like?"), ("B", "I'd like a cheese sandwich and a black coffee, please."),
            ("A", "Would you like any sugar?"), ("B", "No, thanks. Do you have any fresh juice?"),
            ("A", "Yes, we have orange and mango."), ("B", "A small mango juice, please."),
            ("A", "For here or to go?"), ("B", "For here. How much is that?"),
            ("A", "That's ninety-five thousand dong."),
        ], [
            mc("Anh ấy gọi bánh mì kẹp gì?", ["a cheese sandwich", "a chicken sandwich", "an egg sandwich"], 0, "\"a cheese sandwich\"", "listening"),
            true_false("He wants sugar in his coffee.", False, "\"No, thanks.\"", "listening"),
            mc("Anh ấy gọi nước ép gì?", ["mango", "orange", "apple"], 0, "\"A small mango juice, please.\"", "listening"),
            numbers(k + "1", "That's ninety-five thousand dong.", "Tổng bao nhiêu nghìn đồng?", "NUMBER", ["95", "95000", "95,000", "95.000"], "NINE-ty-five = 95."),
        ]),
        reading("Thực đơn bữa sáng", "Sunny Cafe — breakfast menu (7 a.m. – 11 a.m.). Toast with butter and jam: 35,000. Cheese sandwich: 45,000. Egg and bread (banh mi op la): 40,000. Fruit bowl: 50,000. Drinks: black coffee 25,000, milk coffee 30,000, tea 20,000, fresh orange or mango juice 35,000. Breakfast set: any sandwich + any coffee = 65,000. Free water.", [
            mc("Quán phục vụ bữa sáng đến mấy giờ?", ["11 a.m.", "10 a.m.", "7 a.m."], 0, "\"7 a.m. – 11 a.m.\"", "reading"),
            mc("Một ly cà phê sữa giá bao nhiêu?", ["30,000", "25,000", "35,000"], 0, "\"milk coffee 30,000\"", "reading"),
            true_false("A sandwich and a coffee in the breakfast set cost 65,000.", True, "\"any sandwich + any coffee = 65,000\"", "reading"),
            true_false("You have to pay for water.", False, "\"Free water.\"", "reading"),
        ]),
        speaking(["I'd like a black coffee, please.", "Would you like some sugar?", "Do you have any fresh juice?"]),
    ],
})

# L4 Clothes shopping -----------------------------------------------------------
k = lesson("l4")
lessons.append({
    "slug": "a1-w6-l4-clothes-shopping", "title": "Clothes shopping",
    "description": "Mua quần áo: tìm cỡ, thử đồ, so sánh giá. Hiện tại tiếp diễn (I'm looking for…) và so sánh hơn. Cụm phụ âm đầu.",
    "activities": [
        pronunciation("Cụm phụ âm đầu: dr, tr, cl, sk, sh-", "Đọc liền hai phụ âm, không chèn nguyên âm 'ơ' vào giữa: dress (không phải 'đơ-res'), try, clothes, skirt.", [], [
            heard(k + "1", "I'm trying on a dress.", ["I'm trying on a dress.", "I'm tying on a dress."], 0, "try /traɪ/: t-r đọc liền.", CLUSTERS),
            heard(k + "2", "Where are the skirts?", ["Where are the skirts?", "Where are the shirts?"], 0, "skirt /skɜːrt/: s-k đọc liền.", CLUSTERS),
            ipa_to_word("/kloʊðz/", ["clothes", "close", "cloth"], 0, "clothes /kloʊðz/: k-l liền, đuôi /ðz/.", CLUSTERS),
            ipa_to_word("/dres/", ["dress", "dresses", "dear"], 0, "dress /dres/: d-r đọc liền.", CLUSTERS),
        ]),
        vocabulary("Quần áo", ["a1-clothes", "a1-shirt", "a1-t-shirt", "a1-jeans", "a1-dress-noun", "a1-skirt",
                               "a1-jacket", "a1-shoe", "a1-size", "a1-try-on", "a1-cheap", "a1-expensive"], [
            mc("\"Can I try it on?\" nghĩa là gì?", ["Tôi mặc thử được không?", "Tôi mua được không?", "Tôi đổi được không?"], 0, "try on = mặc thử.", "vocab:clothes"),
            mc("\"The fitting room\" là gì?", ["phòng thử đồ", "quầy thu ngân", "kho hàng"], 0, "fitting room = phòng thử đồ.", "vocab:clothes"),
            mc("\"It's too tight\" nghĩa là gì?", ["Chật quá", "Rộng quá", "Dài quá"], 0, "tight = chật; loose = rộng.", "vocab:clothes"),
        ]),
        grammar("I'm looking for… và so sánh khi mua đồ", "Hiện tại tiếp diễn cho việc đang làm: I'm looking for a jacket. So sánh: This one is cheaper / bigger than that one; more expensive than; Do you have it in a bigger size?", "g6-adjectives-comparison", [
            fill("I ___ (look) for a white shirt. (đang tìm)", ["'m looking", "am looking"], "Đang làm → am looking.", G4),
            fill("This jacket is ___ (cheap) than that one.", ["cheaper"], "cheap → cheaper than.", G6),
            mc("Do you have this in a ___ size? It's too small.", ["bigger", "big", "biggest"], 0, "So sánh hơn: bigger (gấp đôi g).", G6),
            error_correction("These jeans are cheapest than those.", 3, ["cheaper"], "So sánh hai thứ với than → cheaper.", G6),
            reorder("Can I try this dress on?", "Can I + try + this dress + on?", G4),
        ]),
        listening(k, "Mua áo khoác", [
            ("A", "Hi. Can I help you?"), ("B", "Yes, I'm looking for a jacket for the winter."),
            ("A", "What about this black one? It's very warm."), ("B", "It's nice. Do you have it in a medium?"),
            ("A", "Yes, here you are. The fitting room is over there."), ("B", "Thanks. Hmm, it's a bit tight. Do you have a large?"),
            ("A", "Sorry, we don't. But this grey one is bigger and cheaper."), ("B", "OK, I'll try it."),
        ], [
            mc("Cô ấy tìm gì?", ["a jacket", "a dress", "a pair of jeans"], 0, "\"I'm looking for a jacket\"", "listening"),
            mc("Áo đen cỡ M thế nào?", ["a bit tight", "too big", "too long"], 0, "\"it's a bit tight\"", "listening"),
            true_false("The grey jacket is more expensive.", False, "\"this grey one is bigger and cheaper\"", "listening"),
        ]),
        reading("Biển khuyến mãi", "Summer sale at Blue Fashion! All T-shirts: 99,000 dong. Jeans: buy one, get one 50% off. Dresses and skirts: 30% off. Shoes are not on sale. You can change your clothes within 7 days — please keep your receipt. Fitting rooms are on the second floor. Open 9 a.m. – 10 p.m.", [
            mc("Áo phông giá bao nhiêu?", ["99,000 dong", "50% off", "30% off"], 0, "\"All T-shirts: 99,000 dong.\"", "reading"),
            mc("Váy được giảm bao nhiêu?", ["30%", "50%", "10%"], 0, "\"Dresses and skirts: 30% off.\"", "reading"),
            true_false("Shoes are on sale.", False, "\"Shoes are not on sale.\"", "reading"),
            true_false("You can change clothes within 7 days.", True, "\"You can change your clothes within 7 days\"", "reading"),
        ]),
        speaking(["I'm looking for a jacket.", "Can I try it on?", "Do you have it in a bigger size?"]),
    ],
})

# L5 Describing clothes ---------------------------------------------------------
k = lesson("l5")
lessons.append({
    "slug": "a1-w6-l5-describing-clothes", "title": "Describing clothes",
    "description": "Tả quần áo ai đó đang mặc: màu sắc, kiểu dáng. She's wearing a red dress. Tính từ đứng trước danh từ.",
    "activities": [
        pronunciation("/oʊ/ và /ɔː/", "/oʊ/: từ 'ô' lướt sang 'u' (coat, no, phone); /ɔː/: 'o' tròn môi, kéo dài, không lướt (bought, walk). coat ≠ caught.", ["oʊ", "ɔː"], [
            minimal_pair(k + "1", [("coat", "/koʊt/"), ("caught", "/kɔːt/")], 0, "'coat' có /oʊ/: lướt 'ôu'.", "sound:oʊ"),
            minimal_pair(k + "2", [("boat", "/boʊt/"), ("bought", "/bɔːt/")], 1, "'bought' có /ɔː/.", "sound:ɔː"),
            ipa_to_word("/ˈjeloʊ/", ["yellow", "yell", "yeah"], 0, "yellow /ˈjeloʊ/ kết thúc bằng /oʊ/.", "sound:oʊ"),
            heard(k + "1", "He's wearing an old coat.", ["He's wearing an old coat.", "He's wearing an old cot."], 0, "old /oʊld/ và coat /koʊt/: lướt /oʊ/.", "sound:oʊ"),
        ]),
        vocabulary("Màu sắc và kiểu dáng", ["a1-wear", "a1-red", "a1-blue", "a1-black", "a1-white", "a1-green",
                                            "a1-long", "a1-short", "a1-pretty", "a1-coat", "a1-hat", "a1-pants"], [
            mc("\"She's wearing a long skirt\" nghĩa là gì?", ["Cô ấy đang mặc váy dài", "Cô ấy thích váy dài", "Cô ấy mua váy dài"], 0, "wear = mặc, đội, đeo.", "vocab:clothes"),
            mc("\"Striped\" là kiểu gì?", ["kẻ sọc", "chấm bi", "trơn"], 0, "striped = có sọc; spotted = chấm bi; plain = trơn.", "vocab:clothes"),
            mc("Màu \"grey\" là màu gì?", ["xám", "xanh lá", "nâu"], 0, "grey (Anh) = gray (Mỹ) = xám.", "vocab:clothes"),
        ]),
        grammar("She's wearing… + tính từ trước danh từ", "Tả quần áo đang mặc: hiện tại tiếp diễn (He's wearing a blue shirt). Tính từ đứng TRƯỚC danh từ, không thêm -s: a red dress, black shoes (không nói shoes blacks).", "g4-present-continuous", [
            fill("Look! Lan ___ (wear) a beautiful dress today.", ["is wearing", "'s wearing"], "Đang mặc → is wearing.", G4),
            mc("He's wearing ___.", ["black shoes", "shoes black", "blacks shoes"], 0, "Tính từ trước danh từ, không thêm -s.", G6),
            fill("My boss usually ___ (wear) a suit. (thói quen)", ["wears"], "Thói quen → hiện tại đơn: wears.", G3),
            error_correction("He's wearing a blacks jacket.", 3, ["black"], "Tính từ không thêm -s: a black jacket.", G6),
            translate("Anh ấy đang mặc áo sơ mi trắng.", ["He's wearing a white shirt.", "He is wearing a white shirt."], "is wearing + a white shirt.", G4),
        ]),
        listening(k, "Tìm người trong bữa tiệc", [
            ("A", "Which one is your sister? There are so many people here."), ("B", "She's over there, near the window."),
            ("A", "Is she wearing a red dress?"), ("B", "No, that's her friend. My sister is wearing a long blue dress."),
            ("A", "And white shoes?"), ("B", "Yes! And she has a small black bag."),
            ("A", "Oh, I see her now. She looks lovely."),
        ], [
            mc("Chị gái mặc váy màu gì?", ["blue", "red", "white"], 0, "\"a long blue dress\"", "listening"),
            mc("Chị ấy đứng ở đâu?", ["near the window", "near the door", "at the bar"], 0, "\"near the window\"", "listening"),
            true_false("Her sister has a big white bag.", False, "\"a small black bag\"", "listening"),
        ]),
        reading("Tin nhắn hẹn gặp", "Hi Tuan, I'm at the airport now. My flight is late, so I'm waiting near Gate 5. I'm wearing a grey jacket, blue jeans and white trainers. I have a big black suitcase and a red backpack. I'm sitting next to the coffee shop. Call me when you arrive! Minh", [
            mc("Minh đang ở đâu?", ["at the airport, near Gate 5", "at a coffee shop in the city", "on the plane"], 0, "\"I'm at the airport… near Gate 5\"", "reading"),
            mc("Minh mặc áo khoác màu gì?", ["grey", "black", "red"], 0, "\"a grey jacket\"", "reading"),
            true_false("Minh has a red suitcase.", False, "Vali màu đen; ba lô màu đỏ.", "reading"),
            true_false("Minh's flight is late.", True, "\"My flight is late\"", "reading"),
        ]),
        speaking(["She's wearing a long blue dress.", "He's wearing black shoes.", "I'm wearing a grey jacket."]),
    ],
})

# L6 At the pharmacy ------------------------------------------------------------
k = lesson("l6")
lessons.append({
    "slug": "a1-w6-l6-at-the-pharmacy", "title": "At the pharmacy",
    "description": "Mua thuốc: nói triệu chứng, hỏi uống thế nào. Do you have anything for…? How many…? How much…? Âm cuối /k/ và /ɡ/.",
    "activities": [
        pronunciation("Âm cuối /k/ và /ɡ/", "/k/ cuối từ: bật hơi nhẹ, không rung cổ (back, pick); /ɡ/: rung cổ, nguyên âm trước dài hơn (bag, pig). Đừng nuốt âm cuối.", ["k", "ɡ"], [
            minimal_pair(k + "1", [("back", "/bæk/"), ("bag", "/bæɡ/")], 1, "'bag' kết thúc bằng /ɡ/: rung cổ.", FINAL),
            minimal_pair(k + "2", [("pick", "/pɪk/"), ("pig", "/pɪɡ/")], 0, "'pick' kết thúc bằng /k/.", FINAL),
            minimal_pair(k + "3", [("duck", "/dʌk/"), ("dug", "/dʌɡ/")], 0, "'duck' kết thúc bằng /k/.", FINAL),
            heard(k + "1", "Take two tablets a day.", ["Take two tablets a day.", "Tag two tablets a day."], 0, "take /teɪk/ kết thúc bằng /k/.", FINAL),
        ]),
        vocabulary("Ở hiệu thuốc", ["a1-pharmacy", "a1-medicine", "a1-headache", "a1-cough", "a1-fever", "a1-cold-noun",
                                    "a1-pain", "a1-stomach", "a1-sick", "a1-take", "a1-hurt", "a1-feel"], [
            mc("\"I have a sore throat\" nghĩa là gì?", ["Tôi bị đau họng", "Tôi bị đau răng", "Tôi bị ho"], 0, "sore throat = đau họng.", "vocab:health"),
            mc("\"Take one tablet three times a day\" nghĩa là gì?", ["Uống một viên, ngày ba lần", "Uống ba viên một lần", "Uống một viên trong ba ngày"], 0, "three times a day = ngày ba lần.", "vocab:health"),
            mc("\"Before meals\" nghĩa là gì?", ["trước bữa ăn", "sau bữa ăn", "trong bữa ăn"], 0, "before meals = trước khi ăn.", "vocab:health"),
        ]),
        grammar("anything for…? How many…? How much…?", "Hỏi thuốc: Do you have anything for a cough? Hỏi số viên (đếm được): How many tablets…? Hỏi lượng không đếm được hoặc giá: How much medicine / How much is it?", "g12-some-any-quantity", [
            fill("Do you have ___ for a headache?", ["anything"], "Câu hỏi → anything.", G12),
            fill("How ___ tablets do I take? — Two, after meals.", ["many"], "tablets đếm được → How many.", G12),
            mc("How ___ water should I drink?", ["much", "many", "long"], 0, "water không đếm được → How much.", G12),
            error_correction("How much tablets are in the box?", 1, ["many"], "tablets đếm được → How many.", G12),
            fill("You ___ drink a lot of water. (lời khuyên)", ["should"], "Lời khuyên → should.", G7),
        ]),
        listening(k, "Mua thuốc ho", [
            ("A", "Hello. How can I help you?"), ("B", "Hi. I have a bad cough and a sore throat. Do you have anything for it?"),
            ("A", "Do you have a fever?"), ("B", "No, I don't."),
            ("A", "OK. Try this syrup. Take one spoon three times a day, after meals."), ("B", "How many days do I take it for?"),
            ("A", "Five days. If you don't feel better, see a doctor."), ("B", "Thank you. How much is it?"),
            ("A", "Sixty-five thousand dong."),
        ], [
            mc("Cô ấy bị gì?", ["a cough and a sore throat", "a headache and a fever", "a stomach ache"], 0, "\"a bad cough and a sore throat\"", "listening"),
            mc("Uống thuốc thế nào?", ["one spoon three times a day, after meals", "two spoons before meals", "one spoon at night"], 0, "\"one spoon three times a day, after meals\"", "listening"),
            numbers(k + "1", "Five days.", "Uống trong mấy ngày?", "NUMBER", ["5"], "five = 5."),
            numbers(k + "2", "Sixty-five thousand dong.", "Thuốc giá bao nhiêu nghìn đồng?", "NUMBER", ["65", "65000", "65,000", "65.000"], "SIX-ty-five = 65."),
        ]),
        reading("Hướng dẫn trên hộp thuốc", "Paracetamol 500 mg — for pain and fever. Adults: take 1 or 2 tablets every 4–6 hours. Do not take more than 8 tablets in 24 hours. Children under 12: ask a doctor. Take with water, after food. Do not drink alcohol. Keep away from children. If the pain lasts more than 3 days, see a doctor.", [
            mc("Thuốc dùng cho gì?", ["pain and fever", "cough", "stomach ache"], 0, "\"for pain and fever\"", "reading"),
            mc("Người lớn uống tối đa bao nhiêu viên trong 24 giờ?", ["8", "2", "6"], 0, "\"Do not take more than 8 tablets in 24 hours.\"", "reading"),
            true_false("Children under 12 can take 2 tablets.", False, "\"Children under 12: ask a doctor.\"", "reading"),
            true_false("You should take it after food.", True, "\"Take with water, after food.\"", "reading"),
        ]),
        speaking(["Do you have anything for a cough?", "How many tablets do I take?", "How much is it?"]),
    ],
})

# L7 Making a doctor's appointment ----------------------------------------------
k = lesson("l7")
lessons.append({
    "slug": "a1-w6-l7-making-a-doctors-appointment", "title": "Making a doctor's appointment",
    "description": "Gọi điện đặt lịch khám: I'd like to make an appointment. would like + to + V. Âm cuối /p/ và /b/.",
    "activities": [
        pronunciation("Âm cuối /p/ và /b/", "/p/ cuối từ: khép môi, bật hơi nhẹ, không rung cổ (cap, rope); /b/: khép môi, rung cổ (cab, robe). Đóng môi rõ ở cuối từ.", ["p", "b"], [
            minimal_pair(k + "1", [("cap", "/kæp/"), ("cab", "/kæb/")], 1, "'cab' kết thúc bằng /b/: rung cổ.", FINAL),
            minimal_pair(k + "2", [("rope", "/roʊp/"), ("robe", "/roʊb/")], 0, "'rope' kết thúc bằng /p/.", FINAL),
            minimal_pair(k + "3", [("mop", "/mɑːp/"), ("mob", "/mɑːb/")], 0, "'mop' kết thúc bằng /p/.", FINAL),
            heard(k + "1", "Can you help me?", ["Can you help me?", "Can you hell me?"], 0, "help /help/: đóng môi ở /p/ cuối.", FINAL),
        ]),
        vocabulary("Đặt lịch khám", ["a1-doctor", "a1-appointment", "a1-hospital", "a1-nurse", "a1-time", "a1-tomorrow",
                                     "a1-morning", "a1-afternoon", "a1-ill", "a1-name", "a1-phone", "a1-free"], [
            mc("\"Make an appointment\" nghĩa là gì?", ["đặt lịch hẹn", "hủy lịch hẹn", "đến muộn"], 0, "make an appointment = đặt lịch.", "vocab:health"),
            mc("\"Is 10:30 OK for you?\" nghĩa là gì?", ["10 giờ 30 có tiện cho bạn không?", "Bạn đến lúc 10 giờ 30 à?", "Bây giờ là 10 giờ 30"], 0, "Câu đề xuất giờ hẹn.", "vocab:health"),
            mc("\"Can I have your name, please?\" nghĩa là gì?", ["Cho tôi xin tên của bạn", "Tôi có thể gọi tên bạn không?", "Tên tôi là gì?"], 0, "Câu lịch sự để hỏi tên.", "vocab:health"),
        ]),
        grammar("would like + to + động từ", "I'd like to + động từ: lịch sự hơn I want to. I'd like to make an appointment. I'd like to see Dr Lan. Hỏi: Would you like to come at 10?", "g13-like-ing-would-like", [
            fill("I'd like ___ make an appointment, please.", ["to"], "would like + to + động từ.", G13),
            fill("Would you ___ to come tomorrow morning?", ["like"], "Would you like to…?", G13),
            mc("I'd like ___ Dr Hoa, please.", ["to see", "see", "seeing"], 0, "would like + to see.", G13),
            error_correction("I would like to seeing a doctor.", 4, ["see"], "to + động từ nguyên mẫu: see.", G13),
            translate("Tôi muốn đặt lịch khám bác sĩ.", ["I'd like to make an appointment with a doctor.", "I would like to make an appointment with a doctor.", "I'd like to make a doctor's appointment.", "I'd like to see a doctor."], "I'd like to + make an appointment.", G13),
        ]),
        listening(k, "Gọi điện đặt lịch khám", [
            ("A", "Good morning, City Clinic."), ("B", "Hello. I'd like to make an appointment with Dr Hoa, please."),
            ("A", "What's the problem?"), ("B", "I have a pain in my back. It started last week."),
            ("A", "Dr Hoa is free tomorrow at ten thirty. Is that OK?"), ("B", "Sorry, I work in the morning. Is there anything in the afternoon?"),
            ("A", "Yes, at four fifteen."), ("B", "Perfect. My name is Nguyen Van An."),
        ], [
            mc("Anh ấy bị đau ở đâu?", ["his back", "his head", "his stomach"], 0, "\"I have a pain in my back.\"", "listening"),
            true_false("He can come at ten thirty tomorrow.", False, "\"Sorry, I work in the morning.\"", "listening"),
            numbers(k + "1", "Yes, at four fifteen.", "Lịch hẹn mới lúc mấy giờ?", "TIME", ["4:15", "16:15"], "four fifteen = 4:15."),
        ]),
        reading("Tin nhắn xác nhận lịch khám", "City Clinic: Your appointment with Dr Hoa is on Thursday, 14 November at 4:15 p.m. Please arrive 10 minutes early and bring your ID card and health insurance card. If you can't come, please call 028 3822 4455 at least one day before. Reply YES to confirm. Thank you.", [
            mc("Lịch khám vào hôm nào?", ["Thursday, 14 November", "Tuesday, 14 November", "Thursday, 4 November"], 0, "\"on Thursday, 14 November\"", "reading"),
            mc("Nên đến trước bao nhiêu phút?", ["10 minutes", "15 minutes", "30 minutes"], 0, "\"arrive 10 minutes early\"", "reading"),
            true_false("You need to bring your ID card.", True, "\"bring your ID card and health insurance card\"", "reading"),
            true_false("You can cancel one hour before.", False, "Phải gọi trước ít nhất một ngày.", "reading"),
        ]),
        speaking(["I'd like to make an appointment, please.", "I have a pain in my back.", "Is there anything in the afternoon?"]),
    ],
})

# L8 Feeling sick at work -------------------------------------------------------
k = lesson("l8")
lessons.append({
    "slug": "a1-w6-l8-feeling-sick-at-work", "title": "Feeling sick at work",
    "description": "Thấy mệt ở chỗ làm, xin về sớm, nhắn sếp nghỉ ốm. Hiện tại tiếp diễn: I'm feeling…, should. /aʊ/ và /oʊ/.",
    "activities": [
        pronunciation("/aʊ/ và /oʊ/", "/aʊ/: 'a' lướt sang 'u' (như 'ao'): now, how, out; /oʊ/: 'ô' lướt sang 'u' (như 'âu' nhẹ): no, home, go. now ≠ no, town ≠ tone.", ["aʊ", "oʊ"], [
            minimal_pair(k + "1", [("now", "/naʊ/"), ("no", "/noʊ/")], 0, "'now' có /aʊ/: 'nao'.", "sound:aʊ"),
            minimal_pair(k + "2", [("town", "/taʊn/"), ("tone", "/toʊn/")], 1, "'tone' có /oʊ/.", "sound:oʊ"),
            minimal_pair(k + "3", [("loud", "/laʊd/"), ("load", "/loʊd/")], 0, "'loud' có /aʊ/.", "sound:aʊ"),
            heard(k + "1", "I'm going home now.", ["I'm going home now.", "I'm going home, no."], 0, "going, home /oʊ/; now /aʊ/.", "sound:aʊ"),
        ]),
        vocabulary("Thấy không khỏe", ["a1-sick", "a1-tired", "a1-fever", "a1-headache", "a1-stomach", "a1-rest",
                                       "a1-boss", "a1-manager", "a1-home", "a1-feel", "a1-better", "a1-doctor"], [
            mc("\"I feel sick\" nghĩa là gì?", ["Tôi thấy buồn nôn / không khỏe", "Tôi thấy buồn", "Tôi thấy chán"], 0, "feel sick = thấy không khỏe, buồn nôn.", "vocab:health"),
            mc("\"Take the day off\" nghĩa là gì?", ["nghỉ làm một ngày", "làm cả ngày", "đi chơi cả ngày"], 0, "day off = ngày nghỉ.", "vocab:health"),
            mc("\"Get well soon!\" nghĩa là gì?", ["Mau khỏe nhé!", "Đi sớm nhé!", "Về nhà sớm nhé!"], 0, "Lời chúc khi ai đó bị ốm.", "vocab:health"),
        ]),
        grammar("I'm feeling… và lời khuyên should", "Nói cảm giác lúc này: I'm feeling tired / I don't feel well. Lời khuyên: You should go home. You shouldn't work today. Hỏi: Are you feeling OK?", "g4-present-continuous", [
            fill("I ___ (not / feel) very well today.", ["'m not feeling", "am not feeling", "don't feel", "do not feel"], "I'm not feeling / I don't feel well.", G4),
            fill("___ you feeling OK? You look tired.", ["Are"], "Are you feeling…?", G4),
            mc("You have a fever. You ___ go home and rest.", ["should", "shouldn't", "are"], 0, "Lời khuyên → should.", G7),
            error_correction("She is feel sick this morning.", 2, ["feeling"], "is + V-ing: is feeling.", G4),
            translate("Bạn nên đi khám bác sĩ.", ["You should see a doctor.", "You should go to the doctor.", "You should go to see a doctor."], "should + see a doctor.", G7),
        ]),
        listening(k, "Xin về sớm", [
            ("A", "Are you OK, Mai? You look pale."), ("B", "I'm not feeling well. I have a headache and I feel cold."),
            ("A", "Do you have a fever?"), ("B", "I think so. I'm feeling worse now than this morning."),
            ("A", "You should go home and rest. I'll tell the manager."), ("B", "Thanks. Can you send me the meeting notes later?"),
            ("A", "Of course. Get well soon!"),
        ], [
            mc("Mai bị gì?", ["a headache and she feels cold", "a stomach ache", "a cough"], 0, "\"I have a headache and I feel cold.\"", "listening"),
            true_false("Mai feels better now than this morning.", False, "\"I'm feeling worse now than this morning.\"", "listening"),
            mc("Ai sẽ báo cho quản lý?", ["her colleague", "Mai", "the doctor"], 0, "\"I'll tell the manager.\"", "listening"),
        ]),
        reading("Email xin nghỉ ốm", "Dear Mr Phong, I'm sorry, but I can't come to work today. I have a high fever and a bad cough. I'm going to see a doctor this morning. I'm not feeling well enough to work from home, but I'm checking my email. Lan can take my meeting with the customer at 2 p.m. — I sent her the documents. I hope to be back tomorrow. Best regards, Hieu", [
            mc("Hiếu bị gì?", ["a high fever and a bad cough", "a headache", "a stomach ache"], 0, "\"a high fever and a bad cough\"", "reading"),
            mc("Ai sẽ họp với khách hàng?", ["Lan", "Mr Phong", "Hieu"], 0, "\"Lan can take my meeting\"", "reading"),
            true_false("Hieu is working from home today.", False, "\"I'm not feeling well enough to work from home\"", "reading"),
            true_false("Hieu is going to see a doctor.", True, "\"I'm going to see a doctor this morning.\"", "reading"),
        ]),
        speaking(["I'm not feeling well.", "I have a headache.", "You should go home and rest."]),
    ],
})

# L9 Food you like and dislike --------------------------------------------------
k = lesson("l9")
lessons.append({
    "slug": "a1-w6-l9-food-you-like", "title": "Food you like and dislike",
    "description": "Nói về món ăn bạn thích và không thích, mời bạn bè ăn. Ôn tập tuần 6: like + V-ing, would like, some / any.",
    "activities": [
        pronunciation("Ôn tập âm tuần 6", "Ôn nguyên âm đôi và âm cuối.", ["aɪ", "oʊ"], [
            minimal_pair(k + "1", [("rice", "/raɪs/"), ("race", "/reɪs/")], 0, "'rice' có /aɪ/.", "sound:aɪ"),
            minimal_pair(k + "2", [("bowl", "/boʊl/"), ("ball", "/bɔːl/")], 0, "'bowl' có /oʊ/.", "sound:oʊ"),
            minimal_pair(k + "3", [("bat", "/bæt/"), ("bad", "/bæd/")], 1, "'bad' kết thúc bằng /d/.", FINAL),
            ipa_to_word("/ˈtʃɑːklət/", ["chocolate", "cheque", "chicken"], 0, "chocolate /ˈtʃɑːklət/: hai âm tiết khi nói nhanh.", "sound:ɑː"),
        ]),
        vocabulary("Món ăn yêu thích", ["a1-favorite", "a1-delicious", "a1-sweet", "a1-noodles", "a1-soup", "a1-salad",
                                        "a1-pizza", "a1-chocolate", "a1-ice-cream", "a1-fish", "a1-love", "a1-like-verb"], [
            mc("\"Spicy\" nghĩa là gì?", ["cay", "ngọt", "mặn"], 0, "spicy = cay; sweet = ngọt; salty = mặn.", "vocab:food"),
            mc("\"I can't stand durian\" nghĩa là gì?", ["Tôi không chịu nổi sầu riêng", "Tôi không đứng gần sầu riêng", "Tôi không mua sầu riêng"], 0, "can't stand = rất ghét.", "vocab:food"),
            mc("\"Help yourself!\" nghĩa là gì?", ["Cứ tự nhiên lấy ăn nhé!", "Tự làm đi!", "Giúp tôi với!"], 0, "Câu mời khách tự lấy đồ ăn.", "vocab:food"),
        ]),
        grammar("Ôn tập: like + V-ing, would like, some / any", "Hỏi sở thích: Do you like…? — Yes, I love it. / No, I don't. Mời: Would you like some…? Gọi món / muốn: I'd like…. some trong lời mời và câu khẳng định; any trong câu phủ định / câu hỏi.", "g13-like-ing-would-like", [
            fill("Do you like ___ (eat) spicy food?", ["eating"], "like + V-ing: eating.", G13),
            mc("___ you like some more soup? — No, thanks. I'm full.", ["Would", "Do", "Are"], 0, "Lời mời → Would you like…?", G13),
            fill("I don't eat ___ meat. I'm a vegetarian.", ["any"], "Câu phủ định → any.", G12),
            mc("My son loves pizza, but he ___ vegetables.", ["hates", "hate", "hating"], 0, "he → hates.", G13),
            error_correction("Would you like a coffee or a juice? — I like a juice, please.", 9, ["I'd"], "Gọi món / muốn bây giờ → I'd like.", G13),
        ]),
        listening(k, "Ăn tối ở nhà bạn", [
            ("A", "Dinner is ready! Help yourself."), ("B", "Wow, it smells delicious. What is it?"),
            ("A", "It's bun cha. Do you like Vietnamese food?"), ("B", "I love it! But I don't eat pork. Is there any pork in it?"),
            ("A", "Oh, yes, there is. But there's some chicken and fish too."), ("B", "Great, I'll have some chicken."),
            ("A", "Would you like some chilli?"), ("B", "Just a little. I don't like very spicy food."),
        ], [
            mc("Món ăn tối là gì?", ["bun cha", "pho", "fried rice"], 0, "\"It's bun cha.\"", "listening"),
            true_false("The guest eats pork.", False, "\"I don't eat pork.\"", "listening"),
            mc("Khách sẽ ăn gì?", ["some chicken", "some pork", "some fish"], 0, "\"I'll have some chicken.\"", "listening"),
        ]),
        reading("Món ăn tôi thích", "Food I love and hate. I love eating noodles. I have pho or bun bo for breakfast almost every day. My favourite dessert is mango ice cream. I also enjoy cooking at the weekend — my best dish is fish soup. But there are some things I really don't like. I hate eating raw onions, and I can't stand durian: the smell is too strong for me! My wife loves durian, so we never buy any when I'm at home.", [
            mc("Người viết thường ăn gì vào bữa sáng?", ["pho or bun bo", "bread", "rice"], 0, "\"I have pho or bun bo for breakfast\"", "reading"),
            mc("Món tráng miệng yêu thích là gì?", ["mango ice cream", "chocolate cake", "durian"], 0, "\"My favourite dessert is mango ice cream.\"", "reading"),
            true_false("The writer loves durian.", False, "\"I can't stand durian\"", "reading"),
            true_false("His wife likes durian.", True, "\"My wife loves durian\"", "reading"),
        ]),
        speaking(["I love eating noodles.", "I don't like spicy food.", "Would you like some more soup?"]),
    ],
})

# Checkpoint lesson (week review) -------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a1-w6-review", "title": "Week 6 review",
    "description": "Ôn tập tuần 6: some / any, How much / How many, like + V-ing, would like, quần áo, sức khỏe và đồ ăn.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 6",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 7 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a1-w6-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "READING"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("Are there ___ apples in the fridge?", ["any"], "Câu hỏi → any.", G12),
            fill("I need ___ bread for breakfast.", ["some"], "Câu khẳng định → some.", G12),
            mc("How ___ sugar do you want?", ["much", "many", "long"], 0, "sugar không đếm được → How much.", G12),
            mc("How ___ eggs are there?", ["many", "much", "old"], 0, "eggs đếm được → How many.", G12),
            fill("My sister loves ___ (dance).", ["dancing"], "love + V-ing: dancing.", G13),
            fill("I'd like ___ book a table for two.", ["to"], "would like + to + động từ.", G13),
            mc("___ you like some tea? — Yes, please.", ["Would", "Do", "Are"], 0, "Lời mời → Would you like…?", G13),
            error_correction("I don't want some milk, thanks.", 3, ["any"], "Câu phủ định → any.", G12),
            error_correction("He enjoys play football.", 2, ["playing"], "enjoy + V-ing: playing.", G13),
            translate("Tôi không thích dậy sớm.", ["I don't like getting up early.", "I do not like getting up early.", "I don't like to get up early."], "don't like + getting up.", G13),
            dictation(k + "1", "I'd like a black coffee, please.", ""),
            numbers(k + "2", "Take two tablets three times a day.", "Mỗi lần uống mấy viên?", "NUMBER", ["2"], "two tablets = 2 viên."),
            minimal_pair(k + "1", [("bag", "/bæɡ/"), ("back", "/bæk/")], 0, "'bag' kết thúc bằng /ɡ/.", FINAL),
            minimal_pair(k + "2", [("now", "/naʊ/"), ("no", "/noʊ/")], 1, "'no' có /oʊ/.", "sound:oʊ"),
        ],
    }],
})

# AI role-play (Tasks 67-70, D10): one scenario per situation lesson.
ROLE_PLAYS = {
    "a1-w6-l1-cooking-at-home": "a1-w6-cooking-at-home",
    "a1-w6-l2-healthy-habits": "a1-w6-healthy-habits",
    "a1-w6-l3-breakfast-at-a-cafe": "a1-w6-breakfast-at-a-cafe",
    "a1-w6-l4-clothes-shopping": "a1-w6-clothes-shopping",
    "a1-w6-l5-describing-clothes": "a1-w6-describing-clothes",
    "a1-w6-l6-at-the-pharmacy": "a1-w6-at-the-pharmacy",
    "a1-w6-l7-making-a-doctors-appointment": "a1-w6-making-a-doctors-appointment",
    "a1-w6-l8-feeling-sick-at-work": "a1-w6-feeling-sick-at-work",
    "a1-w6-l9-food-you-like": "a1-w6-food-you-like",
}

finish(lessons, {
    "slug": "a1-week-6", "title": "Week 6 · Food, Clothes and Health", "track": "CORE", "orderIndex": 6,
    "description": "Nấu ăn, thói quen lành mạnh, quán cà phê, mua và tả quần áo, hiệu thuốc, đặt lịch khám, ốm ở chỗ làm, món ăn yêu thích. Ngữ pháp: some / any, How much / How many, like + V-ing, would like.",
    "icon": "shirt", "emoji": "🍜", "color": "rose",
}, ROLE_PLAYS)
