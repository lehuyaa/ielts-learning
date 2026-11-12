"""Authoring source for A2 Week 3 · Work (Task D16).

Grammar: G18 present perfect or past simple, for / since, How long…? ·
spiral review of G17 (ever, already, yet) and G16 used to. Sounds: linking
consonant → vowel (connected speech) · intonation of yes/no and wh- questions.
Helpers: content/a1/lesson_kit.py (level A2).

Usage (from content/a2):
    python3 build_week3.py [--vocab ../a1-vocabulary/out/a1_rows.json,../a2-vocabulary/out/a2_rows.json]
Outputs: week-3.json, audio_manifest_week-3.tsv
"""
import os
import sys

sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1"))
from lesson_kit import *  # noqa: E402,F401,F403 — exercise / activity helpers
from lesson_kit import audio, finish, lesson, start_week  # noqa: E402

start_week(
    3,
    dialogue_voices={"l1": "MF", "l2": "FM", "l3": "FM", "l4": "MF", "l5": "FM",
                     "l6": "MF", "l7": "FM", "l8": "FM", "l9": "MF"},
    reading_genres={"l1": "AD", "l2": "PROFILE", "l3": "RULES", "l4": "EMAIL", "l5": "EMAIL",
                    "l6": "NOTICE", "l7": "AD", "l8": "ARTICLE", "l9": "MESSAGE"},
    level="A2",
)

G8 = "grammar:g8-past-simple"
G16 = "grammar:g16-used-to"
G17 = "grammar:g17-present-perfect"
G18 = "grammar:g18-perfect-vs-past"
LINKING = "sound:linking"
INTONATION = "stress:intonation"
STRESS = "stress"
LESSON_MINUTES = 75
lessons = []


def heard(key, sentence, options, correct, explanation, tag):
    """A multiple-choice item played from audio: which sentence was it?"""
    return mc("Nghe và chọn câu bạn nghe thấy", options, correct, explanation, tag,
              audio_url=audio(f"{key}-heard", sentence))


def intonation(key, sentence, rising, explanation):
    """Question intonation: does the voice go up or down at the end?"""
    return mc(f"Cuối câu giọng đi lên hay xuống? — \"{sentence}\"", ["lên ↗", "xuống ↘"], 0 if rising else 1,
              explanation, INTONATION, audio_url=audio(f"{key}-into", sentence))


def linked(key, sentence, ipa, note):
    """Dictation of a sentence with consonant → vowel linking."""
    return connected_dictation(key, sentence, ipa, "linking", note)


def a2_lesson(slug, title, description, activities):
    return {"slug": slug, "title": title, "description": description,
            "estimatedMinutes": LESSON_MINUTES, "activities": activities}


# L1 Job interview ---------------------------------------------------------------------
k = lesson("l1")
lessons.append(a2_lesson(
    "a2-w3-l1-job-interview", "Job interview",
    "Phỏng vấn xin việc: kể kinh nghiệm bao lâu, từ khi nào, đã làm gì ở công ty cũ. Ngữ pháp: hiện tại hoàn thành + for / since và quá khứ đơn.",
    [
        pronunciation("Nối âm phụ âm → nguyên âm", "Phụ âm cuối của từ trước nối sang nguyên âm đầu của từ sau: worked in → /wɜːrk tɪn/, "
                      "for eight years → /fər eɪt jɪrz/ (r nối), an office → /ə nɑːfɪs/. Nói cả cụm liền một hơi.", ["linking"], [
            linked(k + "1", "I've worked in an office for eight years.", "/aɪv wɜːrk tɪ nə ˈnɑːfɪs fə reɪt jɪrz/",
                   "worked in an office → các từ nối liền: 'work-tin-a-noffice'."),
            heard(k + "1", "I applied for it in April.", ["I applied for it in April.", "I applied for it in a pill.", "I apply for it in April."], 0,
                  "for it in April → /fə rɪ tɪ ˈneɪprəl/: nối liền.", LINKING),
            intonation(k + "1", "Have you worked in customer service before?", True, "Câu hỏi Yes/No: giọng đi lên ở cuối."),
            intonation(k + "2", "Why did you leave your last job?", False, "Câu hỏi Wh-: giọng đi xuống ở cuối."),
            stress(k + "1", "qualification", ["qual", "i", "fi", "ca", "tion"], 3, "qual-i-fi-CA-tion: nhấn âm trước -tion.", STRESS),
        ]),
        vocabulary("Phỏng vấn", ["a2-candidate", "a2-position", "a2-vacancy", "a2-cv", "a2-skill", "a2-qualification",
                                 "a2-strength", "a2-weakness", "a2-confident", "a2-reliable", "a2-hard-working", "a2-look-forward-to"], [
            mc("\"A vacancy\" là gì?", ["vị trí đang tuyển", "kỳ nghỉ", "ứng viên"], 0, "vacancy = một chỗ làm còn trống.", "vocab:interview"),
            mc("\"What is your biggest weakness?\" hỏi gì?", ["điểm yếu lớn nhất", "điểm mạnh lớn nhất", "mức lương mong muốn"], 0, "weakness = điểm yếu.", "vocab:interview"),
            mc("\"I look forward to hearing from you\" dùng ở đâu?", ["cuối email xin việc", "đầu cuộc phỏng vấn", "khi từ chối việc"], 0, "Câu kết lịch sự: mong nhận hồi âm.", "vocab:interview"),
            mc("Người đáng tin cậy là người thế nào?", ["reliable", "confident", "hard-working"], 0, "reliable = đáng tin cậy.", "vocab:interview"),
        ]),
        grammar("Kinh nghiệm: for, since và quá khứ đơn",
                "Việc bắt đầu trong quá khứ và vẫn còn: have / has + V3 + for (khoảng thời gian) / since (mốc): I've worked here for three years. "
                "I've lived in Hanoi since 2019. Việc đã kết thúc, có thời điểm: quá khứ đơn: I worked in a bank from 2016 to 2019.",
                "g18-perfect-vs-past", [
            fill("I've worked in sales ___ five years.", ["for"], "Khoảng thời gian → for.", G18),
            fill("She has lived in Da Nang ___ 2020.", ["since"], "Mốc thời gian → since.", G18),
            mc("I ___ at a bank from 2016 to 2019.", ["worked", "have worked", "work"], 0, "Đã kết thúc (2016-2019) → quá khứ đơn.", G18),
            mc("How long ___ you worked in customer service?", ["have", "did", "are"], 0, "How long have you + V3?", G18),
            error_correction("I have worked here since three years.", 4, ["for"], "three years là khoảng thời gian → for.", G18),
            fill("I ___ (work) in this company since 2021.", ["have worked", "'ve worked"], "Từ 2021 đến nay → hiện tại hoàn thành: have worked.", G18),
            translate("Tôi làm kế toán được sáu năm rồi.", ["I've been an accountant for six years.", "I have been an accountant for six years.", "I've worked as an accountant for six years."], "have been / have worked + for six years.", G18),
        ]),
        listening(k, "Phỏng vấn vị trí chăm sóc khách hàng", [
            ("A", "Thanks for coming in, Ms Lan. Please sit down. So, tell me about your experience."),
            ("B", "Of course. I've worked in customer service for six years."),
            ("A", "Where are you working now?"),
            ("B", "At a phone company. I've been there since 2021. Before that, I worked in a hotel for three years."),
            ("A", "I see. I've looked at your CV, and there's a gap in 2020. What happened?"),
            ("B", "The hotel closed during the pandemic. I lost my job, so I did an online course in English and computer skills."),
            ("A", "That was a good idea. Have you ever dealt with very angry customers?"),
            ("B", "Many times. Last month a man shouted at me because his internet didn't work for a week."),
            ("A", "What did you do?"),
            ("B", "I listened, apologized and found a technician the same day. He wrote a thank-you email later."),
            ("A", "Excellent. What's your biggest strength?"),
            ("B", "I'm patient, and I stay calm when people are upset."),
            ("A", "And why do you want to leave your current job?"),
            ("B", "I've learned a lot there, but I want to work for an international company and use my English more."),
            ("A", "Good. Do you have any questions for me?"),
            ("B", "Yes. What are the working hours, and is there any training for new staff?"),
        ], [
            mc("Lan làm chăm sóc khách hàng bao lâu rồi?", ["six years", "three years", "since 2020"], 0, "\"I've worked in customer service for six years.\"", "listening"),
            numbers(k + "1", "I've been there since 2021.", "Lan làm ở công ty điện thoại từ năm nào?", "NUMBER", ["2021"], "since 2021."),
            mc("Vì sao có khoảng trống năm 2020?", ["The hotel closed during the pandemic.", "She was travelling.", "She had a baby."], 0, "\"The hotel closed during the pandemic.\"", "listening"),
            true_false("Lan gave the angry customer a refund.", False, "Cô ấy lắng nghe, xin lỗi và tìm thợ kỹ thuật ngay trong ngày.", "listening"),
            mc("Suy luận: vì sao Lan nhắc đến email cảm ơn?", ["To show that she solved the problem well.", "Because she wants a pay rise.", "Because the customer was still angry."], 0,
               "Suy luận: khách giận lúc đầu nhưng sau đó viết thư cảm ơn → cô xử lý tốt.", "listening"),
            linked(k + "2", "I've learned a lot there.", "/aɪv lɜːrnd ə lɑːt ðer/", "learned a lot → /lɜːrn də lɑːt/."),
        ]),
        reading("Tin tuyển dụng", "Job advert: Customer Service Officer (full-time). Sunrise Travel has helped customers plan their holidays "
                "since 2010. We have grown quickly, and we now have offices in Hanoi, Da Nang and Ho Chi Minh City. We are looking for a "
                "customer service officer for our Hanoi office. You will answer calls and emails, help customers change bookings and "
                "solve problems during their trips. Requirements: at least two years of experience in customer service or tourism; good "
                "English (IELTS 5.5 or similar); good computer skills; patient and reliable. Experience with angry customers is a plus. "
                "We offer: a salary of 14-18 million dong a month, a bonus twice a year, 15 days of annual leave and free English classes. "
                "Working hours: 8 a.m. to 5 p.m., Monday to Friday, and one Saturday a month. To apply, send your CV and a short cover "
                "letter to jobs@sunrisetravel.vn by 30 June.", [
            mc("Sunrise Travel hoạt động từ năm nào?", ["2010", "2020", "2016"], 0, "\"since 2010\"", "reading"),
            mc("Ứng viên cần bao nhiêu năm kinh nghiệm?", ["at least two years", "at least five years", "no experience"], 0, "\"at least two years of experience\"", "reading"),
            true_false("The job is only from Monday to Friday.", False, "\"and one Saturday a month\"", "reading"),
            mc("Công ty tặng thêm gì cho nhân viên?", ["free English classes", "a free holiday", "a company car"], 0, "\"free English classes\"", "reading"),
            mc("Hạn nộp hồ sơ là khi nào?", ["30 June", "30 July", "15 June"], 0, "\"by 30 June\"", "reading"),
        ]),
        speaking(["I've worked in customer service for six years.", "I've been at a phone company since 2021.",
                  "Before that, I worked in a hotel for three years."]),
    ]))

