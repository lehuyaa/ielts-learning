"""Authoring source for A2 Week 6 · Rules, Health and Services (Task D23).

Grammar: G20 have to / don't have to / mustn't + might / could (possibility)
· spiral review of A1 G7 (can, must, should) and G21. Sounds: can / can't in
fast speech · silent letters · /ʃ/–/tʃ/. Helpers: content/a1/lesson_kit.py.

Usage (from content/a2):
    python3 build_week6.py [--vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json]
Outputs: week-6.json, audio_manifest_week-6.tsv
"""
import os
import sys

sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: E402,F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week  # noqa: E402

start_week(
    6,
    dialogue_voices={"l1": "FM", "l2": "MF", "l3": "MF", "l4": "FM", "l5": "MF",
                     "l6": "MF", "l7": "MF", "l8": "FF", "l9": "MF"},
    reading_genres={"l1": "RULES", "l2": "AD", "l3": "MESSAGE", "l4": "NOTICE", "l5": "NOTICE",
                    "l6": "RULES", "l7": "RULES", "l8": "EMAIL", "l9": "RULES"},
    level="A2",
)

G7 = "grammar:g7-can-must-should"
G20 = "grammar:g20-obligation-possibility"
G21 = "grammar:g21-verb-ing-to"
CANT = "sound:can-cant"
SILENT = "sound:silent"
STRESS = "stress"
LESSON_MINUTES = 75
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


def can_or_cant(key, sentence, can, explanation):
    """Can or can't? In fast speech the /t/ of can't is often silent; listen to the vowel and the stress."""
    return mc("Bạn nghe 'can' hay 'can't'?", ["can", "can't"], 0 if can else 1, explanation, CANT,
              audio_url=audio(f"{key}-cant", sentence))


def a2_lesson(slug, title, description, activities):
    return {"slug": slug, "title": title, "description": description,
            "estimatedMinutes": LESSON_MINUTES, "activities": activities}


# L1 Workplace rules --------------------------------------------------------------------------------------
k = lesson("l1")
lessons.append(a2_lesson(
    "a2-w6-l1-workplace-rules", "Workplace rules",
    "Nghe phòng nhân sự giải thích nội quy: việc phải làm, không cần làm, bị cấm; xin về sớm. Ngữ pháp: have to / don't have to / mustn't.",
    [
        pronunciation("can /kən/ hay can't /kænt/?", "Trong câu khẳng định, can đọc yếu /kən/ và không nhấn: I can come → /aɪ kən ˈkʌm/. "
                      "can't đọc mạnh /kænt/, nguyên âm dài hơn, /t/ thường gần như mất: I can't come → /aɪ ˈkæn(t) ˈkʌm/. Nghe nguyên âm và trọng âm.", ["æ", "ə"], [
            can_or_cant(k + "1", "You can park in the basement.", True, "/kən/ ngắn, không nhấn → can."),
            can_or_cant(k + "2", "You can't park in front of the gate.", False, "/kænt/ nhấn mạnh, nguyên âm /æ/ → can't."),
            can_or_cant(k + "3", "Visitors can't use this lift.", False, "can't nhấn mạnh."),
            can_or_cant(k + "4", "We can wear jeans on Fridays.", True, "can yếu /kən/."),
        ]),
        vocabulary("Nội quy công ty", ["a2-dress-code", "a2-uniform", "a2-day-off", "a2-sick-leave", "a2-annual-leave", "a2-allow",
                                       "a2-permission", "a2-compulsory", "a2-against-the-rules", "a2-mustn-t", "a2-don-t-have-to", "a2-necessary"], [
            mc("\"Training is compulsory\" nghĩa là gì?", ["Khóa huấn luyện là bắt buộc.", "Khóa huấn luyện miễn phí.", "Khóa huấn luyện tùy chọn."], 0, "compulsory = bắt buộc.", "vocab:rules"),
            mc("\"Sick leave\" là gì?", ["nghỉ ốm", "nghỉ phép năm", "nghỉ việc"], 0, "sick leave = nghỉ vì ốm.", "vocab:rules"),
            mc("\"Is it allowed?\" nghĩa là gì?", ["Có được phép không?", "Có cần không?", "Có đắt không?"], 0, "allow = cho phép.", "vocab:rules"),
            mc("\"Dress code\" là gì?", ["quy định trang phục", "mã cửa", "đồng phục học sinh"], 0, "dress code = quy định ăn mặc.", "vocab:rules"),
        ]),
        grammar("have to, don't have to, mustn't",
                "have to / has to = phải (quy định). don't have to = không cần (làm cũng được). mustn't = không được phép (cấm). "
                "Người Việt hay nhầm don't have to với mustn't! Hỏi: Do I have to…? Quá khứ: had to. Ôn A1: You should… (nên).",
                "g20-obligation-possibility", [
            fill("All staff ___ ___ wear a badge in the building. (phải)", ["have to"], "have to = phải.", G20),
            fill("You ___ ___ ___ wear a suit on Fridays. It's casual day. (không cần)", ["don't have to"], "don't have to = không cần.", G20),
            mc("You ___ smoke inside the building. It's against the rules.", ["mustn't", "don't have to", "have to"], 0, "Cấm → mustn't.", G20),
            mc("___ I have to sign in every morning?", ["Do", "Have", "Must"], 0, "Câu hỏi: Do I have to…?", G20),
            error_correction("She have to work on Saturday this week.", 1, ["has"], "She → has to.", G20),
            mc("You look tired. You ___ take a day off.", ["should", "mustn't", "don't have to"], 0, "Ôn A1: lời khuyên → should.", G7),
            translate("Bạn không cần đến trước 8 giờ.", ["You don't have to come before eight.", "You don't have to arrive before 8 o'clock.", "You don't have to come before 8."], "don't have to = không cần.", G20),
        ]),
        listening(k, "Nhân sự giải thích nội quy", [
            ("A", "Welcome to the company. Let me explain a few rules before you start."),
            ("B", "Thank you. Do I have to wear a uniform?"),
            ("A", "No, you don't have to wear a uniform, but there's a dress code: smart clothes, no shorts. On Fridays you can wear jeans."),
            ("B", "OK. What time do I have to arrive?"),
            ("A", "We start at eight thirty. You don't have to sign in on paper. Your badge does it automatically."),
            ("B", "That's easy. Is there anything I mustn't do?"),
            ("A", "Yes, two important things. You mustn't share your password with anyone, and you mustn't eat at your desk."),
            ("B", "Understood. Can I ask about leave? I have a family wedding on Friday afternoon. Is it OK if I leave early?"),
            ("A", "In your first month, you have to ask your manager for permission. Usually it's fine if you tell her a week before."),
            ("B", "The wedding is in four days. I didn't know about this rule."),
            ("A", "Then send her an email today and explain. She might say yes if you finish your tasks first."),
            ("B", "I will. And what about the safety training?"),
            ("A", "That's compulsory. Everyone has to do it in the first week. It's on Thursday morning."),
            ("B", "OK. Thanks for explaining everything."),
        ], [
            true_false("Staff have to wear a uniform.", False, "\"you don't have to wear a uniform\"", "listening"),
            mc("Vào thứ Sáu có thể mặc gì?", ["jeans", "shorts", "a uniform"], 0, "\"On Fridays you can wear jeans.\"", "listening"),
            mc("Hai việc bị cấm là gì?", ["sharing your password and eating at your desk", "wearing jeans and arriving late", "using the phone and the lift"], 0, "Theo hội thoại.", "listening"),
            mc("Anh ấy cần làm gì để về sớm thứ Sáu?", ["email his manager today", "ask HR", "nothing"], 0, "\"send her an email today\"", "listening"),
            mc("Suy luận: quản lý có chắc chắn đồng ý không?", ["Not sure; she might agree.", "Yes, definitely.", "No, never."], 0, "Suy luận: \"She might say yes…\"", "listening"),
            mc("Khóa huấn luyện an toàn vào khi nào?", ["Thursday morning", "Friday afternoon", "Monday morning"], 0, "\"It's on Thursday morning.\"", "listening"),
        ]),
        reading("Nội quy nhân viên", "Staff rules — please read carefully. Working hours: 8:30 a.m. to 5:30 p.m. You don't have to sign in; your badge records "
                "the time. If you are going to be late, you have to message your team leader before 8:30. Dress code: smart casual. You don't have to "
                "wear a suit, but you mustn't wear shorts or sandals. Jeans are allowed on Fridays. Security: you mustn't share your password or "
                "leave your laptop unlocked. Visitors have to sign in at reception and wear a visitor badge. Leave: you get 12 days of annual leave "
                "a year. In your first three months, you have to ask your manager before you book any leave. For sick leave of more than two days, "
                "you have to bring a doctor's note. Safety: fire training is compulsory for all new staff. In a fire, you mustn't use the lifts. "
                "Questions? Ask HR on extension 201.", [
            mc("Nếu đi muộn phải làm gì?", ["message your team leader before 8:30", "sign in on paper", "call HR"], 0, "Theo nội quy.", "reading"),
            true_false("Staff have to wear a suit.", False, "\"You don't have to wear a suit\"", "reading"),
            numbers(k + "2", "You get twelve days of annual leave a year.", "Mỗi năm có bao nhiêu ngày phép?", "NUMBER", ["12"], "12 days."),
            mc("Nghỉ ốm trên hai ngày cần gì?", ["a doctor's note", "permission from HR", "nothing"], 0, "Theo nội quy.", "reading"),
            mc("Khi có cháy, điều gì bị cấm?", ["using the lifts", "using the stairs", "calling reception"], 0, "\"you mustn't use the lifts\"", "reading"),
        ]),
        speaking(["Do I have to wear a uniform?", "You don't have to sign in. Your badge does it.", "You mustn't share your password."]),
    ]))

