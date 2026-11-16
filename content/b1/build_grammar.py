"""Authoring source for the 15 B1 grammar theory cards G25-G39 (Task D27).

Week plan (docs/foundation-spec.md §2.6):
  Week 1   G25 narrative tenses (past perfect + past simple / past continuous)
  Week 2   G26 future forms (will, going to, present continuous, present simple)
  Week 3   G27 present perfect continuous vs present perfect simple
  Week 5   G28 passive: present and past simple, by + agent
  Week 6   G29 passive with present perfect, will and modals + have something done
  Week 7   G30 modals of deduction · G31 second conditional
  Week 9   G32 reported statements
  Week 10  G33 reported questions and commands · G34 non-defining relative clauses, whose
  Week 11  G35 phrasal verbs: separable and inseparable
  Week 13  G36 third conditional and should have
  Week 14  G37 wish / if only · G38 used to / be used to / get used to
  Week 15  G39 linking for argument and contrast
  (weeks 4, 8, 12 and 16 review the points so far)

Usage (from content/b1):  python3 build_grammar.py   →  b1-grammar.json
Import b1-grammar.json BEFORE the B1 week bundles so GRAMMAR activities link to
their theory card. Exercises practise a card through skill tag "grammar:<slug>"
(the week builders hold the practice banks, as in A1-A2). The dashboard treats
g25, g26, g27, g31 and g36 as tense points (foundation service tenseTags).
"""
import json
import re

MAX_WORDS = 20  # B1 sentence limit


def ex(en, vi):
    return {"en": en, "vi": vi}


def mistake(wrong, right, note):
    return {"wrong": wrong, "right": right, "noteVi": note}


