"""Authoring source for the 14 A1 grammar theory cards: G1-G9 (weeks 1-4) and
G10-G14 (weeks 5-7, Task D18).

Usage (from content/a1):  python3 build_grammar.py   →  a1-grammar.json
Import a1-grammar.json BEFORE the week bundles so GRAMMAR activities link to
their theory card. Exercises practise a card through skill tag "grammar:<slug>".
"""
import json


def ex(en, vi):
    return {"en": en, "vi": vi}


def mistake(wrong, right, note):
    return {"wrong": wrong, "right": right, "noteVi": note}


points = [
    {
        "slug": "g1-to-be",
        "title": "The verb to be: am / is / are",
        "titleVi": "Động từ to be",
        "summaryVi": "Dùng 'to be' để nói ai đó là ai, ở đâu, thế nào: tên, nghề nghiệp, quốc tịch, tuổi, cảm xúc. "
                     "Mỗi chủ ngữ đi với một dạng riêng. Khi nói, người ta thường rút gọn: I'm, you're, he's, she's, it's, we're, they're.",
        "formula": "I + am          → I am / I'm\n"
                   "He / She / It + is → She is / She's\n"
                   "You / We / They + are → They are / They're\n\n"
                   "Phủ định: S + am/is/are + not   (isn't, aren't)\n"
                   "Câu hỏi:  Am/Is/Are + S + …?   → Yes, I am. / No, she isn't.",
        "examples": [
            ex("I am a developer.", "Tôi là lập trình viên."),
            ex("She is from Da Nang.", "Cô ấy đến từ Đà Nẵng."),
            ex("We are colleagues.", "Chúng tôi là đồng nghiệp."),
            ex("He isn't busy today.", "Hôm nay anh ấy không bận."),
            ex("Are you married? — No, I'm not.", "Bạn đã kết hôn chưa? — Chưa."),
        ],
        "commonMistakes": [
            mistake("I is a teacher.", "I am a teacher.", "'I' luôn đi với 'am'."),
            mistake("He are my boss.", "He is my boss.", "He / She / It đi với 'is'."),
            mistake("I am work in a bank.", "I work in a bank.", "Không dùng 'am' trước động từ thường như 'work'."),
            mistake("She very busy.", "She is very busy.", "Tiếng Việt không cần 'là' trước tính từ, tiếng Anh thì bắt buộc có 'is'."),
            mistake("You are from Vietnam?", "Are you from Vietnam?", "Câu hỏi: đưa 'are' lên trước chủ ngữ."),
        ],
    },
    {
        "slug": "g2-nouns-articles",
        "title": "Nouns, plurals, a / an / the, this / these",
        "titleVi": "Danh từ, số nhiều, mạo từ và từ chỉ định",
        "summaryVi": "Danh từ đếm được có số ít và số nhiều. Danh từ số ít đếm được luôn cần a/an/the hoặc từ sở hữu (my, your…). "
                     "Dùng 'a' trước âm phụ âm, 'an' trước âm nguyên âm (an engineer, an hour). 'The' dùng cho thứ cả hai người đều biết. "
                     "This/these chỉ vật ở gần; that/those chỉ vật ở xa.",
        "formula": "Số nhiều: + s (books) · + es sau s, sh, ch, x (boxes, watches)\n"
                   "Bất quy tắc: child → children, man → men, woman → women, person → people\n"
                   "a + âm phụ âm (a teacher) · an + âm nguyên âm (an accountant)\n"
                   "this / that + số ít · these / those + số nhiều\n"
                   "Sở hữu: my, your, his, her, its, our, their + danh từ",
        "examples": [
            ex("I have two sisters and a brother.", "Tôi có hai chị gái và một anh trai."),
            ex("She is an engineer.", "Cô ấy là kỹ sư."),
            ex("These are my children.", "Đây là các con tôi."),
            ex("Is that your laptop?", "Kia có phải laptop của bạn không?"),
            ex("The meeting room is on the second floor.", "Phòng họp ở tầng hai."),
        ],
        "commonMistakes": [
            mistake("I am engineer.", "I am an engineer.", "Nghề nghiệp số ít cần a/an."),
            mistake("She is a accountant.", "She is an accountant.", "'accountant' bắt đầu bằng âm nguyên âm → an."),
            mistake("I have three child.", "I have three children.", "child → children (bất quy tắc)."),
            mistake("This books are new.", "These books are new.", "books số nhiều → these."),
            mistake("They are a doctors.", "They are doctors.", "Không dùng a/an với danh từ số nhiều."),
        ],
    },
    {
        "slug": "g3-present-simple",
        "title": "Present simple",
        "titleVi": "Thì hiện tại đơn",
        "summaryVi": "Dùng cho thói quen, lịch trình và sự thật: việc bạn làm hằng ngày, công việc, sở thích. "
                     "Với he/she/it, động từ thêm -s hoặc -es. Câu phủ định và câu hỏi dùng trợ động từ do/does, và động từ chính trở về nguyên mẫu.",
        "formula": "I / You / We / They + V        → I work in Hanoi.\n"
                   "He / She / It + V-s/es          → She works in Hanoi.\n"
                   "Phủ định: don't / doesn't + V    → He doesn't work on Sunday.\n"
                   "Câu hỏi:  Do / Does + S + V?     → Does she work here?\n"
                   "Trạng từ tần suất: always, usually, often, sometimes, never (đứng trước động từ thường)",
        "examples": [
            ex("I start work at nine.", "Tôi bắt đầu làm việc lúc chín giờ."),
            ex("She usually takes the bus.", "Cô ấy thường đi xe buýt."),
            ex("We don't work on Saturday.", "Chúng tôi không làm việc vào thứ Bảy."),
            ex("Does he drink coffee? — Yes, he does.", "Anh ấy có uống cà phê không? — Có."),
            ex("The shop opens at 8 a.m.", "Cửa hàng mở cửa lúc 8 giờ sáng."),
        ],
        "commonMistakes": [
            mistake("She work in a bank.", "She works in a bank.", "He/She/It → thêm -s vào động từ."),
            mistake("He doesn't works here.", "He doesn't work here.", "Sau doesn't, động từ trở về nguyên mẫu."),
            mistake("Do she like coffee?", "Does she like coffee?", "He/She/It dùng 'does'."),
            mistake("I am go to work by bus.", "I go to work by bus.", "Không dùng 'am' với động từ thường ở hiện tại đơn."),
            mistake("I go always to the gym.", "I always go to the gym.", "Trạng từ tần suất đứng trước động từ thường."),
        ],
    },
    {
        "slug": "g4-present-continuous",
        "title": "Present continuous",
        "titleVi": "Thì hiện tại tiếp diễn",
        "summaryVi": "Dùng cho việc đang xảy ra ngay lúc nói (now, at the moment) hoặc tạm thời trong giai đoạn này. "
                     "So sánh: I work in Hanoi (thường xuyên) với I'm working from home this week (tạm thời).",
        "formula": "S + am / is / are + V-ing\n"
                   "Phủ định: S + am/is/are + not + V-ing\n"
                   "Câu hỏi:  Am/Is/Are + S + V-ing?\n"
                   "Chính tả: make → making · sit → sitting · lie → lying",
        "examples": [
            ex("I'm having lunch now.", "Bây giờ tôi đang ăn trưa."),
            ex("She is talking to a customer.", "Cô ấy đang nói chuyện với khách hàng."),
            ex("They aren't working today.", "Hôm nay họ không làm việc."),
            ex("What are you doing?", "Bạn đang làm gì vậy?"),
        ],
        "commonMistakes": [
            mistake("I working now.", "I am working now.", "Không được bỏ am/is/are."),
            mistake("She is work at the moment.", "She is working at the moment.", "Sau is phải là V-ing."),
            mistake("I am liking coffee.", "I like coffee.", "Động từ chỉ cảm xúc, sở thích (like, love, know, want) thường không dùng -ing."),
            mistake("He is siting there.", "He is sitting there.", "sit → sitting (gấp đôi phụ âm cuối)."),
        ],
    },
    {
        "slug": "g5-there-is-prepositions",
        "title": "There is / there are + prepositions of place",
        "titleVi": "There is / There are và giới từ chỉ nơi chốn",
        "summaryVi": "Dùng 'there is / there are' để nói cái gì có ở đâu. 'There is' + danh từ số ít, 'there are' + danh từ số nhiều. "
                     "Kết hợp với giới từ: in, on, at, under, next to, between, near, behind, in front of.",
        "formula": "There is + a/an + danh từ số ít    → There is a bank near my house.\n"
                   "There are + danh từ số nhiều        → There are two meeting rooms.\n"
                   "Câu hỏi: Is there…? / Are there…?    · Phủ định: There isn't / There aren't\n"
                   "on + tầng (on the second floor) · in + phòng/thành phố · at + địa điểm cụ thể",
        "examples": [
            ex("There is a printer next to my desk.", "Có một máy in bên cạnh bàn của tôi."),
            ex("There are three people in my team.", "Nhóm tôi có ba người."),
            ex("Is there a toilet on this floor?", "Tầng này có nhà vệ sinh không?"),
            ex("The bank is between the cafe and the hotel.", "Ngân hàng ở giữa quán cà phê và khách sạn."),
        ],
        "commonMistakes": [
            mistake("It has a bank near here.", "There is a bank near here.", "Người Việt hay dịch 'có' thành 'have/has'; để nói vật tồn tại ở đâu, dùng 'there is'."),
            mistake("There is two rooms.", "There are two rooms.", "Danh từ số nhiều → there are."),
            mistake("My office is in the third floor.", "My office is on the third floor.", "Tầng: dùng 'on'."),
            mistake("The cafe is next the bank.", "The cafe is next to the bank.", "next to: không được bỏ 'to'."),
        ],
    },
    {
        "slug": "g6-adjectives-comparison",
        "title": "Adjectives, comparatives and superlatives",
        "titleVi": "Tính từ, so sánh hơn và so sánh nhất",
        "summaryVi": "Tính từ đứng trước danh từ (a big city) hoặc sau to be (The city is big). "
                     "So sánh hơn: tính từ ngắn + -er + than; tính từ dài: more + adj + than. "
                     "So sánh nhất: the + adj-est / the most + adj.",
        "formula": "Ngắn: cheap → cheaper than → the cheapest\n"
                   "Tận cùng -y: busy → busier → the busiest\n"
                   "Dài: expensive → more expensive than → the most expensive\n"
                   "Bất quy tắc: good → better → the best · bad → worse → the worst · far → farther → the farthest",
        "examples": [
            ex("Hanoi is a busy city.", "Hà Nội là một thành phố đông đúc."),
            ex("The bus is cheaper than a taxi.", "Xe buýt rẻ hơn taxi."),
            ex("This hotel is more expensive than that one.", "Khách sạn này đắt hơn khách sạn kia."),
            ex("It's the best restaurant in town.", "Đó là nhà hàng ngon nhất thị trấn."),
        ],
        "commonMistakes": [
            mistake("a city big", "a big city", "Tính từ đứng trước danh từ."),
            mistake("more cheap", "cheaper", "Tính từ ngắn thêm -er, không dùng more."),
            mistake("It is more better.", "It is better.", "better đã là so sánh hơn, không thêm more."),
            mistake("She is taller me.", "She is taller than me.", "So sánh hơn cần 'than'."),
        ],
    },
    {
        "slug": "g7-can-must-should",
        "title": "Modal verbs: can / must / should",
        "titleVi": "Động từ khuyết thiếu can / must / should",
        "summaryVi": "Can: khả năng hoặc xin phép / nhờ vả (Can I…? Can you…?). Must: bắt buộc (quy định). "
                     "Should: lời khuyên. Sau modal luôn là động từ nguyên mẫu, không thêm -s, không thêm 'to'.",
        "formula": "S + can / must / should + V (nguyên mẫu)\n"
                   "Phủ định: can't · mustn't (cấm) · shouldn't\n"
                   "Câu hỏi: Can I…? (xin phép) · Can you…? (nhờ) · Should I…? (hỏi ý kiến)\n"
                   "Lịch sự hơn: Could you…? · May I…?",
        "examples": [
            ex("Can you help me, please?", "Bạn giúp tôi được không?"),
            ex("You must wear a helmet.", "Bạn phải đội mũ bảo hiểm."),
            ex("You should drink more water.", "Bạn nên uống nhiều nước hơn."),
            ex("I can't come to the meeting.", "Tôi không thể đến cuộc họp."),
        ],
        "commonMistakes": [
            mistake("She cans swim.", "She can swim.", "Modal không thêm -s."),
            mistake("You should to rest.", "You should rest.", "Không có 'to' sau should / can / must."),
            mistake("He can speaks English.", "He can speak English.", "Sau can là động từ nguyên mẫu."),
            mistake("Do you can help me?", "Can you help me?", "Câu hỏi: đưa can lên đầu, không dùng do."),
        ],
    },
    {
        "slug": "g8-past-simple",
        "title": "Past simple",
        "titleVi": "Thì quá khứ đơn",
        "summaryVi": "Dùng cho việc đã xảy ra và kết thúc trong quá khứ (yesterday, last week, two days ago). "
                     "Động từ có quy tắc thêm -ed; động từ bất quy tắc phải học thuộc. Câu phủ định và câu hỏi dùng did, và động từ chính trở về nguyên mẫu. "
                     "Quá khứ của to be: was / were.",
        "formula": "S + V-ed / V2          → I worked late yesterday.\n"
                   "Phủ định: didn't + V     → She didn't come.\n"
                   "Câu hỏi:  Did + S + V?   → Did you call him?\n"
                   "to be: I/He/She/It was · You/We/They were\n"
                   "Bất quy tắc thường gặp: go→went · have→had · do→did · see→saw · get→got · make→made · take→took · come→came · buy→bought · eat→ate",
        "examples": [
            ex("I visited my parents last weekend.", "Cuối tuần trước tôi về thăm bố mẹ."),
            ex("We went to the beach.", "Chúng tôi đã đi biển."),
            ex("She didn't feel well yesterday.", "Hôm qua cô ấy thấy không khỏe."),
            ex("Did you finish the report? — Yes, I did.", "Bạn làm xong báo cáo chưa? — Xong rồi."),
            ex("The meeting was very long.", "Cuộc họp rất dài."),
        ],
        "commonMistakes": [
            mistake("I go to Da Lat last week.", "I went to Da Lat last week.", "Có 'last week' → động từ ở quá khứ."),
            mistake("She didn't went.", "She didn't go.", "Sau didn't, động từ trở về nguyên mẫu."),
            mistake("Did you saw him?", "Did you see him?", "Sau did, động từ trở về nguyên mẫu."),
            mistake("They was late.", "They were late.", "They → were."),
            mistake("I buyed a new phone.", "I bought a new phone.", "buy là động từ bất quy tắc: bought."),
        ],
    },
    {
        "slug": "g9-future",
        "title": "Future: will / be going to",
        "titleVi": "Tương lai: will và be going to",
        "summaryVi": "Be going to: kế hoạch đã định sẵn. Will: quyết định ngay lúc nói, lời hứa, đề nghị giúp đỡ, dự đoán. "
                     "Thì hiện tại tiếp diễn cũng dùng cho lịch hẹn đã sắp xếp (I'm meeting him at 3).",
        "formula": "S + am/is/are + going to + V   → I'm going to visit Hue next month.\n"
                   "S + will + V                    → I'll call you later.\n"
                   "Phủ định: won't + V · am/is/are not going to + V\n"
                   "Câu hỏi: Will you…? · Are you going to…?",
        "examples": [
            ex("I'm going to start a new course next week.", "Tuần sau tôi sẽ bắt đầu một khóa học mới."),
            ex("It's cold. I'll close the window.", "Trời lạnh. Để tôi đóng cửa sổ."),
            ex("I won't be late, I promise.", "Tôi sẽ không đến muộn, tôi hứa."),
            ex("What are you going to do this weekend?", "Cuối tuần này bạn định làm gì?"),
        ],
        "commonMistakes": [
            mistake("I will to call you.", "I will call you.", "Sau will là động từ nguyên mẫu, không có 'to'."),
            mistake("I going to travel.", "I'm going to travel.", "Không được bỏ am/is/are."),
            mistake("She wills come.", "She will come.", "will không thêm -s."),
            mistake("Tomorrow I go to Hue.", "Tomorrow I'm going to Hue.", "Kế hoạch tương lai: dùng be going to hoặc hiện tại tiếp diễn."),
        ],
    },
    {
        "slug": "g10-wh-questions",
        "title": "Wh- questions: what, where, when, who, why, how",
        "titleVi": "Câu hỏi có từ để hỏi",
        "summaryVi": "Câu hỏi bắt đầu bằng từ để hỏi để hỏi thông tin, không trả lời Yes/No. Trật tự giống câu hỏi Yes/No, chỉ thêm từ để hỏi ở đầu: "
                     "từ để hỏi + am/is/are + chủ ngữ, hoặc từ để hỏi + do/does/did + chủ ngữ + động từ. "
                     "Các từ hay dùng: What (cái gì), Where (ở đâu), When (khi nào), Who (ai), Why (tại sao), Which (cái nào), "
                     "How (thế nào), How old / How long / How often / How many / How much.",
        "formula": "Wh- + am/is/are + S + …?         → Where is the kitchen?\n"
                   "Wh- + do/does/did + S + V?       → What time do you get up?\n"
                   "How + tính từ / trạng từ          → How old is your house? · How often do you clean it?\n"
                   "Who làm chủ ngữ: Who + V-s?       → Who lives next door? (không dùng does)",
        "examples": [
            ex("Where do you live? — In a flat near the park.", "Bạn sống ở đâu? — Trong một căn hộ gần công viên."),
            ex("How many rooms are there?", "Có bao nhiêu phòng?"),
            ex("What time does the supermarket close?", "Siêu thị đóng cửa lúc mấy giờ?"),
            ex("Why are you late? — Because I lost my keys.", "Sao bạn đến muộn? — Vì tôi làm mất chìa khóa."),
            ex("How often do you clean the bathroom?", "Bạn dọn nhà tắm bao lâu một lần?"),
        ],
        "commonMistakes": [
            mistake("Where you live?", "Where do you live?", "Câu hỏi với động từ thường cần do/does/did."),
            mistake("What time the shop opens?", "What time does the shop open?", "Có does thì động từ chính bỏ -s."),
            mistake("Where your keys are?", "Where are your keys?", "Với to be: đảo are lên trước chủ ngữ."),
            mistake("How much rooms are there?", "How many rooms are there?", "rooms đếm được → How many."),
            mistake("Who does live next door?", "Who lives next door?", "Who là chủ ngữ thì không dùng does."),
        ],
    },
    {
        "slug": "g11-pronouns-possessives",
        "title": "Object pronouns and possessives: me, my, mine, whose",
        "titleVi": "Đại từ tân ngữ và sở hữu",
        "summaryVi": "Đại từ chủ ngữ (I, he…) đứng trước động từ; đại từ tân ngữ (me, him…) đứng sau động từ hoặc giới từ. "
                     "Tính từ sở hữu (my, your…) luôn đi kèm danh từ; đại từ sở hữu (mine, yours…) đứng một mình, thay cho cả cụm. "
                     "Hỏi chủ sở hữu bằng Whose…? và trả lời bằng 's hoặc mine/yours…",
        "formula": "Chủ ngữ:     I · you · he · she · it · we · they\n"
                   "Tân ngữ:     me · you · him · her · it · us · them\n"
                   "Sở hữu + N:  my · your · his · her · its · our · their\n"
                   "Đứng một mình: mine · yours · his · hers · ours · theirs\n"
                   "Whose + N + is this? → It's Lan's. / It's mine.",
        "examples": [
            ex("Can you help me?", "Bạn giúp tôi được không?"),
            ex("I don't know them. Do you know them?", "Tôi không biết họ. Bạn có biết họ không?"),
            ex("This is our flat. Their flat is next door.", "Đây là căn hộ của chúng tôi. Căn của họ ở bên cạnh."),
            ex("Whose keys are these? — They're mine.", "Chùm chìa khóa này của ai? — Của tôi."),
            ex("Is this bag yours or hers?", "Cái túi này của bạn hay của cô ấy?"),
        ],
        "commonMistakes": [
            mistake("Can you help I?", "Can you help me?", "Sau động từ dùng tân ngữ: me."),
            mistake("This is mine book.", "This is my book.", "Trước danh từ dùng my, không dùng mine."),
            mistake("The keys are my.", "The keys are mine.", "Đứng một mình (không có danh từ) dùng mine."),
            mistake("She loves he.", "She loves him.", "Sau động từ: him."),
            mistake("Who's bag is this?", "Whose bag is this?", "Hỏi chủ sở hữu: Whose (who's = who is)."),
        ],
    },
    {
        "slug": "g12-some-any-quantity",
        "title": "some / any, countable and uncountable nouns, How much / How many",
        "titleVi": "some / any, danh từ đếm được và không đếm được",
        "summaryVi": "Danh từ đếm được có số ít và số nhiều (an egg, two eggs). Danh từ không đếm được không có số nhiều và không đi với a/an "
                     "(water, rice, milk, money, bread). Some dùng trong câu khẳng định và lời mời/đề nghị; any dùng trong câu phủ định và câu hỏi. "
                     "How many + danh từ đếm được số nhiều; How much + danh từ không đếm được (và để hỏi giá).",
        "formula": "some + N số nhiều / không đếm được   → I need some eggs / some milk.\n"
                   "not … any / Are there any …?        → We don't have any rice. Is there any milk?\n"
                   "Mời, nhờ: Would you like some tea? · Can I have some water?\n"
                   "How many + N số nhiều? · How much + N không đếm được?\n"
                   "Đếm vật không đếm được: a bottle of water · a kilo of rice · a loaf of bread",
        "examples": [
            ex("There are some apples in the fridge.", "Trong tủ lạnh có ít táo."),
            ex("We don't have any milk.", "Nhà mình không còn sữa."),
            ex("Is there any bread? — Yes, there's some on the table.", "Còn bánh mì không? — Còn, trên bàn ấy."),
            ex("How many eggs do you need?", "Bạn cần bao nhiêu quả trứng?"),
            ex("How much rice do we have?", "Mình còn bao nhiêu gạo?"),
        ],
        "commonMistakes": [
            mistake("I need a rice.", "I need some rice.", "rice không đếm được, không dùng a."),
            mistake("We don't have some eggs.", "We don't have any eggs.", "Câu phủ định dùng any."),
            mistake("How much eggs do you want?", "How many eggs do you want?", "eggs đếm được → How many."),
            mistake("Can I have some waters?", "Can I have some water?", "water không đếm được, không thêm -s."),
            mistake("There is any milk.", "There is some milk.", "Câu khẳng định dùng some."),
        ],
    },
    {
        "slug": "g13-like-ing-would-like",
        "title": "like / love / hate + -ing and would like",
        "titleVi": "like + V-ing và would like",
        "summaryVi": "Like, love, enjoy, hate, don't mind + V-ing (hoặc danh từ) để nói sở thích chung: I like cooking. "
                     "Would like ('d like) là cách lịch sự để nói điều mình muốn bây giờ hoặc để mời: "
                     "would like + danh từ (I'd like a coffee) hoặc would like + to + động từ (I'd like to try it). "
                     "Đừng nhầm: Do you like…? hỏi sở thích; Would you like…? là lời mời.",
        "formula": "like / love / enjoy / hate + V-ing  → I love cooking. She hates washing up.\n"
                   "would like + N                       → I'd like a glass of water.\n"
                   "would like + to + V                  → I'd like to book a table.\n"
                   "Mời: Would you like some tea? — Yes, please. / No, thank you.",
        "examples": [
            ex("I like cooking at the weekend.", "Tôi thích nấu ăn vào cuối tuần."),
            ex("My husband hates ironing.", "Chồng tôi ghét là quần áo."),
            ex("I'd like a bowl of pho, please.", "Cho tôi một bát phở."),
            ex("Would you like to come for dinner?", "Bạn có muốn đến ăn tối không?"),
            ex("Do you like swimming? — Yes, I do.", "Bạn có thích bơi không? — Có."),
        ],
        "commonMistakes": [
            mistake("I like cook.", "I like cooking.", "Sau like dùng V-ing (cooking)."),
            mistake("I would like a coffee?", "Would you like a coffee?", "Câu mời: Would you like…?"),
            mistake("I'd like order now.", "I'd like to order now.", "would like + to + động từ."),
            mistake("She enjoy reading.", "She enjoys reading.", "She → enjoys."),
            mistake("Do you like a tea? (mời)", "Would you like a tea?", "Mời dùng Would you like, không dùng Do you like."),
        ],
    },
    {
        "slug": "g14-imperatives-lets",
        "title": "Imperatives and Let's",
        "titleVi": "Câu mệnh lệnh và Let's",
        "summaryVi": "Câu mệnh lệnh dùng động từ nguyên mẫu ở đầu câu, không có chủ ngữ, để chỉ đường, hướng dẫn, ra lệnh hoặc cảnh báo: Turn left. Open the window. "
                     "Phủ định: Don't + động từ. Thêm please để lịch sự hơn. Let's + động từ để rủ người khác cùng làm; phủ định: Let's not…",
        "formula": "V + …                → Close the door, please.\n"
                   "Don't + V + …        → Don't touch the screen.\n"
                   "Let's + V + …        → Let's take a taxi.\n"
                   "Let's not + V        → Let's not go today.",
        "examples": [
            ex("Go straight and turn right at the bank.", "Đi thẳng rồi rẽ phải ở ngân hàng."),
            ex("Please wait here.", "Xin vui lòng đợi ở đây."),
            ex("Don't forget your ticket.", "Đừng quên vé nhé."),
            ex("Let's rent bikes and ride around the lake.", "Mình thuê xe đạp đi vòng hồ đi."),
            ex("Don't swim here. It's dangerous.", "Đừng bơi ở đây. Nguy hiểm lắm."),
        ],
        "commonMistakes": [
            mistake("You turn left at the bank. (chỉ đường)", "Turn left at the bank.", "Câu mệnh lệnh không cần chủ ngữ."),
            mistake("No touch the screen.", "Don't touch the screen.", "Phủ định: Don't + động từ."),
            mistake("Let's to go.", "Let's go.", "Let's + động từ nguyên mẫu, không có to."),
            mistake("Let's going to the beach.", "Let's go to the beach.", "Không dùng V-ing sau Let's."),
            mistake("Don't to forget.", "Don't forget.", "Don't + động từ nguyên mẫu, không có to."),
        ],
    },
]

for index, point in enumerate(points, start=1):
    point["cefrLevel"] = "A1"
    point["orderIndex"] = index

bundle = {"version": 1, "courseSlug": "foundation-english", "cefrLevel": "A1", "grammarPoints": points, "topics": []}
with open("a1-grammar.json", "w", encoding="utf-8") as fh:
    json.dump(bundle, fh, ensure_ascii=False, indent=2)
print(f"grammar points={len(points)}")