# L2 Joining a gym ----------------------------------------------------------------------------------------
k = lesson("l2")
lessons.append(a2_lesson(
    "a2-w6-l2-joining-a-gym", "Joining a gym",
    "Đăng ký phòng gym: giá, hợp đồng, giờ mở cửa, nội quy; tìm gói phù hợp khi làm về muộn. Ngữ pháp: have to / don't have to + might.",
    [
        pronunciation("Âm câm (silent letters)", "Nhiều chữ viết ra nhưng không đọc: muscle /ˈmʌsəl/ (c câm), gym /dʒɪm/, half /hæf/ (l câm), "
                      "climb /klaɪm/ (b câm), listen /ˈlɪsən/ (t câm), weight /weɪt/ (gh câm).", [], [
            ipa_to_word("/ˈmʌsəl/", ["muscle", "mussel", "muzzle"], 0, "muscle: c câm.", SILENT),
            ipa_to_word("/hæf/", ["half", "have", "laugh"], 0, "half: l câm.", SILENT),
            mc("Chữ nào câm trong 'climb'?", ["b", "c", "l"], 0, "climb /klaɪm/: b câm.", SILENT),
            mc("Chữ nào câm trong 'listen'?", ["t", "s", "n"], 0, "listen /ˈlɪsən/: t câm.", SILENT),
            word_to_ipa(k + "1", "weight", ["/weɪt/", "/weɪɡt/", "/waɪt/"], 0, "weight: gh câm.", SILENT),
        ]),
        vocabulary("Phòng gym", ["a2-membership", "a2-personal-trainer", "a2-work-out", "a2-fit", "a2-muscle", "a2-stretch",
                                 "a2-yoga", "a2-get-in-shape", "a2-lose-weight", "a2-contract", "a2-fee", "a2-might"], [
            mc("\"Monthly membership\" là gì?", ["thẻ hội viên theo tháng", "phí một buổi", "huấn luyện viên"], 0, "membership = tư cách hội viên.", "vocab:gym"),
            mc("\"Work out\" nghĩa là gì?", ["tập luyện", "đi làm", "tìm ra"], 0, "work out = tập thể dục.", "vocab:gym"),
            mc("\"Stretch before you run\" nghĩa là gì?", ["Giãn cơ trước khi chạy.", "Chạy nhanh lên.", "Uống nước trước khi chạy."], 0, "stretch = giãn cơ.", "vocab:gym"),
            mc("\"Get in shape\" nghĩa là gì?", ["lấy lại vóc dáng", "mua quần áo", "thay đổi kiểu tóc"], 0, "get in shape = khỏe, cân đối.", "vocab:gym"),
        ]),
        grammar("Phải ký hợp đồng không? Có thể đến lúc mấy giờ?",
                "Hỏi quy định: Do I have to sign a contract? You don't have to pay a joining fee this month. You mustn't use the pool without a cap. "
                "Nói khả năng chưa chắc: I might come at six. It could be busy in the evening. might / could + V nguyên mẫu.",
                "g20-obligation-possibility", [
            fill("Do I ___ ___ sign a contract? (phải)", ["have to"], "Do I have to…?", G20),
            fill("I ___ come in the morning. I'm not sure yet. (có thể)", ["might", "could"], "might/could = có thể (không chắc).", G20),
            mc("You ___ bring your own towel. We give you one.", ["don't have to", "mustn't", "have to"], 0, "Không cần → don't have to.", G20),
            mc("You ___ use the pool without a swimming cap.", ["mustn't", "don't have to", "might"], 0, "Cấm → mustn't.", G20),
            error_correction("It might rains this evening.", 2, ["rain"], "might + V nguyên mẫu: rain.", G20),
            reorder("You don't have to pay a joining fee.", "don't have to + V.", G20),
            translate("Tối nay phòng gym có thể đông.", ["The gym might be busy tonight.", "The gym could be crowded tonight.", "The gym might be crowded this evening."], "might + be.", G20),
        ]),
        listening(k, "Ở quầy lễ tân phòng gym", [
            ("A", "Hi! Are you interested in joining?"),
            ("B", "Yes. How much is the membership?"),
            ("A", "It's five hundred thousand a month, or four and a half million for a year."),
            ("B", "Do I have to sign a contract?"),
            ("A", "For the monthly plan, you don't have to. You can stop at any time."),
            ("B", "Good. What time do you close? I usually work until seven."),
            ("A", "We close at nine on weekdays."),
            ("B", "Hmm. I might only get here at eight. One hour isn't enough."),
            ("A", "You could come early in the morning. We open at five thirty."),
            ("B", "Five thirty? That's early! But I might try it. Is it busy?"),
            ("A", "Mornings are quiet. Evenings can be very crowded."),
            ("B", "Are there any rules I should know?"),
            ("A", "You have to bring a towel, and you mustn't use the pool without a swimming cap."),
            ("B", "OK. Is there a personal trainer?"),
            ("A", "Yes, but you have to pay extra. The first session is free."),
            ("B", "Great. I'll take the monthly plan and try the morning first."),
        ], [
            numbers(k + "1", "It's five hundred thousand a month.", "Phí tháng là bao nhiêu?", "NUMBER", ["500000", "500,000"], "500,000."),
            true_false("He has to sign a contract for the monthly plan.", False, "\"you don't have to\"", "listening"),
            mc("Phòng gym đóng cửa lúc mấy giờ ngày thường?", ["nine", "seven", "eight"], 0, "\"We close at nine on weekdays.\"", "listening"),
            mc("Quy tắc về hồ bơi là gì?", ["You must wear a swimming cap.", "You can't swim in the evening.", "You have to pay extra."], 0, "\"mustn't use the pool without a swimming cap\"", "listening"),
            mc("Suy luận: vì sao anh ấy thử đến buổi sáng?", ["He finishes work late, and mornings are quiet.", "The gym is cheaper in the morning.", "The trainer only works in the morning."], 0, "Suy luận từ hội thoại.", "listening"),
            numbers(k + "2", "We open at five thirty.", "Phòng gym mở cửa lúc mấy giờ?", "TIME", ["5:30", "05:30"], "five thirty."),
        ]),
        reading("Quảng cáo phòng gym", "FitLife Gym — new branch in Ba Dinh! Get in shape this year. Opening hours: Monday to Friday 5:30 a.m. to 9 p.m., "
                "weekends 7 a.m. to 6 p.m. Membership: 500,000 dong a month — you don't have to sign a long contract, and you can stop at any time. "
                "Yearly plan: 4,500,000 dong (save 1.5 million). Joining fee: free in June! What's included: all machines, a 25-metre pool, yoga and "
                "dance classes, lockers and towels. Personal trainers: the first session is free; after that, 300,000 dong per hour. "
                "Please note: you have to show your membership card at the entrance; you mustn't bring food into the training areas; "
                "children under 14 have to come with an adult. The pool might be closed for cleaning on the first Monday of each month. "
                "Students get 20% off with a valid student card. Free parking for members in the basement.", [
            mc("Cuối tuần phòng gym mở đến mấy giờ?", ["6 p.m.", "9 p.m.", "5:30 p.m."], 0, "\"weekends 7 a.m. to 6 p.m.\"", "reading"),
            numbers(k + "3", "The yearly plan saves one point five million.", "Gói năm tiết kiệm được bao nhiêu triệu?", "NUMBER", ["1.5"], "1.5 million."),
            true_false("Towels are included.", True, "\"lockers and towels\"", "reading"),
            mc("Trẻ dưới 14 tuổi phải làm gì?", ["come with an adult", "pay extra", "take a test"], 0, "Theo quảng cáo.", "reading"),
            mc("Khi nào hồ bơi có thể đóng cửa?", ["the first Monday of each month", "every weekend", "in June"], 0, "Theo quảng cáo.", "reading"),
        ]),
        speaking(["Do I have to sign a contract?", "I might only get here at eight.", "You mustn't use the pool without a cap."]),
    ]))