points = [
    {
        "slug": "g25-narrative-tenses",
        "title": "Narrative tenses: past perfect, past simple and past continuous",
        "titleVi": "Các thì kể chuyện: quá khứ hoàn thành, quá khứ đơn và quá khứ tiếp diễn",
        "summaryVi": "Khi kể chuyện, quá khứ đơn kể các sự việc chính theo thứ tự; quá khứ tiếp diễn (was/were + V-ing) tả bối cảnh "
                     "đang diễn ra; quá khứ hoàn thành (had + V3) nói một việc đã xảy ra TRƯỚC một mốc trong quá khứ. "
                     "Ví dụ: When I arrived, the film had already started (phim bắt đầu trước khi tôi đến). "
                     "Nếu dùng quá khứ đơn cho cả hai (When I arrived, the film started) thì nghĩa là phim bắt đầu ngay lúc tôi đến. "
                     "Khi nói, had thường rút gọn thành 'd: I'd, she'd, they'd. Hay đi với already, just, never, by the time, before, after.",
        "formula": "Sự việc chính:   S + V2 (quá khứ đơn)                 → I opened the door.\n"
                   "Bối cảnh:        S + was/were + V-ing                 → It was raining.\n"
                   "Việc xảy ra trước: S + had + V3                        → Someone had broken the window.\n"
                   "Phủ định: hadn't + V3 · Câu hỏi: Had + S + V3…?\n\n"
                   "by the time / when + quá khứ đơn, S + had + V3\n"
                   "→ By the time we got there, the shop had closed.\n"
                   "Rút gọn: I had → I'd · she had → she'd (I'd = I had hoặc I would: xem động từ sau)",
        "examples": [
            ex("When I got to the station, the train had already left.", "Khi tôi đến ga thì tàu đã chạy mất rồi."),
            ex("It was raining and everyone was waiting for the bus.", "Trời đang mưa và mọi người đang chờ xe buýt."),
            ex("She had never flown before, so she was very nervous.", "Cô ấy chưa bao giờ đi máy bay nên rất hồi hộp."),
            ex("By the time the police arrived, the thief had escaped.", "Khi cảnh sát đến thì tên trộm đã trốn thoát."),
            ex("I realized that I'd left my wallet at home.", "Tôi nhận ra là mình đã để quên ví ở nhà."),
        ],
        "commonMistakes": [
            mistake("When I arrived, the meeting already started.", "When I arrived, the meeting had already started.",
                    "Việc xảy ra trước một mốc quá khứ dùng had + V3."),
            mistake("I had went to the bank before work.", "I had gone to the bank before work.", "Sau had dùng V3: go → gone."),
            mistake("She told me she has lost her keys.", "She told me she had lost her keys.",
                    "Kể chuyện ở quá khứ thì lùi has lost → had lost."),
            mistake("While I walked home, it was starting to rain.", "While I was walking home, it started to rain.",
                    "Hành động dài làm nền dùng quá khứ tiếp diễn; hành động ngắn xen vào dùng quá khứ đơn."),
            mistake("I had seen him yesterday at the café.", "I saw him yesterday at the café.",
                    "Không có mốc 'trước đó' thì chỉ dùng quá khứ đơn, đừng lạm dụng had."),
        ],
    },
    {
        "slug": "g26-future-forms",
        "title": "Future forms: will, going to, present continuous and present simple",
        "titleVi": "Các cách nói tương lai: will, going to, hiện tại tiếp diễn và hiện tại đơn",
        "summaryVi": "Tiếng Anh có nhiều cách nói về tương lai, chọn theo ý nghĩa: "
                     "'going to' cho dự định đã có từ trước và dự đoán có dấu hiệu rõ (Look at the clouds, it's going to rain); "
                     "hiện tại tiếp diễn cho kế hoạch đã sắp xếp cụ thể với người khác, giờ giấc (I'm meeting the client at 3); "
                     "hiện tại đơn cho lịch trình cố định (The train leaves at 7.15); "
                     "'will' cho quyết định ngay lúc nói, lời hứa, lời đề nghị giúp và dự đoán theo ý kiến (I think prices will rise). "
                     "Khi nói, will rút gọn thành 'll và going to thường nghe như /ɡənə/.",
        "formula": "Dự định:            S + am/is/are going to + V    → We're going to move house.\n"
                   "Sắp xếp cụ thể:     S + am/is/are + V-ing         → I'm flying to Da Nang on Friday.\n"
                   "Lịch trình:         S + V(s/es)                   → The meeting starts at nine.\n"
                   "Quyết định tức thì: S + will + V                  → I'll call him now.\n"
                   "Hứa / đề nghị:      I'll… / Shall I…? / I won't…  → I'll help you with that.\n"
                   "Dự đoán:            I think / probably + will      → It'll probably be busy.",
        "examples": [
            ex("I'm going to apply for a new job next year.", "Năm sau tôi định nộp đơn xin việc mới."),
            ex("We're having dinner with my parents on Saturday.", "Thứ Bảy chúng tôi ăn tối với bố mẹ."),
            ex("The last bus leaves at eleven, so don't be late.", "Chuyến xe buýt cuối chạy lúc mười một giờ, đừng về muộn nhé."),
            ex("The phone's ringing. Don't worry, I'll answer it.", "Điện thoại reo kìa. Đừng lo, để tôi nghe."),
            ex("I promise I won't tell anyone your secret.", "Tôi hứa sẽ không kể bí mật của bạn với ai."),
        ],
        "commonMistakes": [
            mistake("I will meet my boss tomorrow at ten, we arranged it.", "I'm meeting my boss tomorrow at ten; we arranged it.",
                    "Lịch hẹn đã sắp xếp dùng hiện tại tiếp diễn."),
            mistake("Wait, I am helping you with that bag.", "Wait, I'll help you with that bag.",
                    "Quyết định giúp ngay lúc nói dùng will."),
            mistake("The train will leave at 7.15 every morning.", "The train leaves at 7.15 every morning.",
                    "Lịch trình cố định dùng hiện tại đơn."),
            mistake("I'm going to the gym tomorrow, I decide it now.", "OK, I'll go to the gym tomorrow.",
                    "Vừa quyết định thì dùng will; going to dành cho dự định có từ trước."),
            mistake("When I will arrive, I'll call you.", "When I arrive, I'll call you.",
                    "Sau when, as soon as, before, after dùng hiện tại đơn dù nói về tương lai."),
        ],
    },
    {
        "slug": "g27-present-perfect-continuous",
        "title": "Present perfect continuous; for and since",
        "titleVi": "Thì hiện tại hoàn thành tiếp diễn; for và since",
        "summaryVi": "Hiện tại hoàn thành tiếp diễn (have/has been + V-ing) nhấn mạnh một hoạt động kéo dài từ quá khứ đến bây giờ, "
                     "thường còn đang tiếp tục, hoặc vừa dừng và còn để lại dấu vết: I've been waiting for an hour. "
                     "You're wet! Have you been running? So với hiện tại hoàn thành đơn: dạng tiếp diễn nói về QUÁ TRÌNH (bao lâu), "
                     "dạng đơn nói về KẾT QUẢ (được bao nhiêu, xong chưa): I've been writing emails all morning / I've written ten emails. "
                     "Động từ trạng thái (know, like, have = sở hữu) không dùng dạng tiếp diễn: I've known her for years.",
        "formula": "I / You / We / They + have been + V-ing   → I've been learning English for two years.\n"
                   "He / She / It + has been + V-ing          → She's been working here since May.\n"
                   "Câu hỏi: How long have you been + V-ing…? · Phủ định: haven't been + V-ing\n\n"
                   "Quá trình (bao lâu):   I've been painting the room all day.\n"
                   "Kết quả (bao nhiêu):   I've painted two walls.\n"
                   "for + khoảng thời gian · since + mốc thời gian",
        "examples": [
            ex("I've been waiting for the doctor for forty minutes.", "Tôi đã chờ bác sĩ bốn mươi phút rồi."),
            ex("How long have you been living in this neighborhood?", "Bạn sống ở khu này được bao lâu rồi?"),
            ex("She's been studying all evening, so she's very tired.", "Cô ấy học cả buổi tối nên rất mệt."),
            ex("It's been raining since Monday, and the streets are flooded.", "Trời mưa từ thứ Hai và các con phố bị ngập."),
            ex("I've been reading this book for a week, but I've only read half.", "Tôi đọc cuốn này một tuần rồi mà mới được một nửa."),
        ],
        "commonMistakes": [
            mistake("I am waiting here since two o'clock.", "I've been waiting here since two o'clock.",
                    "Việc kéo dài từ quá khứ đến nay không dùng hiện tại tiếp diễn."),
            mistake("I've been knowing him for ten years.", "I've known him for ten years.", "know là động từ trạng thái, không dùng -ing."),
            mistake("She has been work here for a year.", "She has been working here for a year.", "Sau been phải là V-ing."),
            mistake("I've been drinking three cups of coffee today.", "I've drunk three cups of coffee today.",
                    "Nói số lượng, kết quả dùng hiện tại hoàn thành đơn."),
            mistake("How long are you learning English?", "How long have you been learning English?",
                    "Hỏi 'bao lâu rồi' dùng How long have you been + V-ing."),
        ],
    },
    {
        "slug": "g28-passive-simple",
        "title": "The passive: present and past simple, by + agent",
        "titleVi": "Câu bị động: hiện tại đơn và quá khứ đơn, by + người làm",
        "summaryVi": "Câu bị động (be + V3) dùng khi điều quan trọng là SỰ VIỆC hoặc ĐỐI TƯỢNG chịu tác động, không phải người làm, "
                     "hoặc khi không biết / không cần nói ai làm: Rice is grown in the Mekong Delta. My bike was stolen. "
                     "Chỉ thêm 'by + người làm' khi thông tin đó có ích: The bridge was designed by a French engineer. "
                     "Bị động rất hay gặp khi mô tả quy trình, lịch sử công ty, tin tức và trong bài IELTS Writing Task 1 (quy trình). "
                     "Chỉ động từ có tân ngữ mới đổi sang bị động được (không nói 'The accident was happened').",
        "formula": "Hiện tại đơn: S + am/is/are + V3   → Coffee is exported to many countries.\n"
                   "Quá khứ đơn:  S + was/were + V3    → The museum was built in 1910.\n"
                   "Phủ định: isn't / wasn't + V3 · Câu hỏi: Is/Was + S + V3…?\n"
                   "Người làm: … + by + O              → The song was written by Trinh Cong Son.\n\n"
                   "Chủ động → bị động: They make cars here. → Cars are made here.",
        "examples": [
            ex("The beans are picked by hand and dried in the sun.", "Hạt cà phê được hái bằng tay và phơi nắng."),
            ex("This company was founded in 1998 by two students.", "Công ty này được hai sinh viên thành lập năm 1998."),
            ex("My car was damaged in the storm last night.", "Xe của tôi bị hư hại trong cơn bão đêm qua."),
            ex("Are the exams marked by your own teachers?", "Bài thi có được chính giáo viên của bạn chấm không?"),
            ex("The results weren't announced until Friday.", "Mãi đến thứ Sáu kết quả mới được công bố."),
        ],
        "commonMistakes": [
            mistake("The letter was send yesterday.", "The letter was sent yesterday.", "Bị động dùng V3: send → sent."),
            mistake("English is speak all over the world.", "English is spoken all over the world.", "Sau be phải là V3: spoken."),
            mistake("The accident was happened at night.", "The accident happened at night.",
                    "happen không có tân ngữ nên không có dạng bị động."),
            mistake("The cake made by my mother.", "The cake was made by my mother.", "Bị động phải có động từ be."),
            mistake("My phone was stolen by someone.", "My phone was stolen.", "Không cần 'by someone' khi không biết người làm."),
        ],
    },
    {
        "slug": "g29-passive-perfect-modal",
        "title": "Passive with present perfect, will and modals; have something done",
        "titleVi": "Bị động với hiện tại hoàn thành, will và động từ khuyết thiếu; have something done",
        "summaryVi": "Bị động có thể đi với các thì và động từ khuyết thiếu khác, chỉ cần giữ 'be' ở đúng dạng rồi thêm V3: "
                     "has been sent (đã được gửi), will be delivered (sẽ được giao), can be done (có thể được làm), must be paid (phải được trả). "
                     "'Have something done' (hoặc get something done) nghĩa là NHỜ / THUÊ người khác làm việc gì cho mình: "
                     "I had my phone repaired = Tôi mang điện thoại đi sửa (thợ sửa, không phải tôi). "
                     "Người Việt hay nói 'I repaired my phone' dù không tự sửa, nghe như mình tự làm.",
        "formula": "Hiện tại hoàn thành: has/have been + V3   → Your order has been shipped.\n"
                   "Tương lai:           will be + V3          → The results will be sent by email.\n"
                   "Khuyết thiếu:        can/must/should be + V3 → The form must be signed.\n\n"
                   "Nhờ / thuê làm:  S + have/get + O + V3\n"
                   "→ I'm having my hair cut tomorrow. · We got the car serviced last week.",
        "examples": [
            ex("Your password has been changed successfully.", "Mật khẩu của bạn đã được thay đổi thành công."),
            ex("The new software will be installed over the weekend.", "Phần mềm mới sẽ được cài đặt vào cuối tuần."),
            ex("This problem can be fixed in ten minutes.", "Vấn đề này có thể được khắc phục trong mười phút."),
            ex("I had my laptop repaired at a shop near the office.", "Tôi mang máy tính đi sửa ở một cửa hàng gần cơ quan."),
            ex("You should get your eyes tested every year.", "Bạn nên đi kiểm tra mắt mỗi năm."),
        ],
        "commonMistakes": [
            mistake("Your parcel has delivered.", "Your parcel has been delivered.", "Bị động ở hiện tại hoàn thành cần 'been'."),
            mistake("The form must be sign by the manager.", "The form must be signed by the manager.", "Sau must be dùng V3."),
            mistake("I cut my hair yesterday at the salon.", "I had my hair cut yesterday at the salon.",
                    "Thợ cắt cho mình thì dùng have something done."),
            mistake("I had repaired my car.", "I had my car repaired.", "Trật tự là have + đồ vật + V3."),
            mistake("The meeting will be cancel.", "The meeting will be canceled.", "Sau will be dùng V3."),
        ],
    },
    {
        "slug": "g30-modals-deduction",
        "title": "Modals of deduction: must, might, could, can't",
        "titleVi": "Động từ khuyết thiếu để suy đoán: must, might, could, can't",
        "summaryVi": "Dùng để đoán điều gì đó dựa trên dấu hiệu, theo mức độ chắc chắn: "
                     "must (chắc chắn là đúng, khoảng 90%), might / may / could (có thể, khoảng 50%), can't (chắc chắn không đúng). "
                     "He's not answering. He must be busy. · She might be at the gym. · That can't be Minh, he's in Japan. "
                     "Lưu ý: phủ định của 'must' khi suy đoán là 'can't', không phải mustn't (mustn't = cấm). "
                     "Đoán về quá khứ: must/might/can't + have + V3 (He must have missed the bus).",
        "formula": "Hiện tại:  S + must / might / may / could / can't + V\n"
                   "           S + must / might / can't + be + V-ing\n"
                   "→ The lights are off. They must be asleep.\n"
                   "→ She might be working late.\n\n"
                   "Quá khứ:   S + must / might / could / can't + have + V3\n"
                   "→ The road is wet. It must have rained.\n"
                   "Chắc chắn đúng: must · có thể: might / may / could · chắc chắn không: can't",
        "examples": [
            ex("You've been traveling all day. You must be exhausted.", "Bạn đi cả ngày rồi. Chắc hẳn bạn mệt lắm."),
            ex("I'm not sure where Lan is. She might be in a meeting.", "Tôi không chắc Lan ở đâu. Có thể cô ấy đang họp."),
            ex("That can't be the right price. It's far too cheap.", "Không thể là giá đúng được. Rẻ quá."),
            ex("The parcel hasn't arrived. It could be at the post office.", "Bưu kiện chưa đến. Có thể nó đang ở bưu điện."),
            ex("He looks upset. He must have failed the test.", "Trông anh ấy buồn. Chắc là anh ấy trượt bài kiểm tra rồi."),
        ],
        "commonMistakes": [
            mistake("He mustn't be at home; his car isn't here.", "He can't be at home; his car isn't here.",
                    "Đoán chắc chắn KHÔNG đúng dùng can't."),
            mistake("She must to be tired.", "She must be tired.", "Sau must / might / can't dùng động từ nguyên mẫu, không có to."),
            mistake("He might is at work.", "He might be at work.", "Sau might dùng be, không dùng is."),
            mistake("They must have forget the meeting.", "They must have forgotten the meeting.", "Sau have dùng V3."),
            mistake("Maybe she is busy, she must be.", "She might be busy.", "Chưa chắc chắn thì dùng might, không dùng must."),
        ],
    },
    {
        "slug": "g31-second-conditional",
        "title": "Second conditional: If I had…, I would…",
        "titleVi": "Câu điều kiện loại 2: If I had…, I would…",
        "summaryVi": "Câu điều kiện loại 2 nói về tình huống KHÔNG CÓ THẬT hoặc khó xảy ra ở hiện tại / tương lai và kết quả tưởng tượng: "
                     "If I had more time, I would learn to play the guitar (thực tế tôi không có thời gian). "
                     "Mệnh đề if dùng quá khứ đơn nhưng nghĩa là hiện tại; mệnh đề chính dùng would / could / might + V. "
                     "Với 'be', dùng 'were' cho mọi ngôi, nhất là trong câu khuyên: If I were you, I'd take the job. "
                     "So với loại 1 (If it rains, I'll stay home): loại 1 là việc có thể xảy ra thật, loại 2 là giả định.",
        "formula": "If + S + V2 (quá khứ đơn), S + would / could / might + V\n"
                   "→ If I won the lottery, I would travel around the world.\n"
                   "S + would + V + if + S + V2\n"
                   "→ I'd buy a bigger flat if I earned more.\n\n"
                   "Khuyên: If I were you, I'd…\n"
                   "Rút gọn: I would → I'd · would not → wouldn't",
        "examples": [
            ex("If I had a car, I would drive to work.", "Nếu tôi có ô tô, tôi sẽ lái xe đi làm."),
            ex("What would you do if you lost your passport abroad?", "Bạn sẽ làm gì nếu mất hộ chiếu ở nước ngoài?"),
            ex("If I were you, I'd talk to the manager.", "Nếu tôi là bạn, tôi sẽ nói chuyện với quản lý."),
            ex("We could go to the beach if it weren't so cold.", "Chúng ta có thể ra biển nếu trời không lạnh thế này."),
            ex("She wouldn't be so tired if she went to bed earlier.", "Cô ấy sẽ không mệt như vậy nếu đi ngủ sớm hơn."),
        ],
        "commonMistakes": [
            mistake("If I have more money, I would buy a house.", "If I had more money, I would buy a house.",
                    "Mệnh đề if của loại 2 dùng quá khứ đơn."),
            mistake("If I would know the answer, I would tell you.", "If I knew the answer, I would tell you.",
                    "Không dùng would trong mệnh đề if."),
            mistake("If I was you, I will apply.", "If I were you, I would apply.", "Loại 2: were … would."),
            mistake("I would to help you if I could.", "I would help you if I could.", "Sau would dùng động từ nguyên mẫu, không có to."),
            mistake("If she studied harder, she will pass.", "If she studied harder, she would pass.",
                    "Không trộn loại 1 và loại 2: studied đi với would."),
        ],
    },
    {
        "slug": "g32-reported-statements",
        "title": "Reported statements: say and tell, tense backshift",
        "titleVi": "Câu tường thuật (câu kể): say và tell, lùi thì",
        "summaryVi": "Khi kể lại lời người khác, ta thường lùi thì một bậc: am/is → was, present simple → past simple, "
                     "will → would, can → could, past simple / present perfect → past perfect. "
                     "Đại từ, từ chỉ thời gian và nơi chốn cũng đổi theo: I → he/she, today → that day, tomorrow → the next day, "
                     "here → there, this → that. "
                     "'tell' luôn cần người nghe (told me, told us); 'say' không cần (said that…) hoặc dùng say to somebody. "
                     "Nếu điều được kể vẫn còn đúng, có thể giữ nguyên thì: She said she lives in Hue.",
        "formula": "\"I'm tired.\"            → She said (that) she was tired.\n"
                   "\"I'll call you.\"        → He told me (that) he would call me.\n"
                   "\"We've finished.\"       → They said they had finished.\n"
                   "\"I can't come.\"         → She said she couldn't come.\n\n"
                   "say (that) … · say to sb … · tell sb (that) …\n"
                   "today → that day · tomorrow → the next day · yesterday → the day before\n"
                   "here → there · this → that · now → then",
        "examples": [
            ex("The guide said the museum was closed on Mondays.", "Hướng dẫn viên nói bảo tàng đóng cửa vào thứ Hai."),
            ex("My manager told me that I had done a great job.", "Quản lý nói với tôi rằng tôi đã làm rất tốt."),
            ex("She said she would send the documents the next day.", "Cô ấy nói sẽ gửi tài liệu vào ngày hôm sau."),
            ex("He told us he couldn't find a hotel near the station.", "Anh ấy nói với chúng tôi là không tìm được khách sạn gần ga."),
            ex("They said they were staying there for a week.", "Họ nói họ sẽ ở đó một tuần."),
        ],
        "commonMistakes": [
            mistake("He said me that he was busy.", "He told me that he was busy.", "Có người nghe ngay sau thì dùng tell, không dùng say."),
            mistake("She told that she liked the hotel.", "She said that she liked the hotel.", "tell phải có người nghe; không có thì dùng say."),
            mistake("He said he will come tomorrow.", "He said he would come the next day.", "Lùi will → would và tomorrow → the next day."),
            mistake("She said she has lost her phone.", "She said she had lost her phone.", "Lùi present perfect → past perfect."),
            mistake("He told to me the truth.", "He told me the truth.", "tell + người nghe, không có 'to'."),
        ],
    },
    {
        "slug": "g33-reported-questions",
        "title": "Reported questions and commands: asked if, told me to",
        "titleVi": "Tường thuật câu hỏi và câu mệnh lệnh: asked if, told me to",
        "summaryVi": "Câu hỏi tường thuật dùng TRẬT TỰ CÂU KỂ (chủ ngữ trước động từ), không có do/does/did và không có dấu hỏi: "
                     "\"Where do you live?\" → She asked me where I lived. "
                     "Câu hỏi Yes/No dùng if hoặc whether: \"Are you ready?\" → He asked if I was ready. "
                     "Câu mệnh lệnh, yêu cầu dùng tell / ask + người + to V; phủ định là not to V: "
                     "\"Don't be late.\" → She told me not to be late. Thì vẫn lùi như câu kể. "
                     "Câu hỏi gián tiếp lịch sự cũng theo trật tự này: Could you tell me where the station is?",
        "formula": "Wh-:     S + asked (O) + wh- + S + V (lùi thì)\n"
                   "→ \"What time does it start?\" → He asked what time it started.\n"
                   "Yes/No:  S + asked (O) + if / whether + S + V\n"
                   "→ \"Can you help?\" → She asked if I could help.\n\n"
                   "Mệnh lệnh: S + told / asked + O + (not) to + V\n"
                   "→ \"Please wait here.\" → The nurse asked me to wait there.\n"
                   "→ \"Don't touch it.\" → He told us not to touch it.",
        "examples": [
            ex("The interviewer asked me why I wanted the job.", "Người phỏng vấn hỏi tôi vì sao tôi muốn công việc này."),
            ex("She asked if I had ever worked abroad.", "Cô ấy hỏi tôi đã từng làm việc ở nước ngoài chưa."),
            ex("My boss told me to finish the report by Friday.", "Sếp bảo tôi hoàn thành báo cáo trước thứ Sáu."),
            ex("The doctor told him not to drink coffee for a week.", "Bác sĩ dặn anh ấy không uống cà phê trong một tuần."),
            ex("Could you tell me where the nearest pharmacy is?", "Bạn có thể cho tôi biết hiệu thuốc gần nhất ở đâu không?"),
        ],
        "commonMistakes": [
            mistake("She asked me where did I live.", "She asked me where I lived.", "Câu hỏi tường thuật không dùng did, chủ ngữ đứng trước động từ."),
            mistake("He asked me was I hungry.", "He asked me if I was hungry.", "Câu hỏi Yes/No tường thuật dùng if / whether."),
            mistake("She told me don't park here.", "She told me not to park here.", "Mệnh lệnh phủ định: told + O + not to V."),
            mistake("The teacher said us to sit down.", "The teacher told us to sit down.", "Mệnh lệnh dùng tell / ask + người + to V."),
            mistake("Can you tell me where is the bank?", "Can you tell me where the bank is?", "Câu hỏi gián tiếp: where the bank is."),
        ],
    },
    {
        "slug": "g34-non-defining-relatives",
        "title": "Non-defining relative clauses and whose",
        "titleVi": "Mệnh đề quan hệ không xác định và whose",
        "summaryVi": "Mệnh đề quan hệ không xác định thêm thông tin PHỤ về một người / vật đã rõ là ai, cái gì; bỏ đi câu vẫn đủ nghĩa. "
                     "Nó nằm giữa hai dấu phẩy (khi nói thì có ngắt nhẹ): My sister, who lives in Hue, is a nurse. "
                     "Dùng who (người), which (vật, hoặc cả mệnh đề trước đó), where (nơi chốn), whose (của ai/của cái gì). "
                     "Không dùng 'that' và không được bỏ đại từ quan hệ trong loại mệnh đề này. "
                     "'which' có thể thay cho cả ý trước: He passed the exam, which surprised everyone.",
        "formula": "N, who + V…, …      → Mr Nam, who teaches us history, is retiring.\n"
                   "N, which + V…, …    → My laptop, which I bought last year, is broken.\n"
                   "N, where + S + V…   → Hoi An, where I grew up, is very beautiful.\n"
                   "N, whose + N + V…   → Lan, whose father is a doctor, wants to study medicine.\n"
                   "…, which + V        → The bus was late, which made me miss the meeting.\n\n"
                   "Không dùng that · không bỏ who/which · luôn có dấu phẩy",
        "examples": [
            ex("My grandmother, who is ninety, still walks every morning.", "Bà tôi, năm nay chín mươi tuổi, vẫn đi bộ mỗi sáng."),
            ex("The film, which was made in Korea, won three awards.", "Bộ phim, được làm ở Hàn Quốc, đã giành ba giải thưởng."),
            ex("We visited Da Lat, where my parents met.", "Chúng tôi đến thăm Đà Lạt, nơi bố mẹ tôi gặp nhau."),
            ex("I called Minh, whose brother works at the bank.", "Tôi gọi cho Minh, người có anh trai làm ở ngân hàng."),
            ex("The train was canceled, which meant we had to take a taxi.", "Chuyến tàu bị hủy, nên chúng tôi phải đi taxi."),
        ],
        "commonMistakes": [
            mistake("My father, that is a teacher, loves books.", "My father, who is a teacher, loves books.",
                    "Mệnh đề có dấu phẩy không dùng that."),
            mistake("Hanoi, I live, is very busy.", "Hanoi, where I live, is very busy.", "Không được bỏ đại từ quan hệ (where)."),
            mistake("Lan, who her mother is a nurse, is kind.", "Lan, whose mother is a nurse, is kind.", "'của cô ấy' trong mệnh đề quan hệ là whose."),
            mistake("He was late again, what annoyed the boss.", "He was late again, which annoyed the boss.",
                    "Thay cho cả ý trước dùng which, không dùng what."),
            mistake("The hotel which we stayed was cheap.", "The hotel where we stayed was cheap.",
                    "Nơi chốn + mệnh đề có chủ ngữ riêng dùng where (hoặc which … at)."),
        ],
    },
    {
        "slug": "g35-phrasal-verbs",
        "title": "Phrasal verbs: separable and inseparable",
        "titleVi": "Cụm động từ: loại tách được và không tách được",
        "summaryVi": "Cụm động từ = động từ + tiểu từ (up, off, out, on, after…), nghĩa thường khác hẳn động từ gốc. "
                     "Có ba loại: (1) không có tân ngữ: wake up, break down, give up; "
                     "(2) TÁCH ĐƯỢC: tân ngữ đứng giữa hoặc sau (turn the TV off / turn off the TV), nhưng nếu tân ngữ là đại từ "
                     "(it, them, him) thì BẮT BUỘC đứng giữa: turn it off (không nói turn off it); "
                     "(3) KHÔNG TÁCH ĐƯỢC: tân ngữ luôn đứng sau: look after the kids, look after them, get over it, deal with it. "
                     "Từ điển ghi 'sth' giữa hai từ (turn sth off) là loại tách được.",
        "formula": "Không tân ngữ:  S + V + particle            → The car broke down.\n"
                   "Tách được:      V + O + particle             → Pick your bag up. / Pick up your bag.\n"
                   "                V + đại từ + particle        → Pick it up.  (KHÔNG: pick up it)\n"
                   "Không tách:     V + particle + O / đại từ    → I'll look after them.\n\n"
                   "Tách được hay gặp: turn on/off, put on, take off, pick up, fill in, give back, throw away, look up\n"
                   "Không tách: look after, look for, get over, deal with, come across, run into, get on (a bus)",
        "examples": [
            ex("It's cold in here. Could you turn the air conditioning off?", "Trong này lạnh quá. Bạn tắt điều hòa giúp được không?"),
            ex("I don't know this word. I'll look it up.", "Tôi không biết từ này. Để tôi tra."),
            ex("Who looks after your children when you're at work?", "Ai trông con khi bạn đi làm?"),
            ex("Please fill in this form and give it back to me.", "Vui lòng điền mẫu đơn này rồi đưa lại cho tôi."),
            ex("It took her months to get over the illness.", "Cô ấy mất nhiều tháng mới khỏi bệnh."),
        ],
        "commonMistakes": [
            mistake("This is your coat. Put on it.", "This is your coat. Put it on.", "Đại từ (it) phải đứng giữa cụm tách được."),
            mistake("Can you look the kids after tonight?", "Can you look after the kids tonight?", "look after không tách được."),
            mistake("I threw away them yesterday.", "I threw them away yesterday.", "Đại từ đứng giữa: threw them away."),
            mistake("My car broke down it on the highway.", "My car broke down on the highway.", "break down không có tân ngữ."),
            mistake("I'm looking forward to see you.", "I'm looking forward to seeing you.", "look forward to + V-ing (to ở đây là giới từ)."),
        ],
    },
    {
        "slug": "g36-third-conditional",
        "title": "Third conditional and should have",
        "titleVi": "Câu điều kiện loại 3 và should have",
        "summaryVi": "Câu điều kiện loại 3 nói về QUÁ KHỨ không có thật: tưởng tượng một việc đã xảy ra khác đi và kết quả khác đi. "
                     "If I had known about the traffic, I would have left earlier (thực tế tôi không biết, và tôi đã đi muộn). "
                     "Hay dùng để nói về tiếc nuối, rút kinh nghiệm. "
                     "'should have + V3' = lẽ ra nên làm (nhưng đã không làm); 'shouldn't have + V3' = lẽ ra không nên làm (nhưng đã làm). "
                     "Khi nói, would have / should have rút gọn thành would've /ˈwʊdəv/, should've /ˈʃʊdəv/.",
        "formula": "If + S + had + V3, S + would / could / might + have + V3\n"
                   "→ If we had booked earlier, we would have gotten a cheaper flight.\n"
                   "S + would have + V3 + if + S + had + V3\n"
                   "→ I wouldn't have missed the bus if I hadn't overslept.\n\n"
                   "Tiếc nuối / phê bình: S + should (not) have + V3\n"
                   "→ I should have saved more money. · You shouldn't have shouted at him.",
        "examples": [
            ex("If I had checked the website, I wouldn't have paid so much.", "Nếu tôi kiểm tra trang web thì đã không phải trả nhiều như vậy."),
            ex("We would have arrived on time if the train hadn't been late.", "Chúng tôi đã đến đúng giờ nếu tàu không bị trễ."),
            ex("If she hadn't helped me, I couldn't have finished the project.", "Nếu cô ấy không giúp, tôi đã không thể hoàn thành dự án."),
            ex("I should have read the contract more carefully.", "Lẽ ra tôi nên đọc hợp đồng kỹ hơn."),
            ex("You shouldn't have clicked on that link. It was a scam.", "Lẽ ra bạn không nên nhấp vào đường link đó. Đó là lừa đảo."),
        ],
        "commonMistakes": [
            mistake("If I knew about the party, I would have come.", "If I had known about the party, I would have come.",
                    "Quá khứ không có thật: mệnh đề if dùng had + V3."),
            mistake("If I had left earlier, I would catch the train.", "If I had left earlier, I would have caught the train.",
                    "Mệnh đề chính của loại 3: would have + V3."),
            mistake("If he would have asked, I would have helped.", "If he had asked, I would have helped.", "Không dùng would trong mệnh đề if."),
            mistake("I should studied harder.", "I should have studied harder.", "Tiếc nuối về quá khứ: should have + V3."),
            mistake("You should have came to the meeting.", "You should have come to the meeting.", "Sau have dùng V3: come."),
        ],
    },
    {
        "slug": "g37-wish",
        "title": "Wish and if only: present and past",
        "titleVi": "Wish và if only: ước ở hiện tại và quá khứ",
        "summaryVi": "'wish' / 'if only' diễn tả mong muốn điều gì đó khác với thực tế. "
                     "Ước cho HIỆN TẠI: wish + quá khứ đơn (be → were): I wish I had more free time (thực tế không có). "
                     "Ước cho QUÁ KHỨ (tiếc nuối): wish + had + V3: I wish I had studied harder (thực tế đã không học chăm). "
                     "Muốn người khác / tình huống thay đổi (thường là phàn nàn): wish + would + V: I wish he would stop talking. "
                     "'If only' giống wish nhưng cảm xúc mạnh hơn: If only I hadn't said that!",
        "formula": "Hiện tại: S + wish + S + V2 / were      → I wish I lived near the sea.\n"
                   "                                         → I wish it weren't so hot.\n"
                   "Quá khứ:  S + wish + S + had + V3       → She wishes she had taken the job.\n"
                   "Phàn nàn: S + wish + S + would + V      → I wish the neighbors would be quieter.\n"
                   "If only + (giống wish)                  → If only I had more money!\n\n"
                   "Khả năng: wish + could + V              → I wish I could speak Japanese.",
        "examples": [
            ex("I wish I could speak English as fluently as my teacher.", "Ước gì tôi nói tiếng Anh trôi chảy như cô giáo."),
            ex("She wishes she lived closer to her parents.", "Cô ấy ước được sống gần bố mẹ hơn."),
            ex("I wish I hadn't eaten so much at dinner.", "Ước gì tối qua tôi đã không ăn nhiều như vậy."),
            ex("If only we had bought the house five years ago!", "Giá mà chúng tôi mua căn nhà đó từ năm năm trước!"),
            ex("I wish my brother would help more with the housework.", "Tôi ước anh trai mình chịu giúp việc nhà nhiều hơn."),
        ],
        "commonMistakes": [
            mistake("I wish I have a bigger flat.", "I wish I had a bigger flat.", "Ước cho hiện tại dùng quá khứ đơn."),
            mistake("I wish I didn't go to that party last night.", "I wish I hadn't gone to that party last night.",
                    "Tiếc nuối về quá khứ dùng had + V3."),
            mistake("I wish I would be taller.", "I wish I were taller.", "Không dùng wish + would cho chính mình; dùng were."),
            mistake("I wish I can drive.", "I wish I could drive.", "Ước về khả năng dùng could."),
            mistake("If only I knew the answer yesterday.", "If only I had known the answer yesterday.",
                    "Có 'yesterday' (quá khứ) thì dùng had + V3."),
        ],
    },
    {
        "slug": "g38-used-to-be-used-to",
        "title": "Used to, be used to and get used to",
        "titleVi": "Used to, be used to và get used to",
        "summaryVi": "Ba cấu trúc rất dễ nhầm: "
                     "(1) used to + V: thói quen / trạng thái trong quá khứ, nay không còn (A2): I used to smoke. "
                     "(2) be used to + V-ing / danh từ: ĐÃ QUEN với việc gì: I'm used to getting up early (dậy sớm không còn khó với tôi). "
                     "(3) get used to + V-ing / danh từ: DẦN QUEN, quá trình làm quen: I'm getting used to driving on the right. "
                     "Ở (2) và (3), 'to' là giới từ nên sau nó là V-ing hoặc danh từ, không phải động từ nguyên mẫu. "
                     "be / get chia theo thì: I wasn't used to…, You'll get used to it.",
        "formula": "Thói quen cũ:  S + used to + V                → We used to live in the countryside.\n"
                   "Đã quen:       S + be used to + V-ing / N      → She's used to working at night.\n"
                   "Dần quen:      S + get used to + V-ing / N     → It took me a month to get used to the cold.\n\n"
                   "Phủ định: didn't use to + V · isn't used to + V-ing · can't get used to + V-ing\n"
                   "→ You'll soon get used to it.",
        "examples": [
            ex("I used to take the bus, but now I cycle to work.", "Trước đây tôi đi xe buýt, nhưng giờ tôi đạp xe đi làm."),
            ex("Nurses are used to working long hours.", "Y tá đã quen với việc làm việc nhiều giờ."),
            ex("I'm not used to eating spicy food for breakfast.", "Tôi không quen ăn đồ cay vào bữa sáng."),
            ex("It took me months to get used to the weather in London.", "Tôi mất mấy tháng mới quen với thời tiết ở London."),
            ex("Don't worry about the new software. You'll soon get used to it.", "Đừng lo về phần mềm mới. Bạn sẽ sớm quen thôi."),
        ],
        "commonMistakes": [
            mistake("I'm used to get up at six.", "I'm used to getting up at six.", "be used to + V-ing."),
            mistake("I used to working at night.", "I'm used to working at night.", "Nói 'đã quen' cần be: I'm used to."),
            mistake("I am used to play tennis when I was young.", "I used to play tennis when I was young.",
                    "Thói quen cũ không còn nữa: used to + V, không có be."),
            mistake("You will get use to it.", "You will get used to it.", "Viết 'used' có -d: get used to."),
            mistake("She can't get used to live alone.", "She can't get used to living alone.", "get used to + V-ing."),
        ],
    },
    {
        "slug": "g39-linking-contrast",
        "title": "Linking for argument and contrast",
        "titleVi": "Từ nối để lập luận và diễn tả sự đối lập",
        "summaryVi": "Bài nói và bài viết B1 (và IELTS) cần nối ý rõ ràng. Mỗi từ nối có VỊ TRÍ và CẤU TRÚC riêng: "
                     "although / even though + mệnh đề (Although it was late, …); despite / in spite of + danh từ hoặc V-ing (Despite the rain, …); "
                     "however / on the other hand đứng đầu câu mới, sau nó có dấu phẩy; whereas / while nối hai mệnh đề đối lập trong một câu. "
                     "Thêm ý: in addition, moreover, what's more. Kết quả: as a result, therefore, so. "
                     "Đừng dùng 'although … but' trong cùng một câu như tiếng Việt 'tuy … nhưng'.",
        "formula": "Although / Even though + S + V, S + V      → Although he was ill, he went to work.\n"
                   "Despite / In spite of + N / V-ing, S + V   → Despite feeling ill, he went to work.\n"
                   "S + V. However, S + V.                      → The flat is small. However, it's very cheap.\n"
                   "S + V, whereas / while + S + V              → I like tea, whereas my wife prefers coffee.\n"
                   "On the one hand, … On the other hand, …\n"
                   "In addition, … / Moreover, … · As a result, … / Therefore, …",
        "examples": [
            ex("Although the hotel was expensive, the service was terrible.", "Mặc dù khách sạn đắt, dịch vụ lại rất tệ."),
            ex("Despite living in the city for years, he still gets lost.", "Dù sống ở thành phố nhiều năm, anh ấy vẫn bị lạc."),
            ex("Online courses are cheap. However, they need a lot of self-discipline.", "Khóa học trực tuyến rẻ. Tuy nhiên, chúng đòi hỏi tính tự giác cao."),
            ex("Cities offer more jobs, whereas the countryside is more peaceful.", "Thành phố có nhiều việc làm hơn, trong khi nông thôn yên bình hơn."),
            ex("Many roads were flooded. As a result, schools closed for two days.", "Nhiều tuyến đường bị ngập. Vì vậy, trường học đóng cửa hai ngày."),
        ],
        "commonMistakes": [
            mistake("Although it was raining, but we went out.", "Although it was raining, we went out.",
                    "Không dùng although và but trong cùng một câu."),
            mistake("Despite it was cold, we went swimming.", "Despite the cold, we went swimming.",
                    "despite + danh từ / V-ing, không + mệnh đề."),
            mistake("In spite of he is rich, he is unhappy.", "Although he is rich, he is unhappy.", "Muốn dùng mệnh đề thì chọn although."),
            mistake("The phone is cheap, however it is slow.", "The phone is cheap. However, it is slow.",
                    "however thường bắt đầu câu mới và có dấu phẩy sau nó."),
            mistake("On the other hand, I think cities are better.", "In my opinion, cities are better.",
                    "on the other hand chỉ dùng để đưa ra mặt đối lập, không dùng để nêu ý kiến."),
        ],
    },
]


