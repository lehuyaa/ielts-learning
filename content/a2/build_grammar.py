"""Authoring source for the 10 A2 grammar theory cards G15-G24 (Task D12).

Week plan (docs/foundation-spec.md §2.4):
  Week 1  G15 past continuous + when / while · G16 used to (+ more irregular verbs)
  Week 2  G17 present perfect: ever / never, just / already / yet
  Week 3  G18 present perfect vs past simple, for / since
  Week 5  G19 quantifiers · G21 verb + -ing / to-infinitive
  Week 6  G20 have to / don't have to / mustn't + might / could
  Week 7  G22 first conditional + when / as soon as · G23 relative clauses
  Week 8  G24 too / enough, (not) as … as, adverbs of manner
  (weeks 4 and 8 also review G15-G23)

Usage (from content/a2):  python3 build_grammar.py   →  a2-grammar.json
Import a2-grammar.json BEFORE the A2 week bundles so GRAMMAR activities link to
their theory card. Exercises practise a card through skill tag "grammar:<slug>"
(the week builders hold the practice banks, as in A1). The dashboard treats
g15, g16, g17, g18 and g22 as tense points (foundation service tenseTags).
"""
import json
import re

MAX_WORDS = 15  # A2 sentence limit


def ex(en, vi):
    return {"en": en, "vi": vi}


def mistake(wrong, right, note):
    return {"wrong": wrong, "right": right, "noteVi": note}