# L2 Talking about your experience ---------------------------------------------------------
k = lesson("l2")
lessons.append(a2_lesson(
    "a2-w3-l2-your-experience", "Talking about your experience",
    "Trả lời nhà tuyển dụng qua điện thoại về kỹ năng và kinh nghiệm, nói thật điều mình chưa làm. Ngữ pháp: How long…? for / since; ever / never.",
    [
        pronunciation("Nối âm trong câu trả lời ngắn", "Khi kể kỹ năng: I've used it a lot → /aɪv juːz dɪ tə lɑːt/. "
                      "Since I was → /sɪn saɪ wəz/. Phụ âm cuối nối thẳng sang nguyên âm sau, không ngắt.", ["linking"], [
            linked(k + "1", "I've used it every day since April.", "/aɪv juːz dɪ ˈtevri deɪ sɪn ˈseɪprəl/", "used it every → nối liền; since April → /sɪn ˈseɪprəl/."),
            heard(k + "1", "I've worked on it for a year.", ["I've worked on it for a year.", "I worked on it for a year.", "I've walked on it for a year."], 0,
                  "worked on it → /wɜːrk tɑː nɪt/.", LINKING),
            intonation(k + "1", "How long have you used Excel?", False, "Wh- question → giọng xuống."),
            intonation(k + "2", "Have you ever used Photoshop?", True, "Yes/No question → giọng lên."),
        ]),
        vocabulary("Kỹ năng và kinh nghiệm", ["a2-skill", "a2-experienced", "a2-background", "a2-skilled", "a2-achieve", "a2-responsible",
                                              "a2-in-charge-of", "a2-employer", "a2-application", "a2-apply", "a2-full-time", "a2-part-time"], [
            mc("\"She has a background in finance\" nghĩa là gì?", ["Cô ấy có nền tảng về tài chính.", "Cô ấy ngồi sau phòng tài chính.", "Cô ấy ghét tài chính."], 0, "background = học vấn và kinh nghiệm.", "vocab:work"),
            mc("\"Experienced\" nghĩa là gì?", ["có kinh nghiệm", "đã thử", "mới vào nghề"], 0, "experienced = có nhiều kinh nghiệm.", "vocab:work"),
            mc("\"Part-time job\" là gì?", ["việc bán thời gian", "việc toàn thời gian", "việc tạm thời ở nước ngoài"], 0, "part-time = bán thời gian.", "vocab:work"),
            mc("\"Apply for a job\" nghĩa là gì?", ["nộp đơn xin việc", "nghỉ việc", "tuyển người"], 0, "apply for = xin, ứng tuyển.", "vocab:work"),
        ]),
        grammar("How long…? và since + mệnh đề",
                "How long have you + V3…? → I've used it for three years / since 2021 / since I started this job. "
                "since có thể đi với một mệnh đề quá khứ đơn: since I was at university. "
                "Câu hỏi When…? luôn dùng quá khứ đơn: When did you start?",
                "g18-perfect-vs-past", [
            fill("How long have you ___ (know) Excel?", ["known"], "know → known.", G18),
            fill("I've used this software ___ I joined the company.", ["since"], "since + mệnh đề (I joined…).", G18),
            mc("When ___ you start using it?", ["did", "have", "has"], 0, "When → quá khứ đơn.", G18),
            mc("I've known my manager ___ ten years.", ["for", "since", "ago"], 0, "Khoảng thời gian → for.", G18),
            error_correction("How long has you worked here?", 2, ["have"], "you → have: How long have you worked here?", G18),
            mc("I ___ Photoshop. But I can learn it quickly.", ["have never used", "never use", "didn't use ever"], 0, "Ôn: kinh nghiệm → have never used.", G17),
            translate("Tôi dùng phần mềm này từ năm 2020.", ["I've used this software since 2020.", "I have used this software since 2020."], "have used + since 2020.", G18),
        ]),
        listening(k, "Cuộc gọi từ công ty tuyển dụng", [
            ("A", "Hi, it's Amy from TechJobs. You applied for the office manager position, right?"),
            ("B", "Yes, that's right. Thanks for calling."),
            ("A", "I'm just checking a few things. You've used Excel for many years, right?"),
            ("B", "Yes. I've used it every day since I started my current job in 2019."),
            ("A", "Great. And your CV says you've used a program called SAP. How long have you used it?"),
            ("B", "Actually, I haven't used SAP. I think that's a mistake. I've used a similar program called MISA."),
            ("A", "Oh, I see. Thanks for being honest. Have you ever managed a team?"),
            ("B", "Yes. I was in charge of four people at my last company for two years."),
            ("A", "When did you leave that company?"),
            ("B", "In 2019. I moved to Hanoi because my husband got a job here."),
            ("A", "The client really needs someone with SAP. How quickly can you learn new software?"),
            ("B", "Quite quickly. When I joined this company, I learned MISA in two weeks."),
            ("A", "OK. I'll tell the client. They might offer you a short training course."),
            ("B", "That would be great. I'm happy to learn."),
        ], [
            mc("Chị ấy dùng Excel từ khi nào?", ["since 2019", "for two years", "since university"], 0, "\"since I started my current job in 2019\"", "listening"),
            true_false("She has used SAP before.", False, "\"Actually, I haven't used SAP.\"", "listening"),
            mc("Chị ấy đã quản lý bao nhiêu người?", ["four", "two", "fourteen"], 0, "\"I was in charge of four people\"", "listening"),
            mc("Vì sao chị ấy chuyển đến Hà Nội?", ["Her husband got a job there.", "She wanted a bigger company.", "Her parents live there."], 0, "\"because my husband got a job here\"", "listening"),
            mc("Suy luận: vì sao chị ấy kể chuyện học MISA trong hai tuần?", ["To show she can learn SAP quickly.", "To say MISA is easy.", "To refuse the job."], 0,
               "Suy luận: trả lời câu hỏi \"How quickly can you learn new software?\".", "listening"),
            linked(k + "2", "I learned it in two weeks.", "/aɪ lɜːrn dɪ tɪn tuː wiːks/", "learned it in → nối liền."),
        ]),
        reading("Hồ sơ trên mạng nghề nghiệp", "Profile: Nguyen Duc Anh, Software Tester. I have worked in software testing for five years. "
                "I started my career at a small start-up in Da Nang in 2019, where I tested mobile apps for restaurants. It was a great "
                "place to learn because I did a bit of everything. In 2021 I moved to FPT Software in Hanoi, and I have worked there since then. "
                "I have tested banking apps for clients in Japan and Singapore, and I have led a team of three junior testers for the last "
                "eighteen months. Skills: manual and automated testing, SQL, Jira, basic Python. I have used Selenium since 2022. "
                "Languages: Vietnamese (native), English (good, IELTS 6.0), Japanese (basic — I have studied it for one year). "
                "I am looking for a new role with more responsibility, ideally in an international team. I am happy to work remotely, "
                "and I can start after one month's notice.", [
            mc("Anh Đức Anh bắt đầu sự nghiệp ở đâu?", ["at a start-up in Da Nang", "at FPT Software", "at a bank"], 0, "\"I started my career at a small start-up in Da Nang in 2019\"", "reading"),
            mc("Anh ấy làm ở FPT từ khi nào?", ["since 2021", "since 2019", "for five years"], 0, "\"In 2021 I moved to FPT… and I have worked there since then.\"", "reading"),
            numbers(k + "1", "I have led a team of three junior testers.", "Anh ấy quản lý nhóm mấy người?", "NUMBER", ["3"], "three junior testers."),
            true_false("He has studied Japanese for five years.", False, "\"I have studied it for one year\"", "reading"),
            mc("Anh ấy đang tìm công việc thế nào?", ["more responsibility in an international team", "a part-time job", "a job in Da Nang"], 0, "\"a new role with more responsibility, ideally in an international team\"", "reading"),
        ]),
        speaking(["I've used Excel every day since 2019.", "Actually, I haven't used SAP.", "When I joined this company, I learned MISA in two weeks."]),
    ]))