# L3 Doctor's follow-up -------------------------------------------------------------------------------------
k = lesson("l3")
lessons.append(a2_lesson(
    "a2-w6-l3-doctors-follow-up", "Doctor's follow-up",
    "Tái khám: kể tình trạng, giải thích việc ngưng thuốc vì tác dụng phụ, hỏi phải làm gì tiếp. Ngữ pháp: have to / mustn't; might / could be cho khả năng.",
    [
        pronunciation("/ʃ/ và /tʃ/", "/ʃ/: lưỡi không chạm, hơi đi liên tục (she, shop, wash); /tʃ/: lưỡi chạm rồi bật ra (cheap, check, watch). "
                      "share ≠ chair, wash ≠ watch, sheep ≠ cheap.", ["ʃ", "tʃ"], [
            minimal_pair(k + "1", [("share", "/ʃer/"), ("chair", "/tʃer/")], 1, "chair có /tʃ/: bật lưỡi.", "sound:tʃ"),
            minimal_pair(k + "2", [("wash", "/wɑːʃ/"), ("watch", "/wɑːtʃ/")], 0, "wash có /ʃ/.", "sound:ʃ"),
            minimal_pair(k + "3", [("shoes", "/ʃuːz/"), ("choose", "/tʃuːz/")], 1, "choose có /tʃ/.", "sound:tʃ"),
            ipa_to_word("/ˈmedɪsən/", ["medicine", "machine", "message"], 0, "medicine /ˈmedɪsən/.", STRESS),
        ]),
        vocabulary("Tái khám", ["a2-follow-up-noun", "a2-check-up", "a2-examine", "a2-blood-test", "a2-side-effect", "a2-dose",
                                "a2-recover", "a2-get-better", "a2-serious", "a2-dizzy", "a2-symptom", "a2-prescription"], [
            mc("\"Come back for a follow-up\" nghĩa là gì?", ["Quay lại tái khám.", "Quay lại lấy thuốc.", "Quay lại thanh toán."], 0, "follow-up = tái khám.", "vocab:doctor"),
            mc("\"I feel dizzy\" nghĩa là gì?", ["Tôi thấy chóng mặt.", "Tôi thấy buồn ngủ.", "Tôi thấy đói."], 0, "dizzy = chóng mặt.", "vocab:doctor"),
            mc("\"Dose\" là gì?", ["liều lượng", "đơn thuốc", "tác dụng phụ"], 0, "dose = lượng thuốc mỗi lần.", "vocab:doctor"),
            mc("\"It isn't serious\" nghĩa là gì?", ["Không nghiêm trọng.", "Không nghiêm túc.", "Không chữa được."], 0, "serious = nghiêm trọng.", "vocab:doctor"),
        ]),
        grammar("Phải làm gì? Có thể do đâu?",
                "Lời bác sĩ: You have to finish the medicine. You mustn't drink alcohol with it. You don't have to come back unless it gets worse. "
                "Đoán nguyên nhân: It might be the medicine. It could be stress. Hỏi: Do I have to stop taking it?",
                "g20-obligation-possibility", [
            fill("You ___ ___ take these tablets twice a day. (phải)", ["have to"], "have to.", G20),
            fill("You ___ drink alcohol with this medicine. (cấm)", ["mustn't"], "mustn't.", G20),
            mc("The headache ___ be a side effect.", ["might", "has to", "mustn't"], 0, "Đoán khả năng → might.", G20),
            mc("You ___ come back if you feel better.", ["don't have to", "mustn't", "have to"], 0, "Không cần → don't have to.", G20),
            error_correction("Do I has to stop taking it?", 2, ["have"], "I → have: Do I have to…?", G20),
            reorder("It could be a problem with your blood pressure.", "could + be.", G20),
            translate("Có thể đó là do căng thẳng.", ["It might be stress.", "It could be stress.", "It might be because of stress."], "might / could + be.", G20),
        ]),
        listening(k, "Tái khám với bác sĩ", [
            ("A", "Hello again, Mr Khoa. How are you feeling this week?"),
            ("B", "My cough is much better, but I have to tell you something. I stopped taking the tablets three days ago."),
            ("A", "Oh? Why was that?"),
            ("B", "They made me very dizzy, especially in the morning. I couldn't ride my motorbike."),
            ("A", "I see. Dizziness can be a side effect. Did you take them before or after food?"),
            ("B", "Before breakfast. I didn't eat until lunch."),
            ("A", "That might be the problem. You have to take them after meals."),
            ("B", "Nobody told me that."),
            ("A", "It's on the box, but it's very small. So, your cough is better. Let me listen to your chest."),
            ("B", "Do I have to start the tablets again?"),
            ("A", "Your chest sounds clear, so you don't have to. But you mustn't smoke for at least two weeks."),
            ("B", "I've already stopped. What about exercise?"),
            ("A", "You could start walking, but you mustn't go to the gym yet."),
            ("B", "Do I have to come back?"),
            ("A", "Only if the cough comes back. Then call us."),
        ], [
            mc("Vì sao anh Khoa ngưng thuốc?", ["The tablets made him dizzy.", "His cough was gone.", "They were too expensive."], 0, "\"They made me very dizzy\"", "listening"),
            mc("Anh ấy uống thuốc khi nào?", ["before breakfast", "after meals", "at night"], 0, "\"Before breakfast.\"", "listening"),
            true_false("He has to start the tablets again.", False, "\"you don't have to\"", "listening"),
            mc("Điều gì bị cấm trong hai tuần?", ["smoking", "walking", "eating breakfast"], 0, "\"you mustn't smoke for at least two weeks\"", "listening"),
            mc("Suy luận: nguyên nhân chóng mặt có thể là gì?", ["taking the tablets on an empty stomach", "riding a motorbike", "smoking"], 0, "Suy luận: \"That might be the problem.\"", "listening"),
            numbers(k + "1", "I stopped taking the tablets three days ago.", "Anh ấy ngưng thuốc mấy ngày trước?", "NUMBER", ["3"], "three days."),
        ]),
        reading("Tin nhắn từ phòng khám", "Green Cross Clinic: your follow-up notes. Patient: Mr Tran Khoa. Date: 12 March. Your cough is much better, and "
                "your chest is clear. You don't have to take the antibiotics again. However, please remember: if you take any medicine in the future, "
                "you have to read the instructions carefully. Some tablets might make you dizzy if you take them on an empty stomach. What to do now: "
                "drink plenty of warm water; you mustn't smoke for at least two weeks; you could start walking for 20-30 minutes a day, but you "
                "mustn't do hard exercise until next month. You don't have to come back for another check-up, but you have to call us if the cough "
                "comes back, or if you have a fever or chest pain. Your next health check is due in September. Reply YES to book it now. "
                "Please do not reply to this message with questions about your health; call the clinic instead.", [
            mc("Tình trạng ngực của anh Khoa?", ["clear", "not good", "they didn't check"], 0, "\"your chest is clear\"", "reading"),
            true_false("He has to take the antibiotics again.", False, "\"You don't have to take the antibiotics again.\"", "reading"),
            mc("Anh ấy có thể đi bộ bao lâu mỗi ngày?", ["20-30 minutes", "two hours", "not at all"], 0, "Theo tin nhắn.", "reading"),
            mc("Khi nào phải gọi phòng khám?", ["if the cough comes back or he has a fever", "every week", "before going to the gym"], 0, "Theo tin nhắn.", "reading"),
            mc("Lần khám sức khỏe tiếp theo?", ["September", "next month", "in two weeks"], 0, "\"due in September\"", "reading"),
        ]),
        speaking(["I stopped taking the tablets because they made me dizzy.", "It might be a side effect.", "Do I have to come back?"]),
    ]))