points = [
    {
        "slug": "g15-past-continuous",
        "title": "Past continuous; when and while",
        "titleVi": "Thì quá khứ tiếp diễn; when và while",
        "summaryVi": "Quá khứ tiếp diễn (was/were + V-ing) diễn tả một việc đang diễn ra tại một thời điểm trong quá khứ: "
                     "At 8 p.m. I was cooking. Hay dùng nhất để kể chuyện: một hành động dài (quá khứ tiếp diễn) bị một hành động ngắn "
                     "(quá khứ đơn) xen vào. 'While' đi với hành động dài, 'when' thường đi với hành động ngắn. "
                     "Hai việc cùng diễn ra song song thì cả hai đều dùng quá khứ tiếp diễn.",
        "formula": "I / He / She / It + was + V-ing     → I was driving.\n"
                   "You / We / They + were + V-ing      → They were sleeping.\n"
                   "Phủ định: wasn't / weren't + V-ing · Câu hỏi: Was/Were + S + V-ing…?\n\n"
                   "Dài + ngắn: I was walking home when it started to rain.\n"
                   "              While I was walking home, it started to rain.\n"
                   "Song song:  I was cooking while he was watching TV.",
        "examples": [
            ex("At nine last night, I was watching a film.", "Lúc chín giờ tối qua, tôi đang xem phim."),
            ex("I was having a shower when the phone rang.", "Tôi đang tắm thì điện thoại reo."),
            ex("While we were waiting for the bus, it started to rain.", "Trong lúc chúng tôi đang chờ xe buýt thì trời bắt đầu mưa."),
            ex("What were you doing when the lights went out?", "Bạn đang làm gì khi đèn tắt?"),
            ex("She wasn't listening, so she missed the address.", "Cô ấy không nghe nên đã bỏ lỡ địa chỉ."),
        ],
        "commonMistakes": [
            mistake("I was cook dinner when he called.", "I was cooking dinner when he called.", "Sau was/were phải dùng V-ing."),
            mistake("They was playing football.", "They were playing football.", "They / We / You đi với 'were'."),
            mistake("When I was walk home, I saw an accident.", "When I was walking home, I saw an accident.", "Hành động đang diễn ra: was + walking."),
            mistake("I was knowing the answer.", "I knew the answer.", "Động từ trạng thái (know, like, want) không dùng dạng tiếp diễn."),
            mistake("While the phone rang, I was sleeping.", "When the phone rang, I was sleeping.", "Hành động ngắn (rang) đi với 'when', không đi với 'while'."),
        ],
    },
    {
        "slug": "g16-used-to",
        "title": "Used to; more irregular past forms",
        "titleVi": "Used to (đã từng) và thêm động từ bất quy tắc",
        "summaryVi": "'Used to + động từ nguyên mẫu' nói về thói quen hoặc trạng thái trong quá khứ mà bây giờ không còn nữa: "
                     "I used to live in Hue (bây giờ tôi không sống ở đó). Phủ định và câu hỏi dùng did và bỏ -d: didn't use to, Did you use to…? "
                     "Khi kể tuổi thơ, hãy kết hợp used to với quá khứ đơn của các động từ bất quy tắc như fall → fell, steal → stole, lend → lent.",
        "formula": "S + used to + V                 → I used to walk to school.\n"
                   "S + didn't use to + V           → She didn't use to like coffee.\n"
                   "Did + S + use to + V…?          → Did you use to play football?\n\n"
                   "Bất quy tắc A2: fall-fell · fight-fought · lend-lent · shake-shook · shine-shone\n"
                   "shoot-shot · steal-stole · bite-bit · blow-blew · dig-dug · feed-fed\n"
                   "hang-hung · freeze-froze · forgive-forgave · lie-lay · tear-tore · bend-bent\n"
                   "beat-beat · burn-burnt · spread-spread · stick-stuck · sink-sank · sweep-swept\n"
                   "lead-led · rise-rose · swing-swung",
        "examples": [
            ex("I used to live in a small village.", "Tôi từng sống ở một ngôi làng nhỏ."),
            ex("My father used to smoke, but he stopped.", "Bố tôi từng hút thuốc nhưng đã bỏ rồi."),
            ex("We didn't use to have a car.", "Hồi trước nhà tôi không có ô tô."),
            ex("Did you use to wear a uniform at school?", "Hồi đi học bạn có phải mặc đồng phục không?"),
            ex("I fell off my bike, but I didn't cry.", "Tôi ngã xe đạp nhưng tôi không khóc."),
        ],
        "commonMistakes": [
            mistake("I use to live in Hue.", "I used to live in Hue.", "Câu khẳng định viết 'used to' (có -d)."),
            mistake("I used to living in Hue.", "I used to live in Hue.", "Sau used to là động từ nguyên mẫu."),
            mistake("I didn't used to like fish.", "I didn't use to like fish.", "Sau didn't bỏ -d: didn't use to."),
            mistake("I used to go to the gym now.", "I usually go to the gym now.", "Thói quen hiện tại dùng 'usually', không dùng 'used to'."),
            mistake("Someone stealed my bike.", "Someone stole my bike.", "steal là động từ bất quy tắc: steal → stole."),
        ],
    },
    {
        "slug": "g17-present-perfect",
        "title": "Present perfect: ever, never, just, already, yet",
        "titleVi": "Thì hiện tại hoàn thành: ever, never, just, already, yet",
        "summaryVi": "Hiện tại hoàn thành (have/has + V3) nối quá khứ với hiện tại. Ở A2 dùng cho hai việc: "
                     "(1) kinh nghiệm trong đời, không nói thời điểm cụ thể: Have you ever been to Japan? I've never eaten durian. "
                     "(2) việc vừa xong hoặc đã/chưa xong tính đến bây giờ: I've just finished. She's already left. Have you paid yet? "
                     "Khi nói thường rút gọn: I've, she's, we haven't. 'Been' dùng khi đã đi và đã về; 'gone' khi đi và chưa về.",
        "formula": "I / You / We / They + have + V3     → I've visited Hue.\n"
                   "He / She / It + has + V3            → She's finished the report.\n"
                   "Phủ định: haven't / hasn't + V3 · Câu hỏi: Have/Has + S + V3…?\n\n"
                   "ever (câu hỏi) · never (= chưa bao giờ) · just (vừa mới, đứng trước V3)\n"
                   "already (đã… rồi, trước V3) · yet (chưa / chưa?, cuối câu phủ định và câu hỏi)\n"
                   "been to (đã đến và đã về) · gone to (đã đi, chưa về)",
        "examples": [
            ex("Have you ever been to Da Lat?", "Bạn đã bao giờ đến Đà Lạt chưa?"),
            ex("I've never tried snails.", "Tôi chưa bao giờ ăn ốc."),
            ex("She's just sent the email.", "Cô ấy vừa gửi email."),
            ex("We've already checked in.", "Chúng tôi đã làm thủ tục rồi."),
            ex("Have you packed your bag yet? — Not yet.", "Bạn đã xếp đồ chưa? — Chưa."),
        ],
        "commonMistakes": [
            mistake("Have you ever go to Japan?", "Have you ever been to Japan?", "Sau have dùng V3: go → been/gone."),
            mistake("She have finished.", "She has finished.", "He / She / It đi với 'has'."),
            mistake("I have seen him yesterday.", "I saw him yesterday.", "Có thời điểm cụ thể (yesterday) thì dùng quá khứ đơn."),
            mistake("I didn't finish yet.", "I haven't finished yet.", "'yet' đi với hiện tại hoàn thành."),
            mistake("I have never not seen it.", "I have never seen it.", "never đã mang nghĩa phủ định, không thêm not."),
        ],
    },
    {
        "slug": "g18-perfect-vs-past",
        "title": "Present perfect or past simple; for and since",
        "titleVi": "Hiện tại hoàn thành hay quá khứ đơn; for và since",
        "summaryVi": "Quá khứ đơn dùng khi việc đã kết thúc và có (hoặc ngầm hiểu) thời điểm: yesterday, in 2019, last year, when I was young, ago. "
                     "Hiện tại hoàn thành dùng khi chưa nói thời điểm, hoặc việc bắt đầu trong quá khứ và vẫn còn đến bây giờ. "
                     "Với việc vẫn còn tiếp diễn, dùng for + khoảng thời gian (for three years) và since + mốc bắt đầu (since 2020, since Monday). "
                     "Câu hỏi: How long have you…? Thường kể chuyện bằng hiện tại hoàn thành rồi chuyển sang quá khứ đơn để nói chi tiết.",
        "formula": "Đã xong + có thời điểm → quá khứ đơn: I worked there in 2019.\n"
                   "Vẫn còn đến nay        → hiện tại hoàn thành: I've worked here for two years.\n\n"
                   "for + khoảng thời gian: for ten minutes, for a long time, for five years\n"
                   "since + mốc thời gian:  since 9 o'clock, since Monday, since 2020, since I was a child\n"
                   "How long have you + V3…? → I've lived here since 2021.\n\n"
                   "Tin mới → chi tiết: I've lost my phone. I left it on the bus this morning.",
        "examples": [
            ex("I've worked at this company for three years.", "Tôi đã làm ở công ty này được ba năm."),
            ex("She has lived in Hanoi since 2020.", "Cô ấy sống ở Hà Nội từ năm 2020."),
            ex("I worked in a bank before. I left in 2021.", "Trước đây tôi làm ngân hàng. Tôi nghỉ năm 2021."),
            ex("How long have you known Minh?", "Bạn quen Minh bao lâu rồi?"),
            ex("I've lost my wallet. I left it in a taxi.", "Tôi bị mất ví. Tôi để quên nó trên taxi."),
        ],
        "commonMistakes": [
            mistake("I live here since 2020.", "I've lived here since 2020.", "Việc bắt đầu trong quá khứ và vẫn còn: dùng hiện tại hoàn thành."),
            mistake("I've worked here since three years.", "I've worked here for three years.", "Khoảng thời gian dùng 'for'."),
            mistake("I've finished it last night.", "I finished it last night.", "Có 'last night' thì dùng quá khứ đơn."),
            mistake("How long are you working here?", "How long have you worked here?", "Hỏi khoảng thời gian đến nay: How long have you + V3."),
            mistake("When have you arrived?", "When did you arrive?", "Câu hỏi 'When' dùng quá khứ đơn."),
        ],
    },
    {
        "slug": "g19-quantifiers",
        "title": "Quantifiers: much, many, a lot of, a few, a little, too much",
        "titleVi": "Từ chỉ số lượng: much, many, a lot of, a few, a little, too much",
        "summaryVi": "Mở rộng G12 (some / any). Với danh từ đếm được số nhiều: many, a few (một vài, đủ dùng), few (rất ít, không đủ), too many. "
                     "Với danh từ không đếm được: much, a little (một ít), little (rất ít), too much. 'A lot of / lots of' dùng được cho cả hai. "
                     "Trong câu khẳng định, người bản xứ thường nói a lot of; much và many hay dùng trong câu phủ định và câu hỏi. "
                     "'Too much / too many' nghĩa là nhiều hơn mức cần (thường là vấn đề), 'enough' là vừa đủ.",
        "formula": "Đếm được (eggs, people):      many · a few · few · too many · a lot of\n"
                   "Không đếm được (rice, time):  much · a little · little · too much · a lot of\n\n"
                   "How many + N số nhiều…? · How much + N không đếm được…?\n"
                   "There isn't much milk.  ·  We don't have many eggs.\n"
                   "a few / a little = có một ít (tích cực) · few / little = gần như không có\n"
                   "too much / too many = nhiều quá · (not) enough + N = (không) đủ",
        "examples": [
            ex("We need a few onions and a little garlic.", "Chúng ta cần vài củ hành tây và một ít tỏi."),
            ex("How much rice do we need for ten people?", "Cần bao nhiêu gạo cho mười người?"),
            ex("There aren't many people at the market today.", "Hôm nay chợ không đông người lắm."),
            ex("You put too much salt in the soup.", "Bạn cho quá nhiều muối vào canh."),
            ex("We have plenty of chairs but not enough cups.", "Chúng ta có thừa ghế nhưng không đủ cốc."),
        ],
        "commonMistakes": [
            mistake("How many water do you drink?", "How much water do you drink?", "water không đếm được → How much."),
            mistake("There are too much cars.", "There are too many cars.", "cars đếm được → too many."),
            mistake("I have a little friends here.", "I have a few friends here.", "friends đếm được → a few."),
            mistake("We don't have much eggs.", "We don't have many eggs.", "eggs đếm được → many."),
            mistake("I'm busy. I have few time.", "I'm busy. I have little time.", "time không đếm được → little / not much."),
        ],
    },
    {
        "slug": "g20-obligation-possibility",
        "title": "have to, don't have to, mustn't; might and could",
        "titleVi": "Bắt buộc, không cần, cấm; might và could (khả năng)",
        "summaryVi": "'Have to' = phải (quy định, hoàn cảnh bắt buộc): I have to wear a uniform. 'Don't have to' = không cần (không bắt buộc, làm cũng được): "
                     "You don't have to bring food. 'Mustn't' = không được phép (cấm): You mustn't smoke here. Người Việt hay nhầm don't have to với mustn't. "
                     "'Might / could + V' nói một việc có thể xảy ra nhưng không chắc: It might rain. The bus could be late. "
                     "Phủ định khả năng: might not (có thể sẽ không).",
        "formula": "I / You / We / They + have to + V     → We have to sign in.\n"
                   "He / She / It + has to + V           → She has to work on Saturday.\n"
                   "don't / doesn't have to + V          → You don't have to pay. (không cần)\n"
                   "mustn't + V                          → You mustn't park here. (cấm)\n"
                   "Quá khứ: had to / didn't have to\n"
                   "Câu hỏi: Do I have to…? · Does she have to…?\n\n"
                   "might / could + V   → It might be expensive. (có thể)\n"
                   "might not + V       → I might not come. (có thể không)",
        "examples": [
            ex("All visitors have to sign in at reception.", "Tất cả khách phải ký tên ở quầy lễ tân."),
            ex("You don't have to book. Just come.", "Bạn không cần đặt trước. Cứ đến thôi."),
            ex("You mustn't use your phone in the exam.", "Bạn không được dùng điện thoại trong phòng thi."),
            ex("Do I have to bring my passport?", "Tôi có phải mang hộ chiếu không?"),
            ex("Take an umbrella. It might rain later.", "Mang theo ô nhé. Lát nữa có thể mưa."),
        ],
        "commonMistakes": [
            mistake("She have to work late.", "She has to work late.", "He / She / It → has to."),
            mistake("I must to go now.", "I must go now.", "Sau must / mustn't không có 'to'."),
            mistake("You mustn't come early. (= không cần)", "You don't have to come early.", "Không bắt buộc → don't have to; mustn't là cấm."),
            mistake("Do I must pay now?", "Do I have to pay now?", "Câu hỏi về bắt buộc: Do I have to…?"),
            mistake("It might rains tonight.", "It might rain tonight.", "Sau might / could dùng động từ nguyên mẫu."),
        ],
    },
    {
        "slug": "g21-verb-ing-to",
        "title": "Verb + -ing or verb + to-infinitive",
        "titleVi": "Động từ + V-ing hay động từ + to V",
        "summaryVi": "Mở rộng G13 (like + -ing). Một số động từ đi với V-ing: enjoy, finish, mind, practise, stop, avoid, keep, suggest. "
                     "Một số động từ đi với to + V: want, hope, decide, plan, promise, agree, learn, need, forget, would like. "
                     "Like, love, hate, start, begin dùng được cả hai mà nghĩa gần như không đổi. "
                     "Sau giới từ (about, of, for, at, before, after) luôn dùng V-ing: I'm good at cooking. Thanks for helping.",
        "formula": "+ V-ing:  enjoy · finish · mind · practise · stop · avoid · keep · suggest\n"
                   "           → I enjoy cooking. Have you finished packing?\n"
                   "+ to V:   want · hope · decide · plan · promise · agree · learn · need · forget\n"
                   "           → We decided to rent a flat. I hope to see you soon.\n"
                   "Cả hai:   like · love · hate · start · begin\n"
                   "Sau giới từ: + V-ing → before leaving, interested in learning\n"
                   "Would you mind + V-ing…? → Would you mind opening the window?",
        "examples": [
            ex("I enjoy cooking for my friends.", "Tôi thích nấu ăn cho bạn bè."),
            ex("We've decided to move to a bigger flat.", "Chúng tôi đã quyết định chuyển đến căn hộ lớn hơn."),
            ex("Have you finished unpacking?", "Bạn dỡ đồ xong chưa?"),
            ex("I'm planning to have a party on Saturday.", "Tôi định tổ chức tiệc vào thứ Bảy."),
            ex("Would you mind watering my plants?", "Bạn có phiền tưới cây giúp tôi không?"),
        ],
        "commonMistakes": [
            mistake("I enjoy to cook.", "I enjoy cooking.", "enjoy + V-ing."),
            mistake("I want going home.", "I want to go home.", "want + to V."),
            mistake("We decided renting a car.", "We decided to rent a car.", "decide + to V."),
            mistake("Thanks for help me.", "Thanks for helping me.", "Sau giới từ 'for' dùng V-ing."),
            mistake("Would you mind to close the door?", "Would you mind closing the door?", "mind + V-ing."),
        ],
    },
    {
        "slug": "g22-first-conditional",
        "title": "First conditional; when and as soon as",
        "titleVi": "Câu điều kiện loại 1; when và as soon as",
        "summaryVi": "Câu điều kiện loại 1 nói về một việc có thể xảy ra trong tương lai và kết quả của nó: If it rains, we'll stay at home. "
                     "Mệnh đề 'if' dùng hiện tại đơn (không dùng will), mệnh đề kết quả dùng will / won't (hoặc might, can, câu mệnh lệnh). "
                     "Hai mệnh đề đổi chỗ được; khi 'if' đứng đầu thì có dấu phẩy. "
                     "'When' dùng cho việc chắc chắn sẽ xảy ra, 'as soon as' = ngay khi, 'unless' = trừ khi (= if… not). Sau chúng cũng dùng hiện tại đơn.",
        "formula": "If + hiện tại đơn, S + will / won't + V\n"
                   "   → If you take a taxi, you'll arrive on time.\n"
                   "S + will + V + if + hiện tại đơn\n"
                   "   → You'll miss the bus if you don't hurry.\n"
                   "When / As soon as + hiện tại đơn, S + will + V\n"
                   "   → I'll call you as soon as I land.\n"
                   "unless = if … not → We'll go unless it rains.",
        "examples": [
            ex("If it rains tomorrow, we'll visit the museum.", "Nếu mai trời mưa, chúng ta sẽ đi bảo tàng."),
            ex("You won't get a seat if you don't book early.", "Bạn sẽ không có chỗ nếu không đặt sớm."),
            ex("I'll send you the photos when I get home.", "Tôi sẽ gửi ảnh cho bạn khi về đến nhà."),
            ex("Call me as soon as the tour bus arrives.", "Gọi cho tôi ngay khi xe tour đến."),
            ex("If you're free on Sunday, we can go hiking.", "Nếu Chủ nhật bạn rảnh, chúng ta có thể đi leo núi."),
        ],
        "commonMistakes": [
            mistake("If it will rain, we'll stay home.", "If it rains, we'll stay home.", "Sau 'if' dùng hiện tại đơn, không dùng will."),
            mistake("If you hurry, you catch the train.", "If you hurry, you'll catch the train.", "Mệnh đề kết quả cần will."),
            mistake("I'll call you when I will arrive.", "I'll call you when I arrive.", "Sau when / as soon as dùng hiện tại đơn."),
            mistake("If she come, I'll be happy.", "If she comes, I'll be happy.", "She → comes (hiện tại đơn có -s)."),
            mistake("Unless you don't hurry, you'll be late.", "Unless you hurry, you'll be late.", "unless đã có nghĩa phủ định (if not)."),
        ],
    },
    {
        "slug": "g23-relative-clauses",
        "title": "Relative clauses: who, which, that, where",
        "titleVi": "Mệnh đề quan hệ: who, which, that, where",
        "summaryVi": "Mệnh đề quan hệ giúp nối hai câu và nói rõ người, vật hay nơi nào: The man who lives next door is a doctor. "
                     "Dùng who cho người, which cho vật, that cho cả người và vật (thân mật hơn), where cho nơi chốn. "
                     "Who/which/that thay cho chủ ngữ hoặc tân ngữ, nên không lặp lại he, she, it trong mệnh đề. "
                     "Khi who/which/that là tân ngữ, có thể bỏ đi: The phone (that) I bought is great.",
        "formula": "Người:  N + who / that + V…   → She's the colleague who helped me.\n"
                   "Vật:    N + which / that + V… → This is the app which tracks orders.\n"
                   "Nơi:    N + where + S + V…     → That's the cafe where we met.\n\n"
                   "Nối câu: I have a friend. She works in Japan.\n"
                   "       → I have a friend who works in Japan.\n"
                   "Tân ngữ (có thể bỏ that): The film (that) we saw was long.",
        "examples": [
            ex("Linh is the designer who made our new logo.", "Linh là nhà thiết kế đã làm logo mới cho chúng ta."),
            ex("This is the button which mutes the microphone.", "Đây là nút tắt micro."),
            ex("Hoi An is a town where you can walk everywhere.", "Hội An là thị trấn mà bạn có thể đi bộ khắp nơi."),
            ex("The hotel that we booked has a pool.", "Khách sạn mà chúng tôi đặt có hồ bơi."),
            ex("I need someone who speaks Japanese.", "Tôi cần một người nói được tiếng Nhật."),
        ],
        "commonMistakes": [
            mistake("The man which lives next door is kind.", "The man who lives next door is kind.", "Người → who (hoặc that)."),
            mistake("The phone who I bought is broken.", "The phone that I bought is broken.", "Vật → which / that."),
            mistake("She's the girl who she sings in the band.", "She's the girl who sings in the band.", "Không lặp chủ ngữ 'she' sau who."),
            mistake("This is the cafe which we met.", "This is the cafe where we met.", "Nơi chốn → where."),
            mistake("The book that I read it was great.", "The book that I read was great.", "Không lặp tân ngữ 'it' trong mệnh đề."),
        ],
    },
    {
        "slug": "g24-comparison-adverbs",
        "title": "too / enough, (not) as … as, adverbs of manner",
        "titleVi": "too / enough, (not) as … as và trạng từ chỉ cách thức",
        "summaryVi": "'Too + tính từ' = quá (nên có vấn đề): The room is too small. 'Tính từ + enough' = đủ: It's big enough. "
                     "'Enough + danh từ' = đủ cái gì: We don't have enough time. "
                     "So sánh bằng: as + tính từ + as (bằng); not as … as (không bằng). "
                     "Trạng từ chỉ cách thức nói hành động diễn ra thế nào, thường là tính từ + -ly: slow → slowly, careful → carefully, easy → easily. "
                     "Bất quy tắc: good → well, fast → fast, hard → hard, late → late.",
        "formula": "too + adj (+ for sb / to V)   → It's too expensive for me.\n"
                   "adj + enough (+ to V)         → Is the car big enough?\n"
                   "enough + N                    → There aren't enough seats.\n"
                   "as + adj + as                 → This phone is as good as that one.\n"
                   "not as + adj + as             → The new hotel isn't as quiet as the old one.\n"
                   "V + adv                       → She speaks English fluently.\n"
                   "adj → adv: quick → quickly · happy → happily · good → well · fast → fast",
        "examples": [
            ex("This room is too small for four people.", "Căn phòng này quá nhỏ cho bốn người."),
            ex("Is your English good enough for the interview?", "Tiếng Anh của bạn có đủ tốt cho buổi phỏng vấn không?"),
            ex("The new plan isn't as cheap as the old one.", "Gói mới không rẻ bằng gói cũ."),
            ex("Please drive carefully. The road is wet.", "Lái xe cẩn thận nhé. Đường ướt đấy."),
            ex("She explained everything clearly and patiently.", "Cô ấy giải thích mọi thứ rõ ràng và kiên nhẫn."),
        ],
        "commonMistakes": [
            mistake("The room is enough big.", "The room is big enough.", "Tính từ đứng trước enough."),
            mistake("It's too much expensive.", "It's too expensive.", "Không nói 'too much' trước tính từ."),
            mistake("This phone is as better as that one.", "This phone is as good as that one.", "as + tính từ nguyên dạng + as."),
            mistake("He drives very careful.", "He drives very carefully.", "Bổ nghĩa cho động từ dùng trạng từ (carefully)."),
            mistake("She speaks English very good.", "She speaks English very well.", "good → well."),
        ],
    },
]