# L3 First day at a new job ------------------------------------------------------------------
k = lesson("l3")
lessons.append(a2_lesson(
    "a2-w3-l3-first-day-at-work", "First day at a new job",
    "Ngày đầu đi làm: được dẫn đi xem văn phòng, hỏi nội quy, xử lý việc chưa đăng nhập được. Ngữ pháp: Has… yet? và quá khứ đơn cho việc vừa xảy ra sáng nay.",
    [
        pronunciation("Ngữ điệu câu hỏi nơi làm việc", "Câu hỏi Yes/No lên giọng: Is there a canteen? ↗. Câu hỏi Wh- xuống giọng: Where's the printer? ↘. "
                      "Hỏi lịch sự hơn bằng Could you…? ↗ và nối âm: Could you show me → /ˈkʊdʒə ʃoʊ mi/.", ["linking"], [
            intonation(k + "1", "Is there a canteen in this building?", True, "Yes/No → lên."),
            intonation(k + "2", "Where can I get my badge?", False, "Wh- → xuống."),
            intonation(k + "3", "Could you show me the printer?", True, "Lời nhờ lịch sự dạng Yes/No → lên."),
            linked(k + "1", "Has IT set up my account yet?", "/həz aɪ tiː ˈse tʌp maɪ əˈkaʊnt jet/", "set up my account → /ˈse tʌp/, my account nối nhẹ."),
        ]),
        vocabulary("Ngày đầu đi làm", ["a2-department", "a2-reception-desk", "a2-badge", "a2-canteen", "a2-show-around", "a2-training",
                                       "a2-staff", "a2-log-in", "a2-access", "a2-equipment", "a2-overtime", "a2-newcomer"], [
            mc("\"Let me show you around\" nghĩa là gì?", ["Để tôi dẫn bạn đi một vòng.", "Để tôi chỉ cho bạn cách làm.", "Để tôi giới thiệu bạn."], 0, "show around = dẫn đi xem.", "vocab:office"),
            mc("\"I can't log in\" nghĩa là gì?", ["Tôi không đăng nhập được.", "Tôi không vào phòng được.", "Tôi không ghi được."], 0, "log in = đăng nhập.", "vocab:office"),
            mc("\"Badge\" là gì?", ["thẻ tên / thẻ ra vào", "cặp tài liệu", "bàn làm việc"], 0, "badge = thẻ đeo.", "vocab:office"),
            mc("\"I don't have access to this folder\" nghĩa là gì?", ["Tôi không có quyền vào thư mục này.", "Tôi không tìm thấy thư mục.", "Thư mục bị xóa."], 0, "access = quyền truy cập.", "vocab:office"),
        ]),
        grammar("Đã sẵn sàng chưa? Sáng nay đã làm gì?",
                "Hỏi việc đã xong chưa: Has IT set up my laptop yet? Have you met the team yet? "
                "Kể việc đã xảy ra sáng nay (đã qua, có thời điểm): I arrived at eight and got my badge. "
                "Nói tổng thể hôm nay (chưa hết ngày): I've met five people today.",
                "g18-perfect-vs-past", [
            fill("___ IT set up your email yet?", ["Has"], "IT → Has.", G18),
            fill("I ___ (arrive) at 7:45 this morning.", ["arrived"], "Thời điểm cụ thể → arrived.", G18),
            mc("I ___ ten new names today, but I've forgotten most of them!", ["'ve learned", "learn", "was learning"], 0, "today (chưa hết) → have learned.", G18),
            mc("Lan ___ me around the office after lunch.", ["showed", "has showed", "shows"], 0, "after lunch (đã qua) → quá khứ đơn.", G18),
            error_correction("Have you meet the manager yet?", 2, ["met"], "Have + V3: met.", G17),
            reorder("Who should I ask about my password?", "Who + should + I + V…?", G18),
            translate("Tôi chưa được nhận laptop.", ["I haven't got my laptop yet.", "I haven't received my laptop yet.", "I haven't got a laptop yet."], "haven't + V3 + yet.", G17),
        ]),
        listening(k, "Buổi sáng đầu tiên", [
            ("A", "Welcome to the team! I'm Huong, the office manager. Let me show you around."),
            ("B", "Thank you. I'm Khanh. Nice to meet you."),
            ("A", "This is the marketing department, and that's the meeting room. Have you got your badge yet?"),
            ("B", "Yes, I got it at the reception desk when I arrived."),
            ("A", "Good. The canteen is on the third floor. Lunch is from twelve to one."),
            ("B", "Is the canteen free for staff?"),
            ("A", "Lunch costs thirty thousand dong. Coffee and tea are free."),
            ("B", "Great. Can I ask something? My laptop is here, but I can't log in."),
            ("A", "Has IT sent you a password yet?"),
            ("B", "No. I've checked my phone and my personal email, but there's nothing."),
            ("A", "Hmm. The IT guy, Tuan, has gone to a meeting. Let me call him."),
            ("B", "Thanks. What should I do in the meantime?"),
            ("A", "You can read the staff handbook. There's a paper copy on your desk."),
            ("B", "OK. Are there any rules I should know about?"),
            ("A", "Just two big ones. Don't eat at your desk, and always lock your computer when you leave it."),
            ("B", "Got it. Thanks, Huong."),
        ], [
            mc("Khánh nhận thẻ ở đâu?", ["at the reception desk", "from IT", "in the meeting room"], 0, "\"I got it at the reception desk when I arrived.\"", "listening"),
            mc("Căng tin ở tầng mấy?", ["the third floor", "the first floor", "the fifth floor"], 0, "\"The canteen is on the third floor.\"", "listening"),
            true_false("Coffee in the canteen is free.", True, "\"Coffee and tea are free.\"", "listening"),
            mc("Vì sao Khánh không đăng nhập được?", ["IT hasn't sent him a password.", "His laptop is broken.", "He forgot his password."], 0, "\"Has IT sent you a password yet?\" — \"No.\"", "listening"),
            mc("Suy luận: Tuấn là ai?", ["the person from IT", "the manager", "a new employee"], 0, "Suy luận: \"The IT guy, Tuan, has gone to a meeting.\"", "listening"),
            linked(k + "2", "Lunch costs thirty thousand dong.", "/lʌntʃ kɑːst ˈθɜːrti ˈθaʊzən dɑːŋ/", "costs thirty: /sts/ + /θ/ — khó, nói chậm lại."),
        ]),
        reading("Nội quy văn phòng", "Office rules for new staff. 1. Working hours are 8:30 a.m. to 5:30 p.m. If you are going to be late, "
                "message your team leader before 8:30. 2. Always wear your badge in the building. If you have lost it, tell reception "
                "immediately. 3. Do not eat at your desk. Use the canteen on the third floor or the kitchen on each floor. "
                "4. Lock your computer every time you leave your desk, even for one minute. 5. You must not install any software "
                "without permission from IT. 6. Book meeting rooms in the calendar app. If you have finished early, cancel the booking "
                "so others can use the room. 7. Keep the kitchen clean. Wash your cup, and do not leave food in the fridge on Friday "
                "evening. 8. Overtime must be approved by your manager in advance. Welcome to the company! If you have any questions, "
                "ask the office manager, Huong, on extension 104.", [
            mc("Nếu đi muộn, bạn phải làm gì?", ["message your team leader before 8:30", "call reception", "work overtime"], 0, "Rule 1.", "reading"),
            mc("Mất thẻ thì báo ai?", ["reception", "IT", "the manager"], 0, "\"tell reception immediately\"", "reading"),
            true_false("You can install software if you need it.", False, "Rule 5: phải được IT cho phép.", "reading"),
            mc("Nếu họp xong sớm thì làm gì?", ["cancel the booking", "stay in the room", "tell Huong"], 0, "Rule 6.", "reading"),
            numbers(k + "1", "Ask the office manager on extension one oh four.", "Số máy lẻ của Hương là bao nhiêu?", "NUMBER", ["104"], "extension 104."),
        ]),
        speaking(["I got my badge at the reception desk.", "I can't log in. IT hasn't sent me a password yet.", "Are there any rules I should know about?"]),
    ]))