# L4 At the dentist ---------------------------------------------------------------------------------------
k = lesson("l4")
lessons.append(a2_lesson(
    "a2-w6-l4-at-the-dentist", "At the dentist",
    "Đau răng không có lịch hẹn: xin khám trong ngày, kể triệu chứng, hỏi giá trám răng. Ngữ pháp: might / could cho khả năng; have to.",
    [
        pronunciation("can / can't khi xin lịch hẹn", "Can you see me today? → /kən jə/ (yếu). The dentist can't see you until four → /kænt/ (mạnh). "
                      "Nghe kỹ để không hiểu ngược ý!", ["æ", "ə"], [
            can_or_cant(k + "1", "The dentist can see you at four.", True, "can yếu /kən/."),
            can_or_cant(k + "2", "She can't see you this morning.", False, "can't nhấn /kænt/."),
            can_or_cant(k + "3", "You can't eat for two hours.", False, "can't nhấn."),
            stress(k + "1", "appointment", ["ap", "point", "ment"], 1, "ap-POINT-ment: nhấn âm giữa.", STRESS),
        ]),
        vocabulary("Nha sĩ", ["a2-dentist", "a2-toothache", "a2-filling", "a2-gum", "a2-sensitive", "a2-injection",
                              "a2-rinse", "a2-pull-out", "a2-toothpaste", "a2-painkiller", "a2-swollen", "a2-urgent"], [
            mc("\"I need a filling\" nghĩa là gì?", ["Tôi cần trám răng.", "Tôi cần nhổ răng.", "Tôi cần đánh răng."], 0, "filling = trám.", "vocab:dentist"),
            mc("\"My teeth are sensitive to cold\" nghĩa là gì?", ["Răng tôi ê khi gặp lạnh.", "Răng tôi trắng.", "Tôi sợ lạnh."], 0, "sensitive = ê buốt.", "vocab:dentist"),
            mc("\"Rinse your mouth\" nghĩa là gì?", ["súc miệng", "há miệng", "đánh răng"], 0, "rinse = súc.", "vocab:dentist"),
            mc("\"My gum is swollen\" nghĩa là gì?", ["Lợi tôi bị sưng.", "Kẹo cao su bị dính.", "Răng tôi bị gãy."], 0, "gum = lợi; swollen = sưng.", "vocab:dentist"),
        ]),
        grammar("Có thể là gì? Phải làm gì sau đó?",
                "Nha sĩ đoán: It might be a hole in the tooth. It could be your gum. Lời dặn: You have to come back next week. "
                "You mustn't eat for two hours. You don't have to take antibiotics. Nhắc lại: might / could + V nguyên mẫu.",
                "g20-obligation-possibility", [
            fill("It ___ be a small hole. Let me check. (có thể)", ["might", "could"], "might / could.", G20),
            fill("You ___ eat or drink for two hours. (cấm)", ["mustn't"], "mustn't.", G20),
            mc("You ___ come back next Tuesday for the second part.", ["have to", "don't have to", "might"], 0, "Bắt buộc → have to.", G20),
            mc("You ___ take antibiotics. The infection is small.", ["don't have to", "mustn't", "have to"], 0, "Không cần → don't have to.", G20),
            error_correction("It could being an infection.", 2, ["be"], "could + V nguyên mẫu: be.", G20),
            mc("You ___ brush twice a day. (lời khuyên)", ["should", "mustn't", "might"], 0, "Ôn A1: should.", G7),
            translate("Bạn không được uống đồ lạnh hôm nay.", ["You mustn't have cold drinks today.", "You mustn't drink cold drinks today."], "mustn't.", G20),
        ]),
        listening(k, "Gọi phòng khám nha khoa", [
            ("A", "Good morning, Smile Dental. Do you have an appointment?"),
            ("B", "No, I don't. But I have a terrible toothache. It started last night, and I couldn't sleep."),
            ("A", "I'm sorry. Which tooth is it?"),
            ("B", "At the back, on the left. It hurts when I drink something cold."),
            ("A", "It might be a hole in the tooth. The dentist can't see you this morning. She's fully booked."),
            ("B", "Is there any time today? It's really urgent."),
            ("A", "She can see you at four thirty, after her last appointment."),
            ("B", "Four thirty is fine. I'll leave work early. How much is a filling?"),
            ("A", "It could be between three and six hundred thousand. It depends on the size."),
            ("B", "OK. Do I have to bring anything?"),
            ("A", "Just your ID card. And you mustn't eat for an hour before, in case she has to give you an injection."),
            ("B", "What can I do for the pain now?"),
            ("A", "You could take a painkiller and rinse with warm salt water."),
            ("B", "Thank you. See you at four thirty."),
        ], [
            mc("Cơn đau bắt đầu khi nào?", ["last night", "this morning", "a week ago"], 0, "\"It started last night\"", "listening"),
            mc("Răng đau khi nào?", ["when he drinks something cold", "when he eats sweets", "all the time"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "She can see you at four thirty.", "Nha sĩ khám lúc mấy giờ?", "TIME", ["4:30", "16:30"], "four thirty."),
            mc("Trám răng có thể giá bao nhiêu?", ["between 300,000 and 600,000", "exactly 300,000", "one million"], 0, "Theo hội thoại.", "listening"),
            true_false("He can eat just before the appointment.", False, "\"you mustn't eat for an hour before\"", "listening"),
            mc("Suy luận: vì sao không được ăn trước khi khám?", ["He might need an injection.", "The dentist is busy.", "Food is expensive."], 0, "Suy luận: \"in case she has to give you an injection\".", "listening"),
        ]),
        reading("Hướng dẫn sau khi trám răng", "After your filling — please read. Your tooth might feel strange or a little sensitive for a few days. This is "
                "normal. For the next two hours: you mustn't eat or drink hot things, because your mouth is still numb and you could burn yourself. "
                "You can drink cool water. For the next 24 hours: chew on the other side of your mouth, and avoid very hard or sticky food like "
                "nuts or chewing gum. You don't have to change how you brush your teeth, but be gentle around the new filling. "
                "If you feel pain, you could take a normal painkiller. You have to call us if the pain gets worse after three days, if your face "
                "is swollen, or if the filling feels too high when you bite. Remember: you have to come back for a check-up every six months. "
                "If you have any questions, you could also send us a message in our app. Smile Dental, 024 3777 2020.", [
            mc("Trong hai giờ đầu, điều gì bị cấm?", ["hot food and drinks", "cool water", "talking"], 0, "Theo hướng dẫn.", "reading"),
            mc("Vì sao không nên ăn đồ nóng?", ["You could burn yourself because your mouth is numb.", "It damages the filling.", "It's bad for your gums."], 0, "Theo hướng dẫn.", "reading"),
            true_false("You have to change how you brush your teeth.", False, "\"You don't have to change how you brush\"", "reading"),
            mc("Khi nào phải gọi phòng khám?", ["if the pain gets worse after three days", "if the tooth feels a little strange", "every day"], 0, "Theo hướng dẫn.", "reading"),
            numbers(k + "2", "Come back for a check-up every six months.", "Bao lâu khám lại một lần?", "NUMBER", ["6"], "every six months."),
        ]),
        speaking(["I have a terrible toothache. It's really urgent.", "Is there any time today?", "Do I have to bring anything?"]),
    ]))

# L5 Pharmacy advice -------------------------------------------------------------------------------------
k = lesson("l5")
lessons.append(a2_lesson(
    "a2-w6-l5-pharmacy-advice", "Pharmacy advice",
    "Hỏi dược sĩ khi bị cảm: tả triệu chứng, hỏi thuốc nào mua được không cần đơn, uống thế nào, điều gì phải tránh. Ngữ pháp: have to / mustn't / don't have to; could.",
    [
        pronunciation("/ʃ/–/tʃ/ và âm câm ở nhà thuốc", "Nhà thuốc: pharmacy /ˈfɑːrməsi/ (ph đọc /f/), cough /kɔːf/ (gh đọc /f/), "
                      "stomach /ˈstʌmək/ (ch đọc /k/), chest /tʃest/, shoulder /ˈʃoʊldər/.", ["ʃ", "tʃ"], [
            ipa_to_word("/kɔːf/", ["cough", "cuff", "coffee"], 0, "cough: gh đọc /f/.", SILENT),
            ipa_to_word("/ˈstʌmək/", ["stomach", "stomachache", "smoke"], 0, "stomach: ch đọc /k/.", SILENT),
            minimal_pair(k + "1", [("chest", "/tʃest/"), ("shed", "/ʃed/")], 0, "chest có /tʃ/.", "sound:tʃ"),
            stress(k + "1", "pharmacist", ["phar", "ma", "cist"], 0, "PHAR-ma-cist: nhấn âm đầu.", STRESS),
        ]),
        vocabulary("Ở nhà thuốc", ["a2-pharmacist", "a2-prescription", "a2-tablet", "a2-cough-syrup", "a2-painkiller", "a2-dose",
                                   "a2-side-effect", "a2-twice-a-day", "a2-on-an-empty-stomach", "a2-sore-throat", "a2-runny-nose", "a2-temperature"], [
            mc("\"You need a prescription for this\" nghĩa là gì?", ["Thuốc này cần đơn bác sĩ.", "Thuốc này hết hàng.", "Thuốc này rất đắt."], 0, "prescription = đơn thuốc.", "vocab:pharmacy"),
            mc("\"Take it on an empty stomach\" nghĩa là gì?", ["Uống lúc bụng đói.", "Uống sau khi ăn.", "Uống với sữa."], 0, "empty stomach = bụng đói.", "vocab:pharmacy"),
            mc("\"A runny nose\" là gì?", ["sổ mũi", "chảy máu mũi", "nghẹt mũi"], 0, "runny nose = sổ mũi.", "vocab:pharmacy"),
            mc("\"Twice a day\" nghĩa là gì?", ["hai lần một ngày", "hai ngày một lần", "hai viên một lần"], 0, "twice = hai lần.", "vocab:pharmacy"),
        ]),
        grammar("Lời dặn của dược sĩ",
                "You have to take it after meals. You mustn't take more than six tablets a day. You don't have to finish the box if you feel better. "
                "Gợi ý: You could try honey and lemon. Hỏi: Can I buy this without a prescription? Do I have to…?",
                "g20-obligation-possibility", [
            fill("You ___ take more than six tablets a day. (cấm)", ["mustn't"], "mustn't.", G20),
            fill("You ___ ___ take it after meals, not before. (phải)", ["have to"], "have to.", G20),
            mc("You ___ finish the syrup if your cough stops.", ["don't have to", "mustn't", "have to"], 0, "Không cần → don't have to.", G20),
            mc("You ___ try warm water with honey. It often helps.", ["could", "mustn't", "have to"], 0, "Gợi ý → could.", G20),
            error_correction("She mustn't drinks alcohol with it.", 2, ["drink"], "mustn't + V nguyên mẫu: drink.", G20),
            reorder("Can I buy this without a prescription?", "Can I + V…?", G20),
            translate("Tôi có phải uống thuốc này với nước không?", ["Do I have to take this medicine with water?", "Do I have to take it with water?"], "Do I have to…?", G20),
        ]),
        listening(k, "Hỏi dược sĩ", [
            ("A", "Hello. What can I get for you?"),
            ("B", "Hi. I've got a sore throat and a runny nose. I think it's a cold."),
            ("A", "Do you have a temperature?"),
            ("B", "A little. Thirty-seven point eight this morning."),
            ("A", "OK. I can give you some paracetamol for the temperature and a cough syrup."),
            ("B", "My friend takes antibiotics for a cold. Can I buy some?"),
            ("A", "I'm sorry, you need a prescription for antibiotics. And they don't help with a cold anyway. It's a virus."),
            ("B", "Oh, I didn't know that. How often do I have to take the paracetamol?"),
            ("A", "Two tablets every six hours, after food. You mustn't take more than eight in one day."),
            ("B", "Can I drink coffee with it?"),
            ("A", "Yes, that's fine. But you mustn't drink alcohol."),
            ("B", "And the syrup?"),
            ("A", "One spoon three times a day. You don't have to finish the bottle if you feel better."),
            ("B", "Anything else?"),
            ("A", "You could drink warm water with honey and lemon. And rest. If you still have a fever after three days, you have to see a doctor."),
        ], [
            mc("Triệu chứng của anh ấy là gì?", ["a sore throat and a runny nose", "a headache and a backache", "a stomachache"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "Thirty-seven point eight this morning.", "Nhiệt độ sáng nay là bao nhiêu?", "NUMBER", ["37.8"], "37.8."),
            true_false("He can buy antibiotics without a prescription.", False, "\"you need a prescription for antibiotics\"", "listening"),
            mc("Mỗi ngày uống tối đa bao nhiêu viên paracetamol?", ["eight", "six", "two"], 0, "\"You mustn't take more than eight in one day.\"", "listening"),
            mc("Khi nào phải đi khám bác sĩ?", ["if he still has a fever after three days", "tomorrow", "only if he can't sleep"], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: vì sao kháng sinh không giúp được?", ["A cold is a virus.", "They're too strong.", "He is allergic."], 0, "Suy luận: \"It's a virus.\"", "listening"),
        ]),
        reading("Hướng dẫn trên hộp thuốc", "Paracetamol 500 mg — for pain and fever. Adults and children over 12: take 1 or 2 tablets every 4 to 6 hours. "
                "You mustn't take more than 8 tablets in 24 hours. Children 6-12: half the adult dose; you have to ask a pharmacist first. "
                "Not for children under 6. Take the tablets with water, after food if possible. You don't have to take them if the pain or fever "
                "has stopped. Warnings: you mustn't take this medicine with other medicines that also contain paracetamol, for example some cold "
                "and flu drinks. Check the box. You mustn't drink alcohol while you are taking it. Side effects are rare, but you might get a rash. "
                "If this happens, stop taking it and talk to a doctor. If you have a fever for more than three days, you have to see a doctor. "
                "Keep out of the reach of children. Store below 30°C in a dry place.", [
            mc("Người lớn mỗi lần uống bao nhiêu viên?", ["1 or 2", "8", "half"], 0, "Theo hướng dẫn.", "reading"),
            mc("Trẻ 6-12 tuổi phải làm gì?", ["ask a pharmacist first", "take the adult dose", "not take it"], 0, "Theo hướng dẫn.", "reading"),
            true_false("Children under 6 can take this medicine.", False, "\"Not for children under 6.\"", "reading"),
            mc("Vì sao phải kiểm tra hộp thuốc cảm cúm khác?", ["They might also contain paracetamol.", "They are more expensive.", "They have no instructions."], 0, "Theo hướng dẫn.", "reading"),
            mc("Nếu bị phát ban thì sao?", ["stop taking it and talk to a doctor", "take more water", "take half the dose"], 0, "Theo hướng dẫn.", "reading"),
        ]),
        speaking(["I've got a sore throat and a runny nose.", "Can I buy antibiotics without a prescription?", "How often do I have to take it?"]),
    ]))

# L6 Building rules ---------------------------------------------------------------------------------------
k = lesson("l6")
lessons.append(a2_lesson(
    "a2-w6-l6-building-rules", "Building rules",
    "Quản lý tòa nhà nhắc nhở chuyện để xe sai chỗ; hỏi lại nội quy: đỗ xe, rác, giờ yên lặng, khách đến chơi. Ngữ pháp: have to / mustn't / don't have to; ôn should.",
    [
        pronunciation("Âm câm trong từ hay gặp ở tòa nhà", "building /ˈbɪldɪŋ/ (u câm), guest /ɡest/ (u câm), Wednesday /ˈwenzdeɪ/ (d câm), "
                      "answer /ˈænsər/ (w câm), sign /saɪn/ (g câm).", [], [
            ipa_to_word("/saɪn/", ["sign", "sing", "signal"], 0, "sign: g câm.", SILENT),
            ipa_to_word("/ˈwenzdeɪ/", ["Wednesday", "weekday", "windy"], 0, "Wednesday: d câm.", SILENT),
            mc("Chữ nào câm trong 'guest'?", ["u", "g", "t"], 0, "guest /ɡest/: u câm.", SILENT),
            can_or_cant(k + "1", "You can't park your motorbike here.", False, "can't nhấn /kænt/."),
        ]),
        vocabulary("Nội quy tòa nhà", ["a2-parking-space", "a2-recycling", "a2-quiet-hours", "a2-visitor", "a2-sign-in", "a2-fire-exit",
                                       "a2-forbidden", "a2-parking-fine", "a2-obey", "a2-against-the-rules", "a2-take-out-the-rubbish", "a2-upstairs"], [
            mc("\"Quiet hours\" là gì?", ["giờ giữ yên lặng", "giờ đóng cửa", "giờ nghỉ trưa"], 0, "quiet hours = không được làm ồn.", "vocab:building"),
            mc("\"Don't block the fire exit\" nghĩa là gì?", ["Đừng chắn lối thoát hiểm.", "Đừng mở cửa thoát hiểm.", "Đừng hút thuốc."], 0, "fire exit = lối thoát hiểm.", "vocab:building"),
            mc("\"Recycling\" là gì?", ["rác tái chế", "rác thực phẩm", "thùng rác lớn"], 0, "recycling = tái chế.", "vocab:building"),
            mc("\"Visitors have to sign in\" nghĩa là gì?", ["Khách phải ký tên khi đến.", "Khách phải trả tiền.", "Khách không được vào."], 0, "sign in = ký tên vào sổ.", "vocab:building"),
        ]),
        grammar("Nội quy chung cư",
                "Residents have to park in the basement. You mustn't leave bikes by the lift. Visitors don't have to pay for parking for the first hour. "
                "Hỏi: Do we have to separate the rubbish? Ôn A1: You should talk to the manager.",
                "g20-obligation-possibility", [
            fill("Residents ___ ___ park in the basement, not by the lift. (phải)", ["have to"], "have to.", G20),
            fill("You ___ make noise after 10 p.m. (cấm)", ["mustn't"], "mustn't.", G20),
            mc("Visitors ___ pay for the first hour of parking.", ["don't have to", "mustn't", "has to"], 0, "Không cần → don't have to.", G20),
            mc("___ we have to separate plastic and paper?", ["Do", "Have", "Must"], 0, "Do we have to…?", G20),
            error_correction("Every resident have to show a card at the gate.", 2, ["has"], "Every resident (số ít) → has to.", G20),
            mc("If you have a problem, you ___ talk to the manager.", ["should", "mustn't", "don't have to"], 0, "Ôn A1: should.", G7),
            translate("Bạn không được để xe máy cạnh thang máy.", ["You mustn't park your motorbike next to the lift.", "You mustn't leave your motorbike by the lift."], "mustn't.", G20),
        ]),
        listening(k, "Quản lý tòa nhà nhắc nhở", [
            ("A", "Excuse me. Is the red motorbike by the lift yours?"),
            ("B", "Yes, it is. Is there a problem?"),
            ("A", "I'm afraid so. Your neighbours have complained. You mustn't park motorbikes next to the lift. It's against the rules."),
            ("B", "Oh, I'm sorry. I moved in last week, and nobody told me. Where do I have to park?"),
            ("A", "In the basement. Each flat has one parking space. Yours is number 47."),
            ("B", "Do we have to pay for it?"),
            ("A", "Your first motorbike is free. For a second one, you have to pay a hundred thousand a month."),
            ("B", "OK. I'll move it now. Are there any other rules I should know?"),
            ("A", "A few. Quiet hours are from ten at night to six in the morning. And you have to separate your rubbish: food, plastic and paper."),
            ("B", "Where do I take the rubbish?"),
            ("A", "To the room next to the stairs on each floor. You mustn't leave bags in the corridor."),
            ("B", "And if my friends visit?"),
            ("A", "They have to sign in at reception. They don't have to pay for parking for the first two hours."),
            ("B", "Thanks. Sorry again about the motorbike."),
        ], [
            mc("Vì sao quản lý nhắc anh ấy?", ["His motorbike was next to the lift.", "He was too noisy.", "He didn't pay the rent."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "Yours is number 47.", "Chỗ đỗ xe của anh ấy số mấy?", "NUMBER", ["47"], "forty-seven."),
            true_false("He has to pay for his first motorbike.", False, "\"Your first motorbike is free.\"", "listening"),
            mc("Rác phải được để ở đâu?", ["in the room next to the stairs", "in the corridor", "in the basement"], 0, "Theo hội thoại.", "listening"),
            mc("Khách đến chơi phải làm gì?", ["sign in at reception", "pay for parking", "call the manager"], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: vì sao anh ấy không biết nội quy?", ["He moved in last week and nobody told him.", "He didn't read the rules.", "He lives in another building."], 0, "Suy luận: \"I moved in last week, and nobody told me.\"", "listening"),
        ]),
        reading("Nội quy chung cư", "Sunrise Tower — house rules for residents. Parking: residents have to park in the basement in their own space. "
                "You mustn't park bikes or motorbikes in the lobby, by the lifts or in front of the fire exits. Rubbish: you have to separate food, "
                "plastic and paper, and take it to the rubbish room on your floor between 6 a.m. and 10 p.m. You mustn't leave bags outside your door. "
                "Noise: quiet hours are from 10 p.m. to 6 a.m. Building work inside flats is only allowed from Monday to Saturday, 8 a.m. to 5 p.m. "
                "Visitors: all visitors have to sign in at reception. They don't have to pay for parking for the first two hours. "
                "Pets: small pets are allowed, but you have to keep dogs on a lead in shared areas. Safety: you mustn't smoke in the lifts, the "
                "corridors or the stairs. Residents who break the rules more than twice might get a fine.", [
            mc("Rác được mang ra phòng rác vào giờ nào?", ["between 6 a.m. and 10 p.m.", "at any time", "only in the morning"], 0, "Theo nội quy.", "reading"),
            true_false("You can do building work in your flat on Sunday.", False, "Chỉ từ thứ Hai đến thứ Bảy.", "reading"),
            mc("Khách được đỗ xe miễn phí bao lâu?", ["two hours", "one hour", "all day"], 0, "Theo nội quy.", "reading"),
            mc("Ở khu vực chung, chó phải thế nào?", ["on a lead", "in a bag", "not allowed"], 0, "Theo nội quy.", "reading"),
            mc("Vi phạm hơn hai lần thì sao?", ["You might get a fine.", "You have to move out.", "Nothing happens."], 0, "Theo nội quy.", "reading"),
        ]),
        speaking(["Where do I have to park?", "You mustn't leave bags in the corridor.", "Visitors don't have to pay for the first two hours."]),
    ]))

# L7 At the repair shop -------------------------------------------------------------------------------------
k = lesson("l7")
lessons.append(a2_lesson(
    "a2-w6-l7-at-the-repair-shop", "At the repair shop",
    "Mang điện thoại đi sửa: tả lỗi, hỏi giá và thời gian, cần điện thoại để làm việc thì xin máy mượn. Ngữ pháp: might / could cho khả năng; have to / don't have to.",
    [
        pronunciation("Ôn can / can't và âm /ʃ/ /tʃ/", "We can fix it today /kən/ — We can't fix it today /kænt/. charge /tʃɑːrdʒ/, screen /skriːn/, "
                      "machine /məˈʃiːn/ (ch đọc /ʃ/).", ["ʃ", "tʃ"], [
            can_or_cant(k + "1", "We can fix it this afternoon.", True, "can yếu."),
            can_or_cant(k + "2", "We can't get the part until Friday.", False, "can't nhấn."),
            ipa_to_word("/məˈʃiːn/", ["machine", "magazine", "matching"], 0, "machine: ch đọc /ʃ/.", "sound:ʃ"),
            minimal_pair(k + "1", [("charge", "/tʃɑːrdʒ/"), ("shard", "/ʃɑːrd/")], 0, "charge có /tʃ/.", "sound:tʃ"),
        ]),
        vocabulary("Tiệm sửa chữa", ["a2-repair", "a2-repair-shop", "a2-screen", "a2-battery", "a2-charger", "a2-cracked",
                                     "a2-warranty", "a2-estimate", "a2-faulty", "a2-replace", "a2-borrow", "a2-break-down"], [
            mc("\"It's still under warranty\" nghĩa là gì?", ["Vẫn còn bảo hành.", "Vẫn còn mới.", "Vẫn còn pin."], 0, "warranty = bảo hành.", "vocab:repair"),
            mc("\"Can you give me an estimate?\" nghĩa là gì?", ["Báo giá ước tính được không?", "Sửa nhanh được không?", "Cho tôi mượn được không?"], 0, "estimate = giá ước tính.", "vocab:repair"),
            mc("\"The screen is cracked\" nghĩa là gì?", ["Màn hình bị nứt.", "Màn hình bị tối.", "Màn hình bị bẩn."], 0, "cracked = nứt.", "vocab:repair"),
            mc("\"The battery dies quickly\" nghĩa là gì?", ["Pin hết nhanh.", "Pin bị phồng.", "Pin rất tốt."], 0, "battery dies = hết pin.", "vocab:repair"),
        ]),
        grammar("Có thể mất bao lâu? Có phải trả tiền không?",
                "Khả năng: It might take a week. It could be the battery. The part might not arrive until Friday. "
                "Quy định: You don't have to pay if it's under warranty. You have to bring the receipt. Hỏi: Do I have to leave it here?",
                "g20-obligation-possibility", [
            fill("It ___ take a week to get the new part. (có thể)", ["might", "could"], "might / could.", G20),
            fill("You ___ ___ ___ pay. It's still under warranty. (không cần)", ["don't have to"], "don't have to.", G20),
            mc("The problem ___ be the charger, not the phone.", ["could", "has to", "mustn't"], 0, "Đoán → could.", G20),
            mc("___ I have to leave the phone here?", ["Do", "Am", "Must"], 0, "Do I have to…?", G20),
            error_correction("It might not arrives until Friday.", 3, ["arrive"], "might not + V nguyên mẫu: arrive.", G20),
            reorder("You have to bring the receipt for the warranty.", "have to + V.", G20),
            translate("Có thể là do pin.", ["It might be the battery.", "It could be the battery."], "might / could + be.", G20),
        ]),
        listening(k, "Ở tiệm sửa điện thoại", [
            ("A", "Hi. What's wrong with your phone?"),
            ("B", "The screen is cracked, and the battery dies very quickly. I dropped it last week."),
            ("A", "Let me see. Hmm, the screen is easy. The battery problem could be the battery or the charging port."),
            ("B", "How long will it take?"),
            ("A", "The screen, about two hours. But if it's the battery, we have to order a new one. It might take a week."),
            ("B", "A week? I need my phone for work. I'm a delivery driver."),
            ("A", "I understand. We can lend you a phone while we wait for the part. You just have to leave a deposit."),
            ("B", "That's great. How much is the deposit?"),
            ("A", "Five hundred thousand. You get it back when you return the phone."),
            ("B", "And the repair?"),
            ("A", "A new screen is one point two million. The battery might be another four hundred thousand."),
            ("B", "Is the phone still under warranty? I bought it eight months ago."),
            ("A", "Yes, but the warranty doesn't cover a cracked screen. It might cover the battery, though. Do you have the receipt?"),
            ("B", "It's in my email. I'll show you."),
        ], [
            mc("Điện thoại bị làm sao?", ["The screen is cracked and the battery dies quickly.", "It doesn't turn on.", "The speaker is broken."], 0, "Theo hội thoại.", "listening"),
            mc("Sửa màn hình mất bao lâu?", ["about two hours", "a week", "one day"], 0, "Theo hội thoại.", "listening"),
            mc("Vì sao anh ấy cần điện thoại?", ["He's a delivery driver.", "He is waiting for a call.", "He has an exam."], 0, "\"I'm a delivery driver.\"", "listening"),
            numbers(k + "1", "A new screen is one point two million.", "Thay màn hình giá bao nhiêu triệu?", "NUMBER", ["1.2"], "1.2 million."),
            true_false("The warranty covers the cracked screen.", False, "\"the warranty doesn't cover a cracked screen\"", "listening"),
            mc("Suy luận: anh ấy có phải trả tiền thay pin không?", ["Maybe not, if the warranty covers it.", "Yes, definitely.", "No, the battery is fine."], 0, "Suy luận: \"It might cover the battery, though.\"", "listening"),
        ]),
        reading("Điều kiện bảo hành", "QuickFix — warranty and repair rules. Our warranty: every phone we sell has a 12-month warranty. We repair faulty "
                "batteries, buttons and cameras for free. The warranty does not cover damage from water, cracked screens, or phones that someone else "
                "has opened. To use the warranty, you have to bring the receipt (paper or email) and your ID card. Repairs: most screen repairs take "
                "two hours. If we have to order a part, it might take five to seven working days. You don't have to wait in the shop; we will "
                "message you when your phone is ready. Loan phones: if your repair takes more than one day, you can borrow a phone for a deposit of "
                "500,000 dong. You have to return it in good condition. Data: please back up your photos and messages before a repair. We are not "
                "responsible for lost data. Repairs that are not under warranty have to be paid when you collect the phone.", [
            numbers(k + "2", "Every phone has a twelve-month warranty.", "Bảo hành bao nhiêu tháng?", "NUMBER", ["12"], "12 months."),
            mc("Bảo hành KHÔNG chi trả điều gì?", ["cracked screens", "faulty batteries", "broken buttons"], 0, "Theo điều kiện.", "reading"),
            mc("Để dùng bảo hành cần mang gì?", ["the receipt and your ID card", "the box", "a photo"], 0, "Theo điều kiện.", "reading"),
            true_false("You have to wait in the shop during the repair.", False, "\"You don't have to wait in the shop\"", "reading"),
            mc("Nên làm gì trước khi sửa?", ["back up your photos and messages", "charge the phone", "remove the SIM card"], 0, "Theo điều kiện.", "reading"),
        ]),
        speaking(["The screen is cracked and the battery dies quickly.", "It might take a week.", "Do I have to leave the phone here?"]),
    ]))

# L8 Parent-teacher meeting ---------------------------------------------------------------------------------
k = lesson("l8")
lessons.append(a2_lesson(
    "a2-w6-l8-parent-teacher-meeting", "Parent-teacher meeting",
    "Họp phụ huynh: hỏi con học thế nào, con không chú ý trong lớp, cùng cô giáo thống nhất kế hoạch ở nhà. Ngữ pháp: might be because…, have to, could.",
    [
        pronunciation("/ʃ/ và /tʃ/ trong trường học", "teacher /ˈtiːtʃər/, children /ˈtʃɪldrən/, English /ˈɪŋɡlɪʃ/, attention /əˈtenʃən/. "
                      "Đuôi -tion luôn đọc /ʃən/.", ["ʃ", "tʃ"], [
            ipa_to_word("/əˈtenʃən/", ["attention", "attending", "a tension"], 0, "-tion → /ʃən/.", "sound:ʃ"),
            minimal_pair(k + "1", [("cheap", "/tʃiːp/"), ("sheep", "/ʃiːp/")], 0, "cheap có /tʃ/.", "sound:tʃ"),
            stress(k + "1", "concentrate", ["con", "cen", "trate"], 0, "CON-cen-trate: nhấn âm đầu.", STRESS),
            stress(k + "2", "behavior", ["be", "hav", "ior"], 1, "be-HAV-ior: nhấn âm giữa.", STRESS),
        ]),
        vocabulary("Họp phụ huynh", ["a2-parent-teacher-meeting", "a2-report-card", "a2-term", "a2-behavior", "a2-pay-attention", "a2-progress-report",
                                     "a2-exam", "a2-pass", "a2-fail", "a2-pupil", "a2-extra-class", "a2-headteacher"], [
            mc("\"He doesn't pay attention in class\" nghĩa là gì?", ["Cháu không chú ý trong lớp.", "Cháu không trả tiền học.", "Cháu không đi học."], 0, "pay attention = chú ý.", "vocab:school"),
            mc("\"Report card\" là gì?", ["phiếu điểm", "thẻ học sinh", "thư mời họp"], 0, "report card = bảng điểm.", "vocab:school"),
            mc("\"Extra class\" là gì?", ["lớp học thêm", "lớp học chính", "lớp bị hủy"], 0, "extra = thêm.", "vocab:school"),
            mc("\"Behavior\" là gì?", ["cách cư xử", "điểm số", "bài tập"], 0, "behavior = hạnh kiểm.", "vocab:school"),
        ]),
        grammar("Có thể do đâu? Phải làm gì?",
                "Đoán nguyên nhân: He might be tired. It could be because he plays games late. Thống nhất: He has to go to bed by ten. "
                "He doesn't have to do extra classes. Gợi ý: We could check his homework together.",
                "g20-obligation-possibility", [
            fill("He ___ be tired because he goes to bed late. (có thể)", ["might", "could"], "might / could.", G20),
            fill("He ___ ___ finish his homework before he plays games. (phải)", ["has to"], "He → has to.", G20),
            mc("She ___ go to extra classes. Her grades are fine.", ["doesn't have to", "mustn't", "has to"], 0, "Không cần → doesn't have to.", G20),
            mc("We ___ check his homework together every evening.", ["could", "mustn't", "has to"], 0, "Gợi ý → could.", G20),
            error_correction("My son have to wear a uniform on Mondays.", 2, ["has"], "My son → has to.", G20),
            reorder("He mustn't use his phone in class.", "mustn't + V.", G20),
            translate("Cháu có thể bị căng thẳng vì kỳ thi.", ["He might be stressed because of the exams.", "He could be stressed because of the exam.", "She might be stressed because of the exams."], "might + be.", G20),
        ]),
        listening(k, "Gặp cô giáo của con", [
            ("A", "Thank you for coming. Your son is a lovely boy, but I'm a little worried."),
            ("B", "Oh? What's the problem?"),
            ("A", "He doesn't pay attention in class. He often looks tired, and he's fallen asleep twice this month."),
            ("B", "I'm sorry. I didn't know that. It might be because he plays games on his phone late at night."),
            ("A", "That could explain it. How many hours does he sleep?"),
            ("B", "Maybe six or seven. He has to get up at six to get to school."),
            ("A", "Children his age need about nine hours."),
            ("B", "So what do you think we should do?"),
            ("A", "He mustn't use his phone in the bedroom at night. And he could go to bed by nine thirty."),
            ("B", "That makes sense. Does he have to go to extra classes?"),
            ("A", "No, he doesn't have to. His English and maths are fine. The problem is only his concentration."),
            ("B", "OK. We'll try the new bedtime and talk again in a month."),
            ("A", "Good idea. I'll send you a short progress report every Friday."),
        ], [
            mc("Cô giáo lo về điều gì?", ["He doesn't pay attention and looks tired.", "His grades are bad.", "He fights with other pupils."], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "He's fallen asleep twice this month.", "Tháng này cháu ngủ gật mấy lần?", "NUMBER", ["2"], "twice."),
            mc("Nguyên nhân có thể là gì?", ["playing games late at night", "too much homework", "a long journey to school"], 0, "Theo hội thoại.", "listening"),
            true_false("He has to go to extra classes.", False, "\"No, he doesn't have to.\"", "listening"),
            mc("Họ thống nhất làm gì?", ["no phone in the bedroom and bed by 9:30", "extra classes in maths", "change schools"], 0, "Theo hội thoại.", "listening"),
            mc("Suy luận: cháu ngủ ít hơn mức cần bao nhiêu giờ?", ["about two or three hours", "one hour", "five hours"], 0, "Suy luận: ngủ 6-7 giờ, cần khoảng 9.", "listening"),
        ]),
        reading("Email của giáo viên", "Subject: Bao's progress. Dear Mr and Mrs Nguyen, thank you for coming to the meeting on Tuesday. As we discussed, "
                "Bao is a kind and clever pupil, and his marks in English and maths are above average. However, he has had problems paying attention "
                "in the afternoon lessons this term. We agreed on a plan: Bao mustn't use his phone in his bedroom after 9 p.m., and he has to go to "
                "bed by 9:30 on school nights. He doesn't have to do any extra classes at the moment. I could also move his seat to the front of the "
                "class, so I can help him more. I will send you a short progress report every Friday. If things haven't improved in a month, we might "
                "need to talk to the school nurse, because the tiredness could have another cause. Please contact me if you have any questions. "
                "Best wishes, Ms Yen", [
            mc("Điểm của Bảo thế nào?", ["above average in English and maths", "below average", "very bad in maths"], 0, "Theo email.", "reading"),
            mc("Bảo khó tập trung vào lúc nào?", ["in the afternoon lessons", "in the morning", "during exams"], 0, "Theo email.", "reading"),
            mc("Cô giáo đề nghị làm gì?", ["move his seat to the front", "give more homework", "call him every evening"], 0, "Theo email.", "reading"),
            true_false("Bao has to do extra classes.", False, "\"He doesn't have to do any extra classes\"", "reading"),
            mc("Nếu sau một tháng không khá hơn?", ["They might talk to the school nurse.", "Bao has to change class.", "Bao will fail."], 0, "Theo email.", "reading"),
        ]),
        speaking(["It might be because he plays games late.", "He mustn't use his phone in the bedroom.", "Does he have to go to extra classes?"]),
    ]))

# L9 Visa appointment --------------------------------------------------------------------------------------
k = lesson("l9")
lessons.append(a2_lesson(
    "a2-w6-l9-visa-appointment", "Visa appointment",
    "Phỏng vấn thị thực: trả lời mục đích chuyến đi, ở bao lâu; thiếu sao kê ngân hàng thì xử lý thế nào. Ôn tổng hợp G20 và G21.",
    [
        pronunciation("Ôn tập âm tuần 6", "can / can't, âm câm (foreign /ˈfɔːrən/ — g câm), /ʃ/ trong -tion: application, purpose, embassy.", ["ʃ"], [
            can_or_cant(k + "1", "You can send it by email.", True, "can yếu."),
            can_or_cant(k + "2", "We can't accept this document.", False, "can't nhấn."),
            ipa_to_word("/ˈfɔːrən/", ["foreign", "forgive", "farm"], 0, "foreign: g câm.", SILENT),
            stress(k + "1", "application", ["ap", "pli", "ca", "tion"], 2, "ap-pli-CA-tion: nhấn âm trước -tion.", STRESS),
        ]),
        vocabulary("Phỏng vấn thị thực", ["a2-visa", "a2-embassy", "a2-interviewer", "a2-purpose", "a2-bank-statement", "a2-approve",
                                          "a2-reject", "a2-process", "a2-length-of-stay", "a2-invitation-letter", "a2-travel-plans", "a2-valid"], [
            mc("\"What is the purpose of your visit?\" hỏi gì?", ["Mục đích chuyến đi là gì?", "Bạn ở đâu?", "Bạn đi bao lâu?"], 0, "purpose = mục đích.", "vocab:visa"),
            mc("\"My visa was approved\" nghĩa là gì?", ["Thị thực của tôi đã được duyệt.", "Thị thực bị từ chối.", "Thị thực hết hạn."], 0, "approve = chấp thuận.", "vocab:visa"),
            mc("\"Bank statement\" là gì?", ["sao kê ngân hàng", "thẻ ngân hàng", "khoản vay"], 0, "statement = bản sao kê.", "vocab:visa"),
            mc("\"Length of stay\" là gì?", ["thời gian lưu trú", "độ dài chuyến bay", "chiều dài hành lý"], 0, "length of stay = ở bao lâu.", "vocab:visa"),
        ]),
        grammar("Ôn tập: phải, không cần, có thể",
                "You have to show a bank statement for three months. You don't have to bring photos; we take them here. You mustn't work on a tourist visa. "
                "It might take ten days. Ôn G21: I'm planning to visit my sister. I hope to stay for two weeks.",
                "g20-obligation-possibility", [
            fill("You ___ ___ show statements for the last three months. (phải)", ["have to"], "have to.", G20),
            fill("You ___ work in the country with a tourist visa. (cấm)", ["mustn't"], "mustn't.", G20),
            mc("It ___ take ten working days to process.", ["might", "has to", "mustn't"], 0, "Khả năng → might.", G20),
            mc("I'm planning ___ my sister in Melbourne.", ["to visit", "visiting", "visit"], 0, "Ôn G21: plan + to V.", G21),
            error_correction("You don't have to bringing photos.", 4, ["bring"], "have to + V nguyên mẫu: bring.", G20),
            reorder("Can I send the missing document by email?", "Can I + V…?", G20),
            translate("Tôi định ở hai tuần.", ["I'm planning to stay for two weeks.", "I plan to stay for two weeks.", "I'm going to stay for two weeks."], "plan + to V.", G21),
        ]),
        listening(k, "Phỏng vấn ở đại sứ quán", [
            ("A", "Good morning. What is the purpose of your visit?"),
            ("B", "I'm planning to visit my sister in Melbourne. She's just had a baby."),
            ("A", "Congratulations. How long are you going to stay?"),
            ("B", "Two weeks, from the tenth to the twenty-fourth of March."),
            ("A", "And where will you stay?"),
            ("B", "At my sister's house. Here's her invitation letter."),
            ("A", "Thank you. Now, you have to show bank statements for the last three months. I can only see two here."),
            ("B", "Oh no. I thought two was enough. The website wasn't clear."),
            ("A", "I'm afraid we can't process the application without the third one."),
            ("B", "Can I send it by email? My bank can send it today."),
            ("A", "Yes, you can. You have to send it within five working days, or we might reject the application."),
            ("B", "I'll do it this afternoon. Do I have to come back for another interview?"),
            ("A", "No, you don't have to. If everything is OK, we'll send your passport back by post."),
            ("B", "How long does it usually take?"),
            ("A", "It might take ten working days. Remember, you mustn't work in Australia with this visa."),
            ("B", "Of course. I'm only going to help with the baby!"),
        ], [
            mc("Mục đích chuyến đi là gì?", ["to visit her sister", "to work", "to study"], 0, "Theo hội thoại.", "listening"),
            numbers(k + "1", "Two weeks, from the tenth to the twenty-fourth of March.", "Chị ấy sẽ ở bao nhiêu tuần?", "NUMBER", ["2"], "two weeks."),
            mc("Thiếu giấy tờ gì?", ["one bank statement", "the invitation letter", "a photo"], 0, "Chỉ có 2 tháng, cần 3.", "listening"),
            mc("Phải gửi bổ sung trong bao lâu?", ["within five working days", "today", "within ten days"], 0, "Theo hội thoại.", "listening"),
            true_false("She has to come back for another interview.", False, "\"No, you don't have to.\"", "listening"),
            mc("Suy luận: vì sao chị ấy thiếu giấy tờ?", ["The website wasn't clear.", "She forgot it at home.", "Her bank was closed."], 0, "Suy luận: \"The website wasn't clear.\"", "listening"),
        ]),
        reading("Hướng dẫn xin thị thực du lịch", "Tourist visa: documents and rules. You have to bring: your passport (valid for at least six months after "
                "your trip), the online application form, one photo taken in the last six months, and bank statements for the last three months. "
                "If you are visiting family or friends, you should also bring an invitation letter. You don't have to book flights before you apply, "
                "but you have to show your travel plans. Interviews: you might have to come to the embassy for a short interview. Please arrive "
                "15 minutes early; you mustn't bring large bags or food into the building. Processing time: it usually takes 10-15 working days, but "
                "it could take longer in the summer. Rules during your stay: you mustn't work or study for more than three months, and you have to "
                "leave before your visa ends. If we reject your application, we will tell you why, and you can apply again.", [
            mc("Hộ chiếu phải còn hạn bao lâu?", ["at least six months after the trip", "one year", "three months"], 0, "Theo hướng dẫn.", "reading"),
            true_false("You have to book flights before you apply.", False, "\"You don't have to book flights before you apply\"", "reading"),
            mc("Điều gì bị cấm khi vào đại sứ quán?", ["large bags and food", "your passport", "your phone"], 0, "Theo hướng dẫn.", "reading"),
            mc("Khi nào có thể xử lý lâu hơn?", ["in the summer", "on Mondays", "for families"], 0, "Theo hướng dẫn.", "reading"),
            mc("Nếu bị từ chối thì sao?", ["They tell you why, and you can apply again.", "You can never apply again.", "You have to pay a fine."], 0, "Theo hướng dẫn.", "reading"),
        ]),
        speaking(["I'm planning to visit my sister in Melbourne.", "Can I send the missing statement by email?", "Do I have to come back for another interview?"]),
    ]))

# Checkpoint lesson (week review) ----------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a2-w6-review", "title": "Week 6 review", "estimatedMinutes": 30,
    "description": "Ôn tập tuần 6: have to / don't have to / mustn't, might / could; nội quy, sức khỏe, sửa chữa, trường học và thị thực.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 6",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý, có một trục trặc cần xử lý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 7 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a2-w6-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "PRONUNCIATION"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("Nurses ___ ___ wear a uniform at work. (phải)", ["have to"], "have to.", G20),
            fill("You ___ ___ ___ bring food. Lunch is included. (không cần)", ["don't have to"], "don't have to.", G20),
            mc("You ___ use your phone during the exam.", ["mustn't", "don't have to", "might"], 0, "Cấm → mustn't.", G20),
            mc("Take a jacket. It ___ be cold in the mountains.", ["might", "has to", "mustn't"], 0, "Khả năng → might.", G20),
            mc("___ she have to work on Sunday?", ["Does", "Do", "Has"], 0, "she → Does … have to.", G20),
            mc("Yesterday I ___ wait two hours at the clinic.", ["had to", "have to", "must"], 0, "Quá khứ của have to → had to.", G20),
            error_correction("He have to take this medicine twice a day.", 1, ["has"], "He → has to.", G20),
            error_correction("It could rains tomorrow.", 2, ["rain"], "could + V nguyên mẫu.", G20),
            reorder("You don't have to pay for the first hour.", "don't have to + V.", G20),
            translate("Bạn không được hút thuốc ở đây.", ["You mustn't smoke here.", "You can't smoke here."], "mustn't.", G20),
            can_or_cant(k + "1", "You can't take photos in the museum.", False, "can't nhấn /kænt/."),
            minimal_pair(k + "1", [("watch", "/wɑːtʃ/"), ("wash", "/wɑːʃ/")], 0, "watch có /tʃ/.", "sound:tʃ"),
        ],
    }],
})