def check(points):
    """Every example and corrected sentence fits the A2 length limit."""
    problems = []
    slugs = set()
    for point in points:
        if point["slug"] in slugs:
            problems.append(f"duplicate slug {point['slug']}")
        slugs.add(point["slug"])
        if not re.match(r"^g(1[5-9]|2[0-4])-[a-z0-9-]+$", point["slug"]):
            problems.append(f"slug outside G15-G24: {point['slug']}")
        if len(point["examples"]) != 5 or not 4 <= len(point["commonMistakes"]) <= 6:
            problems.append(f"{point['slug']}: need 5 examples and 4-6 mistakes")
        for sentence in [e["en"] for e in point["examples"]] + [m["right"] for m in point["commonMistakes"]]:
            if len(sentence.split()) > MAX_WORDS:
                problems.append(f"{point['slug']}: longer than {MAX_WORDS} words: {sentence}")
    return problems


problems = check(points)
if problems:
    raise SystemExit("\n".join(problems))

for index, point in enumerate(points, start=1):
    point["cefrLevel"] = "A2"
    point["orderIndex"] = 14 + index  # after A1's G1-G14

bundle = {"version": 1, "courseSlug": "foundation-english", "cefrLevel": "A2", "grammarPoints": points, "topics": []}
with open("a2-grammar.json", "w", encoding="utf-8") as fh:
    json.dump(bundle, fh, ensure_ascii=False, indent=2)
    fh.write("\n")
print(f"grammar points={len(points)}")