# L4 Progress update (stand-up) -------------------------------------------------------------
k = lesson("l4")
lessons.append(a2_lesson(
    "a2-w3-l4-progress-update", "Progress update (stand-up)",
    "Báo cáo tiến độ trong buổi họp đầu ngày: hôm qua đã làm gì, đến giờ đã xong gì, việc nào bị chậm và vì sao. Ngữ pháp: quá khứ đơn (yesterday) và hiện tại hoàn thành (so far).",
    [
        pronunciation("Nối âm khi báo cáo", "Báo cáo nói nhanh, các từ nối liền: finished it → /ˈfɪnɪʃ tɪt/, sent it off → /ˈsen tɪ tɔːf/, "
                      "behind on it → /bɪˈhaɪn dɑː nɪt/. Từ quan trọng (số, hạn chót) vẫn nhấn rõ.", ["linking"], [
            linked(k + "1", "I finished it at about eight.", "/aɪ ˈfɪnɪʃ tɪ tə ˈbaʊ teɪt/", "finished it at about eight → nối liền cả câu."),
            linked(k + "2", "We're two days behind on it.", "/wɪr tuː deɪz bɪˈhaɪn dɑː nɪt/", "behind on it → /bɪˈhaɪn dɑː nɪt/."),
            heard(k + "1", "I've sent it to the client.", ["I've sent it to the client.", "I sent it to the client.", "I'll send it to the client."], 0, "I've sent it → /aɪv ˈsen tɪt/.", LINKING),
            stress(k + "1", "priority", ["pri", "or", "i", "ty"], 1, "pri-OR-i-ty: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Tiến độ công việc", ["a2-task", "a2-deadline", "a2-progress", "a2-update", "a2-schedule", "a2-on-track",
                                         "a2-fix", "a2-complete", "a2-priority", "a2-client", "a2-issue", "a2-handle-verb"], [
            mc("\"We're on track\" nghĩa là gì?", ["Chúng ta đang đúng tiến độ.", "Chúng ta đang trên đường đến.", "Chúng ta bị chậm."], 0, "on track = đúng kế hoạch.", "vocab:progress"),
            mc("\"The deadline is Friday\" nghĩa là gì?", ["Hạn chót là thứ Sáu.", "Thứ Sáu là ngày nghỉ.", "Thứ Sáu bắt đầu dự án."], 0, "deadline = hạn chót.", "vocab:progress"),
            mc("\"My top priority\" là gì?", ["việc ưu tiên hàng đầu", "việc khó nhất", "việc cuối cùng"], 0, "priority = ưu tiên.", "vocab:progress"),
            mc("\"Can you give me a quick update?\" nghĩa là gì?", ["Bạn cập nhật nhanh cho tôi được không?", "Bạn nâng cấp máy giúp tôi?", "Bạn làm nhanh lên được không?"], 0, "update = thông tin mới nhất.", "vocab:progress"),
        ]),
        grammar("Yesterday hay so far?",
                "Yesterday / last week / on Monday → quá khứ đơn: Yesterday I fixed two bugs. "
                "So far / this week / already / yet → hiện tại hoàn thành: So far we've completed 70%. I haven't finished the report yet. "
                "Kế hoạch tiếp: I'll finish it by Thursday.",
                "g18-perfect-vs-past", [
            fill("Yesterday I ___ (fix) the login problem.", ["fixed"], "Yesterday → fixed.", G18),
            fill("So far this week we ___ (complete) three tasks.", ["have completed", "'ve completed"], "So far → have completed.", G18),
            mc("I ___ the report yet because the data arrived late.", ["haven't finished", "didn't finish", "don't finish"], 0, "yet → haven't finished.", G18),
            mc("On Monday we ___ with the client.", ["met", "have met", "meet"], 0, "On Monday (đã qua) → met.", G18),
            error_correction("Last week we finish the design.", 3, ["finished"], "Last week → quá khứ đơn: finished.", G18),
            reorder("We have completed seventy percent so far.", "S + have + V3 + … + so far.", G18),
            translate("Hôm qua tôi đã gửi báo cáo cho khách hàng.", ["Yesterday I sent the report to the client.", "I sent the report to the client yesterday.", "I sent the client the report yesterday."], "Yesterday → sent.", G18),
        ]),
        listening(k, "Họp đầu ngày", [
            ("A", "Morning, everyone. Let's start. Hoa, what's your update?"),
            ("B", "Yesterday I finished the new homepage design and sent it to the client."),
            ("A", "Great. Have they replied yet?"),
            ("B", "Not yet. I'll call them this afternoon if I don't hear anything."),
            ("A", "OK. Minh, what about you?"),
            ("C", "I've fixed four bugs so far this week. But the payment page is still a problem."),
            ("A", "What's the issue?"),
            ("C", "Some customers can't pay by card. I found the problem yesterday, but I haven't fixed it yet."),
            ("A", "That's our top priority. Can you finish it today?"),
            ("C", "I think so. But I need help from the bank's IT team. I emailed them on Monday, and they haven't answered."),
            ("A", "I'll call their manager after this meeting. What about the user guide, Hoa?"),
            ("B", "We're two days behind. Duc has been ill since Tuesday, and he was writing it."),
            ("A", "OK. Can you take over his part?"),
            ("B", "Yes, I'll start tomorrow. We can finish it by Friday."),
            ("A", "Good. So we're mostly on track. Thanks, everyone."),
        ], [
            mc("Hôm qua Hoa làm gì?", ["finished the homepage design and sent it", "fixed four bugs", "wrote the user guide"], 0, "\"Yesterday I finished the new homepage design and sent it to the client.\"", "listening"),
            numbers(k + "1", "I've fixed four bugs so far this week.", "Tuần này Minh đã sửa bao nhiêu lỗi?", "NUMBER", ["4"], "four bugs."),
            true_false("Minh has already fixed the payment problem.", False, "\"I found the problem yesterday, but I haven't fixed it yet.\"", "listening"),
            mc("Vì sao hướng dẫn sử dụng bị chậm?", ["Duc has been ill since Tuesday.", "The client changed it.", "Hoa forgot."], 0, "\"Duc has been ill since Tuesday\"", "listening"),
            mc("Suy luận: người trưởng nhóm sẽ làm gì sau cuộc họp?", ["call the bank's IT manager", "write the user guide", "call the client"], 0,
               "Suy luận: \"I'll call their manager after this meeting.\"", "listening"),
        ]),
        reading("Email báo cáo tuần", "Subject: Weekly update — Booking app project. Hi Mark, here is our update for this week. Done: we have "
                "finished the new homepage design, and the client has approved it. Minh has fixed six bugs, including the problem with "
                "photos on older phones. On Wednesday we tested the app with ten real users. Most of them found it easy, but three people "
                "could not find the cancel button, so we have made it bigger. In progress: the card payment page. We found the cause of "
                "the problem on Tuesday, but we need the bank's help. Their IT team has promised to reply by Monday. Delayed: the user "
                "guide is two days behind because Duc has been ill. Hoa has taken over his part, and we expect to finish it by next "
                "Wednesday. Risks: if the bank does not reply on Monday, the launch date might change. Best regards, Thanh, Team Leader", [
            mc("Khách hàng đã làm gì với thiết kế trang chủ?", ["approved it", "changed it", "rejected it"], 0, "\"the client has approved it\"", "reading"),
            numbers(k + "2", "On Wednesday we tested the app with ten real users.", "Họ thử ứng dụng với bao nhiêu người dùng?", "NUMBER", ["10"], "ten real users."),
            mc("Vì sao họ làm nút hủy to hơn?", ["Three users couldn't find it.", "The client asked them to.", "It didn't work on old phones."], 0, "\"three people could not find the cancel button, so we have made it bigger\"", "reading"),
            true_false("The payment problem is completely solved.", False, "Đang làm: cần ngân hàng hỗ trợ.", "reading"),
            mc("Rủi ro là gì?", ["The launch date might change.", "Duc might leave.", "The client might cancel."], 0, "\"the launch date might change\"", "reading"),
        ]),
        speaking(["Yesterday I finished the homepage design.", "I've fixed four bugs so far this week.", "We're two days behind, but we can finish by Friday."]),
    ]))

# L5 Complaining about a delay -----------------------------------------------------------------
k = lesson("l5")
lessons.append(a2_lesson(
    "a2-w3-l5-complaining-about-a-delay", "Complaining about a delay",
    "Gọi nhà cung cấp phàn nàn đơn hàng chậm: đặt khi nào, đã chờ bao lâu, đề nghị giải pháp. Ngữ pháp: quá khứ đơn (ordered on…) + hiện tại hoàn thành (have waited for…).",
    [
        pronunciation("Ngữ điệu lịch sự khi phàn nàn", "Giữ giọng bình tĩnh, nhấn số và thời gian: We ORDERED them on the FIFTH. We've waited for TWO WEEKS. "
                      "Câu hỏi đề nghị lên giọng: Could you deliver them by Friday? ↗", ["linking"], [
            intonation(k + "1", "Could you deliver them by Friday?", True, "Lời đề nghị lịch sự (Yes/No) → lên."),
            intonation(k + "2", "When will they arrive?", False, "Wh- → xuống."),
            linked(k + "1", "We ordered them on the fifth.", "/wi ˈɔːrdər ðə mɑːn ðə fɪfθ/", "them on → /ðə mɑːn/."),
            heard(k + "1", "They still haven't arrived.", ["They still haven't arrived.", "They still have arrived.", "They haven't still arrived."], 0, "haven't arrived → /ˈhævən təˈraɪvd/: /t/ nối vào arrived.", LINKING),
        ]),
        vocabulary("Phàn nàn đơn hàng", ["a2-complaint", "a2-order-number", "a2-delay", "a2-deliver", "a2-apologize", "a2-solution",
                                         "a2-replace", "a2-faulty", "a2-refund", "a2-follow-up", "a2-hold-on", "a2-put-through"], [
            mc("\"Hold on, please\" nghĩa là gì?", ["Vui lòng chờ máy.", "Vui lòng cúp máy.", "Vui lòng nói to lên."], 0, "hold on = chờ một chút.", "vocab:service"),
            mc("\"I'll put you through to the manager\" nghĩa là gì?", ["Tôi sẽ nối máy cho bạn gặp quản lý.", "Tôi sẽ đưa bạn đến gặp quản lý.", "Tôi sẽ báo quản lý."], 0, "put through = nối máy.", "vocab:service"),
            mc("\"Faulty\" nghĩa là gì?", ["bị lỗi", "bị muộn", "đắt"], 0, "faulty = không hoạt động đúng.", "vocab:service"),
            mc("\"I'm calling to follow up on my complaint\" nghĩa là gì?", ["Tôi gọi để hỏi tiếp về khiếu nại.", "Tôi gọi để rút khiếu nại.", "Tôi gọi để khiếu nại lần đầu."], 0, "follow up = liên hệ lại.", "vocab:service"),
        ]),
        grammar("Đặt khi nào? Đã chờ bao lâu?",
                "Mốc trong quá khứ → quá khứ đơn: We ordered the chairs on 5 May. You promised delivery last Monday. "
                "Khoảng thời gian kéo dài đến bây giờ → hiện tại hoàn thành: We've waited for two weeks. They haven't arrived since then. "
                "Đề nghị: Could you…? Can you give us…?",
                "g18-perfect-vs-past", [
            fill("We ___ (order) twenty chairs on 5 May.", ["ordered"], "on 5 May → ordered.", G18),
            fill("We ___ (wait) for two weeks now.", ["have waited", "'ve waited"], "Đến bây giờ → have waited.", G18),
            mc("You ___ delivery last Monday, but nothing came.", ["promised", "have promised", "promise"], 0, "last Monday → promised.", G18),
            mc("I ___ three emails since then, but nobody has answered.", ["'ve sent", "sent", "send"], 0, "since then → have sent.", G18),
            error_correction("The chairs still hasn't arrived.", 3, ["haven't"], "The chairs (số nhiều) → haven't arrived.", G18),
            mc("___ you deliver them by Friday?", ["Could", "Have", "Did"], 0, "Đề nghị lịch sự → Could you…?", G18),
            translate("Chúng tôi đã chờ hơn hai tuần.", ["We've waited for more than two weeks.", "We have waited for more than two weeks.", "We have been waiting for more than two weeks."], "have waited + for.", G18),
        ]),
        listening(k, "Gọi nhà cung cấp", [
            ("A", "Good morning, OfficePlus. How can I help you?"),
            ("B", "Hi, this is Mai from Sunrise Travel. I'm calling about an order of office chairs."),
            ("A", "Can I have your order number, please?"),
            ("B", "Yes, it's OP 4472. We ordered twenty chairs on the fifth of May."),
            ("A", "Let me check. Hold on, please. Yes, I can see it. They were for delivery on the nineteenth."),
            ("B", "That's right. But it's the second of June now, and they still haven't arrived."),
            ("A", "I'm very sorry. There's been a problem at our factory."),
            ("B", "I've called twice and sent three emails since then. Nobody has replied."),
            ("A", "I apologize for that. We had a lot of staff off sick last week."),
            ("B", "I understand, but our new staff have sat on old chairs for two weeks. It isn't OK."),
            ("A", "Of course. I can deliver ten chairs tomorrow and the other ten on Friday."),
            ("B", "OK. Can you also give us a discount for the delay?"),
            ("A", "I'll need to ask my manager. Can I put you through to her?"),
            ("B", "Yes, please. And can you send me an email to confirm the delivery dates?"),
            ("A", "Certainly. You'll get it within an hour."),
        ], [
            numbers(k + "1", "We ordered twenty chairs on the fifth of May.", "Họ đặt bao nhiêu ghế?", "NUMBER", ["20"], "twenty chairs."),
            mc("Ghế hẹn giao ngày nào?", ["the nineteenth of May", "the fifth of May", "the second of June"], 0, "\"They were for delivery on the nineteenth.\"", "listening"),
            mc("Mai đã liên hệ bao nhiêu lần?", ["called twice and sent three emails", "called three times", "sent one email"], 0, "\"I've called twice and sent three emails since then.\"", "listening"),
            mc("Công ty đề nghị giao thế nào?", ["ten tomorrow and ten on Friday", "all twenty tomorrow", "all twenty next week"], 0, "\"ten chairs tomorrow and the other ten on Friday\"", "listening"),
            mc("Suy luận: ai sẽ quyết định giảm giá?", ["the supplier's manager", "Mai", "the factory"], 0, "Suy luận: \"I'll need to ask my manager.\"", "listening"),
            linked(k + "2", "Can I put you through to her?", "/kən aɪ ˈpʊ tʃuː θruː tʊ ər/", "put you → /ˈpʊtʃuː/; to her → /tʊ ər/ (mất h)."),
        ]),
        reading("Email khiếu nại", "Subject: Complaint — order OP 4472 (20 office chairs). Dear Sir or Madam, I am writing to complain about "
                "the delay to our order. We ordered twenty office chairs on 5 May, and you promised delivery on 19 May. "
                "It is now 2 June, and the chairs still have not arrived. Since 19 May, I have called your customer service twice and sent "
                "three emails, but I have not received a reply. This has caused real problems. Five new employees started work last week, "
                "and they have had to use old, broken chairs. One of them has already complained about back pain. We have bought from "
                "OfficePlus for three years, and we have always been happy with your service until now. Please deliver the chairs by "
                "Friday, 6 June, and confirm the delivery date in writing. I would also like a discount of 10% for the delay. "
                "I look forward to your reply. Yours faithfully, Tran Thi Mai, Office Manager", [
            mc("Đơn hàng hẹn giao ngày nào?", ["19 May", "5 May", "2 June"], 0, "\"you promised delivery on 19 May\"", "reading"),
            mc("Vấn đề với nhân viên mới là gì?", ["They have had to use old, broken chairs.", "They have no computers.", "They have left."], 0, "\"they have had to use old, broken chairs\"", "reading"),
            true_false("This is the first time they have bought from OfficePlus.", False, "\"We have bought from OfficePlus for three years\"", "reading"),
            numbers(k + "2", "I would also like a discount of ten percent.", "Chị Mai đề nghị giảm giá bao nhiêu phần trăm?", "NUMBER", ["10"], "10%."),
            mc("Chị Mai muốn nhận ghế trước ngày nào?", ["Friday, 6 June", "Monday, 2 June", "19 June"], 0, "\"Please deliver the chairs by Friday, 6 June\"", "reading"),
        ]),
        speaking(["We ordered twenty chairs on the fifth of May.", "We've waited for two weeks.", "Could you deliver them by Friday?"]),
    ]))

# L6 Renewing documents ---------------------------------------------------------------------
k = lesson("l6")
lessons.append(a2_lesson(
    "a2-w3-l6-renewing-documents", "Renewing documents",
    "Gia hạn hộ chiếu, giấy tờ: nói giấy tờ hết hạn khi nào, đã mang gì, thiếu gì và cách giải quyết. Ngữ pháp: expired last month / has expired; have brought.",
    [
        pronunciation("Nối âm với ngày tháng và giấy tờ", "It expired in April → /ɪ tɪkˈspaɪər dɪ ˈneɪprəl/. I've brought a copy → /aɪv brɔː tə ˈkɑːpi/. "
                      "Ngày tháng: the first of March → /ðə fɜːrs təv mɑːrtʃ/.", ["linking"], [
            linked(k + "1", "It expired at the end of April.", "/ɪ tɪkˈspaɪər də ðiː ˈen dəv ˈeɪprəl/", "expired at, end of April → nối liền."),
            linked(k + "2", "I've brought a copy of it.", "/aɪv ˈbrɔː tə ˈkɑːpi ə vɪt/", "brought a copy of it → nối liền."),
            intonation(k + "1", "Do I need a photo?", True, "Yes/No → lên."),
            stress(k + "1", "certificate", ["cer", "tif", "i", "cate"], 1, "cer-TIF-i-cate: nhấn âm thứ hai.", STRESS),
        ]),
        vocabulary("Giấy tờ", ["a2-document", "a2-id-card", "a2-driver-s-license", "a2-expire", "a2-renew", "a2-valid",
                               "a2-certificate", "a2-apply-for", "a2-date-of-birth", "a2-official", "a2-photocopy", "a2-counter"], [
            mc("\"My passport has expired\" nghĩa là gì?", ["Hộ chiếu của tôi đã hết hạn.", "Hộ chiếu của tôi bị mất.", "Hộ chiếu của tôi còn mới."], 0, "expire = hết hạn.", "vocab:documents"),
            mc("\"Renew\" nghĩa là gì?", ["gia hạn", "hủy", "làm mất"], 0, "renew = làm mới, gia hạn.", "vocab:documents"),
            mc("\"Is this ticket still valid?\" nghĩa là gì?", ["Vé này còn dùng được không?", "Vé này giá bao nhiêu?", "Vé này của ai?"], 0, "valid = còn hiệu lực.", "vocab:documents"),
            mc("\"Go to counter 4\" nghĩa là gì?", ["Đến quầy số 4.", "Đếm đến 4.", "Lên tầng 4."], 0, "counter = quầy.", "vocab:documents"),
        ]),
        grammar("Hết hạn khi nào? Đã mang gì?",
                "Thời điểm cụ thể → quá khứ đơn: My passport expired last month. Kết quả hiện tại → hiện tại hoàn thành: My passport has expired, "
                "so I can't travel. I've brought my ID card, but I haven't brought a photocopy. How long has it been…? → It's been expired since March.",
                "g18-perfect-vs-past", [
            fill("My driver's license ___ (expire) in March.", ["expired"], "in March → expired.", G18),
            mc("I can't fly next week because my passport ___.", ["has expired", "expires every year", "was expiring"], 0, "Kết quả hiện tại → has expired.", G18),
            fill("I ___ (bring) two photos, but I forgot my ID card.", ["have brought", "'ve brought", "brought"], "brought / have brought đều được ở đây.", G18),
            mc("I ___ here three times since Monday!", ["'ve been", "was", "am"], 0, "since Monday → have been.", G18),
            error_correction("I lose my ID card last week.", 1, ["lost"], "last week → quá khứ đơn: lose → lost.", G18),
            reorder("How long does it take to renew a passport?", "How long + does + it + take + to V…?", G18),
            translate("Hộ chiếu của tôi hết hạn tháng trước.", ["My passport expired last month."], "last month → expired.", G18),
        ]),
        listening(k, "Ở quầy hộ chiếu", [
            ("A", "Next, please. What can I do for you?"),
            ("B", "Hello. I'd like to renew my passport. It expired last month."),
            ("A", "OK. Have you filled in the application form?"),
            ("B", "Yes, I did it online yesterday. Here's the printout."),
            ("A", "Thank you. Do you have your old passport, your ID card and two photos?"),
            ("B", "I've brought my old passport and the photos. And here's my ID card."),
            ("A", "I also need a photocopy of your ID card. Have you brought one?"),
            ("B", "Oh no. I haven't. Nobody told me that."),
            ("A", "It's on the website, in the list of documents."),
            ("B", "Sorry, I didn't see it. Is there a photocopy shop near here?"),
            ("A", "Yes, there's one across the street, next to the bank. It opens at eight."),
            ("B", "OK. Can I keep my place in the queue?"),
            ("A", "I'll keep your form here. Come back to this counter, and you don't need a new number."),
            ("B", "Thank you so much. How long does it take to get the new passport?"),
            ("A", "About eight working days. We'll send you a message when it's ready."),
        ], [
            mc("Hộ chiếu hết hạn khi nào?", ["last month", "last week", "next month"], 0, "\"It expired last month.\"", "listening"),
            mc("Anh ấy điền đơn khi nào?", ["online yesterday", "at the counter", "last month"], 0, "\"I did it online yesterday.\"", "listening"),
            true_false("He has brought a photocopy of his ID card.", False, "\"Oh no. I haven't.\"", "listening"),
            mc("Tiệm photo ở đâu?", ["across the street, next to the bank", "inside the building", "next to the post office"], 0, "\"across the street, next to the bank\"", "listening"),
            mc("Suy luận: anh ấy có phải xếp hàng lại không?", ["No, the officer keeps his form.", "Yes, he needs a new number.", "He has to come back tomorrow."], 0,
               "Suy luận: \"Come back to this counter, and you don't need a new number.\"", "listening"),
            numbers(k + "1", "About eight working days.", "Mất khoảng bao nhiêu ngày làm việc?", "NUMBER", ["8"], "eight working days."),
        ]),
        reading("Thông báo cấp hộ chiếu", "Passport renewal: information for applicants. You can apply for a new passport online or at this office. "
                "If your passport has expired, or it will expire within six months, you should renew it before you travel. Many countries "
                "do not allow visitors with less than six months on their passport. Documents: the online form (printed), your old passport, "
                "your ID card and a photocopy of both sides, and two photos (4 x 6 cm, white background, taken in the last six months). "
                "If you have changed your name since your last passport, bring your marriage certificate. Fee: 200,000 dong. "
                "Processing time: 8 working days. You can pay an extra fee for a 3-day service. Opening hours: Monday to Friday, "
                "7:30 a.m. to 4:30 p.m. Please note: we do not accept photos taken with a phone, and children under 14 must come with "
                "a parent. If you need your passport urgently for a family emergency, ask at counter 1.", [
            mc("Khi nào nên gia hạn hộ chiếu?", ["if it will expire within six months", "every year", "only after it expires"], 0, "\"or it will expire within six months\"", "reading"),
            mc("Ảnh phải thế nào?", ["4 x 6 cm, white background", "taken with a phone", "3 x 4 cm, blue background"], 0, "\"4 x 6 cm, white background\"", "reading"),
            mc("Ai phải mang giấy đăng ký kết hôn?", ["people who have changed their name", "everyone", "children under 14"], 0, "\"If you have changed your name…\"", "reading"),
            numbers(k + "2", "The fee is two hundred thousand dong.", "Lệ phí là bao nhiêu?", "NUMBER", ["200000", "200,000"], "200,000 đồng."),
            true_false("The office is open on Saturday.", False, "\"Monday to Friday\"", "reading"),
        ]),
        speaking(["I'd like to renew my passport. It expired last month.", "I've brought my old passport and two photos.", "Is there a photocopy shop near here?"]),
    ]))

# L7 Opening a bank account ---------------------------------------------------------------------
k = lesson("l7")
lessons.append(a2_lesson(
    "a2-w3-l7-opening-a-bank-account", "Opening a bank account",
    "Mở tài khoản ngân hàng: trả lời câu hỏi, giải thích địa chỉ đã đổi, hỏi phí và thẻ. Ngữ pháp: How long have you lived…? since / for; moved in…",
    [
        pronunciation("Số tiền và nối âm ở ngân hàng", "Số lớn: 2,000,000 = two million; 50,000 = fifty thousand. Nối âm: open an account → /ˈoʊpə nə nəˈkaʊnt/, "
                      "fill in → /fɪ lɪn/.", ["linking"], [
            linked(k + "1", "I'd like to open an account.", "/aɪd laɪk tə ˈoʊpə nə nəˈkaʊnt/", "open an account → nối liền ba từ."),
            numbers(k + "1", "The minimum balance is fifty thousand dong.", "Số dư tối thiểu là bao nhiêu?", "NUMBER", ["50000", "50,000"], "fifty thousand = 50,000."),
            numbers(k + "2", "You can withdraw up to two million a day.", "Mỗi ngày rút tối đa bao nhiêu?", "NUMBER", ["2000000", "2,000,000"], "two million = 2,000,000."),
            intonation(k + "1", "Is there a monthly fee?", True, "Yes/No → lên."),
        ]),
        vocabulary("Ngân hàng", ["a2-account", "a2-balance", "a2-withdraw", "a2-deposit", "a2-transfer", "a2-atm",
                                 "a2-pin", "a2-fee", "a2-signature", "a2-savings", "a2-interest", "a2-loan"], [
            mc("\"Check your balance\" nghĩa là gì?", ["kiểm tra số dư", "kiểm tra mật khẩu", "kiểm tra khoản vay"], 0, "balance = số dư.", "vocab:bank"),
            mc("\"Withdraw money\" nghĩa là gì?", ["rút tiền", "gửi tiền", "chuyển tiền"], 0, "withdraw = rút.", "vocab:bank"),
            mc("\"Transfer\" nghĩa là gì?", ["chuyển khoản", "vay tiền", "đổi tiền"], 0, "transfer = chuyển tiền sang tài khoản khác.", "vocab:bank"),
            mc("Không bao giờ được nói cho ai biết điều gì?", ["your PIN", "your name", "your branch"], 0, "PIN = mã bí mật.", "vocab:bank"),
        ]),
        grammar("Sống ở đây bao lâu? Chuyển đến khi nào?",
                "How long have you lived at this address? → I've lived here since January / for six months. "
                "When did you move? → I moved here in January. Hai câu nói cùng một sự thật bằng hai thì khác nhau.",
                "g18-perfect-vs-past", [
            fill("I ___ (move) to this flat in January.", ["moved"], "in January → moved.", G18),
            fill("So I've lived here ___ January.", ["since"], "Mốc → since.", G18),
            mc("How long ___ you had your current job?", ["have", "did", "do"], 0, "How long have you had…?", G18),
            mc("I've had this phone number ___ six years.", ["for", "since", "in"], 0, "Khoảng → for.", G18),
            error_correction("I open my first account in 2015.", 1, ["opened"], "Có năm 2015 → quá khứ đơn: opened.", G18),
            transform("I moved here six months ago.", "Viết lại bằng for", ["I've lived here for six months.", "I have lived here for six months."], "moved … ago → have lived … for.", G18),
            translate("Tôi đã làm việc ở công ty này được hai năm.", ["I've worked at this company for two years.", "I have worked for this company for two years.", "I've worked for this company for two years."], "have worked + for.", G18),
        ]),
        listening(k, "Mở tài khoản", [
            ("A", "Good morning. How can I help you today?"),
            ("B", "Hi. I'd like to open an account. I've just started a new job, and they pay salaries into this bank."),
            ("A", "Of course. Can I see your ID card, please?"),
            ("B", "Here you are."),
            ("A", "Thank you. The address on your card is in Thai Binh, but on the form you wrote an address in Hanoi."),
            ("B", "Yes, I moved to Hanoi in January. I haven't changed my ID card yet."),
            ("A", "That's OK. How long have you lived at the Hanoi address?"),
            ("B", "Since January, so about five months. I can show you my rental contract."),
            ("A", "Perfect. That's enough. Any questions for me?"),
            ("B", "Yes. Is there a monthly fee?"),
            ("A", "Ha, yes. It's free if you get your salary here. Otherwise it's eleven thousand dong a month."),
            ("B", "Great. And when can I get my card?"),
            ("A", "Today. You choose a PIN on this machine. Never tell anyone your PIN."),
            ("B", "Can I also use the app for transfers?"),
            ("A", "Yes. Download it, log in with your phone number, and you can transfer money at any time."),
        ], [
            mc("Vì sao anh ấy mở tài khoản?", ["His new company pays salaries into this bank.", "He wants a loan.", "He is saving for a house."], 0, "\"they pay salaries into this bank\"", "listening"),
            mc("Anh ấy chuyển đến Hà Nội khi nào?", ["in January", "five years ago", "last week"], 0, "\"I moved to Hanoi in January.\"", "listening"),
            true_false("He has already changed his ID card.", False, "\"I haven't changed my ID card yet.\"", "listening"),
            numbers(k + "3", "Otherwise it's eleven thousand dong a month.", "Nếu không nhận lương qua ngân hàng, phí mỗi tháng là bao nhiêu?", "NUMBER", ["11000", "11,000"], "eleven thousand."),
            mc("Suy luận: anh ấy có phải trả phí hằng tháng không?", ["No, because he gets his salary there.", "Yes, 11,000 dong.", "Only for the card."], 0,
               "Suy luận: \"It's free if you get your salary here.\" — và lương của anh ấy trả qua ngân hàng này.", "listening"),
            linked(k + "2", "I moved to Hanoi in January.", "/aɪ muːv tə hæˈnɔɪ ɪn ˈdʒænjueri/", "Hanoi in → /hæˈnɔɪ jɪn/ (nối /j/)."),
        ]),
        reading("Quảng cáo tài khoản", "Open a Smart Account at VietBank — in 15 minutes! Have you just started a new job? Have you moved to a new "
                "city? Our Smart Account is perfect for young professionals. No monthly fee if your salary is paid into your account. "
                "Free transfers to any bank in Vietnam, 24 hours a day. Withdraw cash for free at more than 2,000 VietBank ATMs. "
                "Save money with our savings plan: 5.5% interest a year if you save for 12 months. Get 1% cash back on online shopping "
                "for your first three months. What do you need? Just your ID card or passport and a phone number. If the address on your "
                "ID card is different from your current address, bring a rental contract or a letter from your employer. "
                "Since we launched the Smart Account in 2022, more than 300,000 customers have opened one. Visit any branch or download "
                "the VietBank app today.", [
            mc("Khi nào tài khoản miễn phí hằng tháng?", ["if your salary is paid into it", "for students", "for the first year"], 0, "\"No monthly fee if your salary is paid into your account.\"", "reading"),
            numbers(k + "4", "Five point five percent interest a year.", "Lãi suất tiết kiệm là bao nhiêu phần trăm?", "NUMBER", ["5.5"], "5.5%."),
            mc("Nếu địa chỉ trên thẻ khác địa chỉ hiện tại, cần mang gì?", ["a rental contract or a letter from your employer", "a marriage certificate", "two photos"], 0, "Theo quảng cáo.", "reading"),
            true_false("The Smart Account started in 2022.", True, "\"Since we launched the Smart Account in 2022\"", "reading"),
            mc("Ưu đãi hoàn tiền kéo dài bao lâu?", ["three months", "twelve months", "one year"], 0, "\"for your first three months\"", "reading"),
        ]),
        speaking(["I'd like to open an account.", "I moved to Hanoi in January.", "I've lived at this address since January."]),
    ]))

# L8 Getting to know a colleague ------------------------------------------------------------------
k = lesson("l8")
lessons.append(a2_lesson(
    "a2-w3-l8-getting-to-know-a-colleague", "Getting to know a colleague",
    "Làm quen đồng nghiệp phòng khác: hỏi làm ở đây bao lâu, trước đây làm gì, xử lý khi quên tên. Ôn hiện tại hoàn thành, quá khứ đơn và used to.",
    [
        pronunciation("Ngữ điệu hỏi lại lịch sự", "Hỏi lại tên: Sorry, what was your name again? ↘ (Wh-). Xác nhận: It's Ngoc Anh, isn't it? ↘ (chắc chắn) — ↗ (không chắc). "
                      "Nối âm: name again → /neɪ məˈɡen/.", ["linking"], [
            intonation(k + "1", "Sorry, what was your name again?", False, "Wh- → xuống."),
            intonation(k + "2", "Have you always worked in marketing?", True, "Yes/No → lên."),
            linked(k + "1", "Can you remind me of your name?", "/kən jə rɪˈmaɪn mi ə vjər neɪm/", "me of your → nối liền /mi ə vjər/."),
            heard(k + "1", "I joined in April.", ["I joined in April.", "I join in April.", "I joined it in April."], 0, "joined in April → /dʒɔɪn dɪ ˈneɪprəl/.", LINKING),
        ]),
        vocabulary("Làm quen đồng nghiệp", ["a2-join", "a2-role", "a2-teammate", "a2-work-closely-with", "a2-background", "a2-department",
                                            "a2-get-on-with", "a2-make-friends", "a2-outgoing", "a2-easy-going", "a2-talkative", "a2-introduce-yourself"], [
            mc("\"What's your role?\" hỏi gì?", ["vai trò / công việc của bạn", "bạn đến từ đâu", "bạn mấy tuổi"], 0, "role = vai trò.", "vocab:colleagues"),
            mc("\"I work closely with the design team\" nghĩa là gì?", ["Tôi làm việc chặt chẽ với nhóm thiết kế.", "Tôi ngồi gần nhóm thiết kế.", "Tôi quản lý nhóm thiết kế."], 0, "work closely with = phối hợp chặt.", "vocab:colleagues"),
            mc("Người cởi mở, thích gặp gỡ là người thế nào?", ["outgoing", "talkative", "easy-going"], 0, "outgoing = hướng ngoại.", "vocab:colleagues"),
            mc("\"When did you join?\" hỏi gì?", ["Bạn vào công ty khi nào?", "Bạn tham gia nhóm nào?", "Bạn nghỉ việc khi nào?"], 0, "join = vào làm, gia nhập.", "vocab:colleagues"),
        ]),
        grammar("Ôn: hồi trước, đến nay, khi nào",
                "Hồi trước (thói quen cũ): I used to work in sales. Khi nào: When did you join? — I joined in 2020. "
                "Đến nay: How long have you worked here? — For four years / since 2020. Kinh nghiệm: Have you ever worked abroad?",
                "g18-perfect-vs-past", [
            fill("When ___ you join the company?", ["did"], "When → did.", G18),
            fill("I ___ ___ work in sales, but now I'm in marketing. (từng)", ["used to"], "Ôn used to.", G16),
            mc("I've worked here ___ 2020.", ["since", "for", "from"], 0, "Mốc → since.", G18),
            mc("Have you ___ worked abroad?", ["ever", "yet", "since"], 0, "Ôn: kinh nghiệm → ever.", G17),
            error_correction("She join the team two months ago.", 1, ["joined"], "ago → quá khứ đơn: joined.", G18),
            reorder("How long have you been in this department?", "How long + have you been…?", G18),
            translate("Chị ấy vào công ty năm 2019.", ["She joined the company in 2019."], "in 2019 → joined.", G18),
        ]),
        listening(k, "Bữa trưa với đồng nghiệp", [
            ("A", "Hi again! We met at the training last month, remember?"),
            ("B", "Yes, of course! Sorry, can you remind me of your name?"),
            ("A", "Ngoc Anh. Don't worry, I forget names all the time too."),
            ("B", "Thanks. I'm Long, from the sales team. How long have you worked here?"),
            ("A", "Four years. I joined in 2020, just before the pandemic."),
            ("B", "Have you always been in finance?"),
            ("A", "No. I used to work in a bank. I was a cashier for three years. Then I moved to an office job."),
            ("B", "Do you miss the bank?"),
            ("A", "Not really. I used to stand all day. Now I sit all day, which isn't great either!"),
            ("B", "Ha! I've been here since March. Before that I sold cars for a Japanese company."),
            ("A", "Really? So you know a lot about cars."),
            ("B", "Yes, but I don't have one. I ride a motorbike, like everyone else."),
            ("A", "Do you get on well with your team?"),
            ("B", "Very well. They're very easy-going. We have lunch together every Friday."),
            ("A", "Nice. Maybe our teams can have lunch together one day."),
        ], [
            mc("Họ đã gặp nhau ở đâu trước đó?", ["at the training last month", "at a party", "in the canteen"], 0, "\"We met at the training last month\"", "listening"),
            numbers(k + "1", "I joined in 2020, just before the pandemic.", "Ngọc Anh vào công ty năm nào?", "NUMBER", ["2020"], "joined in 2020."),
            mc("Trước đây Ngọc Anh làm gì?", ["a bank cashier", "a car salesperson", "a teacher"], 0, "\"I used to work in a bank. I was a cashier\"", "listening"),
            mc("Long làm ở công ty từ khi nào?", ["since March", "for four years", "since 2020"], 0, "\"I've been here since March.\"", "listening"),
            mc("Suy luận: Ngọc Anh nghĩ gì về công việc văn phòng?", ["It has problems too, like sitting all day.", "It's perfect.", "She hates it."], 0,
               "Suy luận: \"Now I sit all day, which isn't great either!\"", "listening"),
            linked(k + "2", "I used to work in a bank.", "/aɪ ˈjuːstə wɜːr kɪ nə bæŋk/", "work in a bank → nối liền."),
        ]),
        reading("Bản tin nội bộ: gặp gỡ đồng nghiệp", "Meet our people: Ngoc Anh, Finance. This month we talked to Ngoc Anh, who has worked in our "
                "finance team since 2020. Before she joined us, she used to work as a cashier at a bank in Hai Phong. \"I learned a lot about "
                "money there, but I wanted a job where I could use my head more,\" she says. In her four years here, Ngoc Anh has helped "
                "to move all our invoices online, and she has trained more than thirty new employees on the payment system. Outside work, "
                "she has run two half-marathons, and she is training for her first full marathon in December. She has also started a "
                "lunchtime running club, which meets every Wednesday at 12:15 by the lake. \"Anyone can join, even complete beginners,\" "
                "she says. Her advice for new staff? \"Ask questions. Nobody remembers everything in their first month, and that includes names!\"", [
            mc("Ngọc Anh vào nhóm tài chính từ khi nào?", ["2020", "2016", "December"], 0, "\"since 2020\"", "reading"),
            mc("Vì sao chị ấy rời ngân hàng?", ["She wanted to use her head more.", "The bank closed.", "She moved to Hanoi."], 0, "\"I wanted a job where I could use my head more\"", "reading"),
            numbers(k + "2", "She has trained more than thirty new employees.", "Chị ấy đã hướng dẫn hơn bao nhiêu nhân viên mới?", "NUMBER", ["30"], "more than thirty."),
            true_false("Ngoc Anh has already run a full marathon.", False, "Mới chạy hai nửa marathon, đang tập cho marathon đầu tiên.", "reading"),
            mc("Câu lạc bộ chạy gặp nhau khi nào?", ["every Wednesday at 12:15", "every Friday morning", "every evening"], 0, "\"meets every Wednesday at 12:15\"", "reading"),
        ]),
        speaking(["Sorry, can you remind me of your name?", "How long have you worked here?", "I used to work in a bank."]),
    ]))

# L9 Performance review ------------------------------------------------------------------------
k = lesson("l9")
lessons.append(a2_lesson(
    "a2-w3-l9-performance-review", "Performance review",
    "Buổi đánh giá công việc: đã đạt được gì, giải thích một lần trễ hạn, đặt mục tiêu mới. Ôn tập G18: hiện tại hoàn thành và quá khứ đơn.",
    [
        pronunciation("Tự tin khi nói thành tích", "Nhấn từ quan trọng và số liệu: I've INCREASED SALES by TWENTY percent. Nối âm: I've achieved all → /aɪv əˈtʃiːv dɔːl/. "
                      "Câu hỏi của quản lý thường là Wh- và xuống giọng.", ["linking"], [
            linked(k + "1", "I've achieved all my targets.", "/aɪv əˈtʃiːv dɔːl maɪ ˈtɑːrɡɪts/", "achieved all → /əˈtʃiːv dɔːl/."),
            numbers(k + "1", "I've increased sales by twenty percent.", "Doanh số tăng bao nhiêu phần trăm?", "NUMBER", ["20"], "twenty percent."),
            intonation(k + "1", "What have you achieved this year?", False, "Wh- → xuống."),
            stress(k + "1", "performance", ["per", "for", "mance"], 1, "per-FOR-mance: nhấn âm giữa.", STRESS),
        ]),
        vocabulary("Đánh giá công việc", ["a2-performance", "a2-review", "a2-feedback", "a2-improve", "a2-target", "a2-promotion",
                                          "a2-pay-rise", "a2-effort", "a2-successful", "a2-achieve", "a2-deadline", "a2-priority"], [
            mc("\"Performance review\" là gì?", ["buổi đánh giá công việc", "buổi biểu diễn", "buổi phỏng vấn"], 0, "performance review = đánh giá hiệu quả làm việc.", "vocab:review"),
            mc("\"Thanks for the feedback\" nghĩa là gì?", ["Cảm ơn vì đã góp ý.", "Cảm ơn vì bữa ăn.", "Cảm ơn vì đã giúp."], 0, "feedback = nhận xét, góp ý.", "vocab:review"),
            mc("\"We met our target\" nghĩa là gì?", ["Chúng tôi đã đạt chỉ tiêu.", "Chúng tôi gặp mục tiêu.", "Chúng tôi lỡ chỉ tiêu."], 0, "meet a target = đạt chỉ tiêu.", "vocab:review"),
            mc("\"Ask for a pay rise\" nghĩa là gì?", ["xin tăng lương", "xin nghỉ phép", "xin thăng chức"], 0, "pay rise = tăng lương.", "vocab:review"),
        ]),
        grammar("Ôn tập: kết quả đến nay và sự việc cụ thể",
                "Kết quả trong cả giai đoạn (this year, in the last six months, so far): I've completed three projects. "
                "Một sự việc cụ thể đã qua: In March I missed a deadline because the data arrived late. "
                "Kể từ đó: Since then, I've checked the schedule every Monday.",
                "g18-perfect-vs-past", [
            fill("In the last six months I ___ (complete) three projects.", ["have completed", "'ve completed"], "Cả giai đoạn đến nay → have completed.", G18),
            fill("In March I ___ (miss) an important deadline.", ["missed"], "In March → missed.", G18),
            mc("Since then, I ___ every deadline.", ["'ve met", "met", "meet"], 0, "Since then → have met.", G18),
            mc("Last year we ___ our sales target.", ["didn't meet", "haven't met", "don't meet"], 0, "Last year → didn't meet.", G18),
            error_correction("I have improved my English since I start the course.", 7, ["started"], "since + mệnh đề quá khứ đơn: started.", G18),
            reorder("What have you achieved since your last review?", "What + have you + V3 + since…?", G18),
            translate("Từ tháng Năm tôi đã học hai khóa học online.", ["I've taken two online courses since May.", "I have done two online courses since May.", "Since May I've taken two online courses."], "have taken + since May.", G18),
        ]),
        listening(k, "Đánh giá sáu tháng", [
            ("A", "Thanks for coming, Trang. Let's talk about your last six months. What have you achieved?"),
            ("B", "I've completed three projects for our biggest client, and I've trained two new team members."),
            ("A", "Yes, the client has sent very good feedback about you. Well done."),
            ("B", "Thank you. I've also started an online course in data analysis."),
            ("A", "Good. Now, there was one problem. In April you missed the deadline for the sales report."),
            ("B", "Yes, I remember. The data from the regional offices arrived four days late, and I didn't tell you early enough."),
            ("A", "That's the important part. What have you changed since then?"),
            ("B", "Now I check the data on the first day, and I tell you immediately if something is missing. I haven't missed a deadline since then."),
            ("A", "That's right. I've noticed that. So, what are your goals for the next six months?"),
            ("B", "I'd like to lead a small project on my own. And I want to finish the data course."),
            ("A", "I think that's possible. We're starting a new project in September. I'll consider you for it."),
            ("B", "That would be great. Can I also ask about a pay rise?"),
            ("A", "Salaries are reviewed in December. If the new project goes well, I'll support you."),
        ], [
            mc("Trang đã hoàn thành bao nhiêu dự án?", ["three", "two", "four"], 0, "\"I've completed three projects\"", "listening"),
            mc("Chuyện gì xảy ra hồi tháng Tư?", ["She missed the deadline for the sales report.", "She got a promotion.", "She started a course."], 0, "\"In April you missed the deadline\"", "listening"),
            mc("Lý do trễ hạn là gì?", ["The data arrived four days late.", "She was ill.", "The client changed the report."], 0, "\"The data… arrived four days late\"", "listening"),
            true_false("Trang has missed another deadline since April.", False, "\"I haven't missed a deadline since then.\"", "listening"),
            mc("Suy luận: Trang có được tăng lương ngay không?", ["Not now; maybe in December if the project goes well.", "Yes, from next month.", "No, never."], 0,
               "Suy luận: \"Salaries are reviewed in December. If the new project goes well, I'll support you.\"", "listening"),
            linked(k + "2", "I haven't missed a deadline since then.", "/aɪ ˈhævən mɪs tə ˈdedlaɪn sɪns ðen/", "missed a → /mɪs tə/: -ed nối vào 'a'."),
        ]),
        reading("Tin nhắn sau buổi đánh giá", "Hi Duc, thanks for the review meeting today. Here is a short summary, as you asked. Achievements since "
                "January: I have completed three projects for Sunrise Travel, and the client has renewed its contract for another year. "
                "I have trained two new team members, Hai and Mai, and both have passed their probation. I have started an online course "
                "in data analysis and finished four of the eight modules. Problem: in April I missed the deadline for the regional sales "
                "report. Since then I have changed how I work: I check all the data on the first day, and I tell you at once if anything "
                "is missing. Goals until December: lead the new booking app project from September, finish the data course, and improve "
                "my presentation skills. Please let me know if I have forgotten anything. Thanks again for your support and your honest "
                "feedback. I will send you my project plan for September next week. Best, Trang", [
            mc("Khách hàng Sunrise Travel đã làm gì?", ["renewed its contract for another year", "complained about Trang", "cancelled the project"], 0, "\"the client has renewed its contract\"", "reading"),
            mc("Trang đã học xong mấy phần của khóa học?", ["four of the eight modules", "all eight modules", "two modules"], 0, "\"finished four of the eight modules\"", "reading"),
            true_false("Hai and Mai have passed their probation.", True, "\"both have passed their probation\"", "reading"),
            mc("Từ tháng Tư, Trang thay đổi cách làm thế nào?", ["She checks all the data on the first day.", "She works at weekends.", "She asks Duc to check the data."], 0, "Theo tin nhắn.", "reading"),
            mc("Mục tiêu nào KHÔNG có trong danh sách?", ["get a pay rise", "lead the booking app project", "improve presentation skills"], 0, "Tin nhắn không nhắc đến tăng lương.", "reading"),
        ]),
        speaking(["I've completed three projects this year.", "In April I missed a deadline because the data arrived late.", "I haven't missed a deadline since then."]),
    ]))

# Checkpoint lesson (week review) ----------------------------------------------------
k = lesson("rv")
lessons.append({
    "slug": "a2-w3-review", "title": "Week 3 review", "estimatedMinutes": 30,
    "description": "Ôn tập tuần 3: hiện tại hoàn thành hay quá khứ đơn, for / since, How long…?; phỏng vấn, báo cáo tiến độ, giấy tờ và ngân hàng.",
    "activities": [{
        "slug": "checkpoint", "type": "CHECKPOINT", "title": "Kiểm tra cuối tuần 3",
        "instructionsVi": "15 câu ngẫu nhiên từ các bài trong tuần, rồi một cuộc hội thoại với AI (không có gợi ý, có một trục trặc cần xử lý). "
                          "Cần 70 điểm và hoàn thành nhiệm vụ nói để mở tuần 4 (85 điểm nếu làm sớm để vượt tuần).",
        "scenarioSlug": "a2-w3-checkpoint",
        "content": {"fromActivityTypes": ["GRAMMAR", "LISTENING", "PRONUNCIATION"], "itemCount": 15, "speaking": True},
        "exercises": [
            fill("I've known Minh ___ we were at university.", ["since"], "since + mệnh đề.", G18),
            fill("She has worked here ___ ten years.", ["for"], "Khoảng → for.", G18),
            mc("I ___ my job in 2022.", ["changed", "have changed", "change"], 0, "in 2022 → changed.", G18),
            mc("How long ___ you had this phone?", ["have", "did", "are"], 0, "How long have you had…?", G18),
            mc("When ___ she leave the company?", ["did", "has", "have"], 0, "When → did.", G18),
            fill("We ___ (not finish) the report yet.", ["haven't finished", "have not finished"], "yet → haven't finished.", G18),
            error_correction("I buy this laptop last year.", 1, ["bought"], "last year → quá khứ đơn: bought.", G18),
            error_correction("He has lived here since five years.", 4, ["for"], "Khoảng → for.", G18),
            reorder("How long have you worked in this department?", "How long + have you + V3…?", G18),
            translate("Tôi sống ở Hà Nội từ năm 2018.", ["I've lived in Hanoi since 2018.", "I have lived in Hanoi since 2018."], "have lived + since.", G18),
            intonation(k + "1", "When did you start?", False, "Wh- → xuống."),
            linked(k + "1", "I moved here in April.", "/aɪ muːv hɪr ɪn ˈeɪprəl/", "here in April → /hɪ rɪ ˈneɪprəl/."),
        ],
    }],
})

# AI role-play (Task D13): one scenario per situation lesson.
ROLE_PLAYS = {
    "a2-w3-l1-job-interview": "a2-w3-job-interview",
    "a2-w3-l2-your-experience": "a2-w3-your-experience",
    "a2-w3-l3-first-day-at-work": "a2-w3-first-day-at-work",
    "a2-w3-l4-progress-update": "a2-w3-progress-update",
    "a2-w3-l5-complaining-about-a-delay": "a2-w3-complaining-about-a-delay",
    "a2-w3-l6-renewing-documents": "a2-w3-renewing-documents",
    "a2-w3-l7-opening-a-bank-account": "a2-w3-opening-a-bank-account",
    "a2-w3-l8-getting-to-know-a-colleague": "a2-w3-getting-to-know-a-colleague",
    "a2-w3-l9-performance-review": "a2-w3-performance-review",
}

finish(lessons, {
    "slug": "a2-week-3", "title": "Week 3 · Work", "track": "CORE", "orderIndex": 3,
    "description": "Phỏng vấn xin việc, kinh nghiệm làm việc, ngày đầu đi làm, báo cáo tiến độ, phàn nàn với nhà cung cấp, gia hạn giấy tờ, "
                   "mở tài khoản ngân hàng, làm quen đồng nghiệp và đánh giá công việc. Ngữ pháp: hiện tại hoàn thành hay quá khứ đơn, for / since.",
    "icon": "briefcase-business", "emoji": "💼", "color": "amber",
}, ROLE_PLAYS)