# AI role-play (Task D13): one scenario per situation lesson.
ROLE_PLAYS = {
    "a2-w6-l1-workplace-rules": "a2-w6-workplace-rules",
    "a2-w6-l2-joining-a-gym": "a2-w6-joining-a-gym",
    "a2-w6-l3-doctors-follow-up": "a2-w6-doctors-follow-up",
    "a2-w6-l4-at-the-dentist": "a2-w6-at-the-dentist",
    "a2-w6-l5-pharmacy-advice": "a2-w6-pharmacy-advice",
    "a2-w6-l6-building-rules": "a2-w6-building-rules",
    "a2-w6-l7-at-the-repair-shop": "a2-w6-at-the-repair-shop",
    "a2-w6-l8-parent-teacher-meeting": "a2-w6-parent-teacher-meeting",
    "a2-w6-l9-visa-appointment": "a2-w6-visa-appointment",
}

finish(lessons, {
    "slug": "a2-week-6", "title": "Week 6 · Rules, Health and Services", "track": "CORE", "orderIndex": 6,
    "description": "Nội quy công ty, phòng gym, tái khám, nha sĩ, nhà thuốc, nội quy chung cư, tiệm sửa chữa, họp phụ huynh và phỏng vấn thị thực. "
                   "Ngữ pháp: have to / don't have to / mustn't và might / could.",
    "icon": "heart-pulse", "emoji": "🩺", "color": "red",
}, ROLE_PLAYS)