def check(points):
    """Slugs are G25-G39 and every example / corrected sentence fits the B1 limit."""
    problems = []
    slugs = set()
    for point in points:
        if point["slug"] in slugs:
            problems.append(f"duplicate slug {point['slug']}")
        slugs.add(point["slug"])
        if not re.match(r"^g(2[5-9]|3[0-9])-[a-z0-9-]+$", point["slug"]):
            problems.append(f"slug outside G25-G39: {point['slug']}")
        if len(point["examples"]) != 5 or not 4 <= len(point["commonMistakes"]) <= 6:
            problems.append(f"{point['slug']}: need 5 examples and 4-6 mistakes")
        for sentence in [e["en"] for e in point["examples"]] + [m["right"] for m in point["commonMistakes"]]:
            if len(sentence.split()) > MAX_WORDS:
                problems.append(f"{point['slug']}: longer than {MAX_WORDS} words: {sentence}")
    expected = [f"g{n}" for n in range(25, 40)]
    if [p["slug"].split("-")[0] for p in points] != expected:
        problems.append("points must be G25-G39 in order")
    return problems


problems = check(points)
if problems:
    raise SystemExit("\n".join(problems))

for index, point in enumerate(points, start=1):
    point["cefrLevel"] = "B1"
    point["orderIndex"] = 24 + index  # after A1's G1-G14 and A2's G15-G24

if __name__ == "__main__":
    bundle = {"version": 1, "courseSlug": "foundation-english", "cefrLevel": "B1", "grammarPoints": points, "topics": []}
    with open("b1-grammar.json", "w", encoding="utf-8") as fh:
        json.dump(bundle, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(f"grammar points={len(points)}")
