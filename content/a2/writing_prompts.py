"""A2 writing prompts (spec §2.4: 8-12 sentences, 80-120 words; email,
message or short story with a frame). Filled week by week (Tasks D14-D17,
D22-D25); lesson_kit adds each prompt to the lesson named by "lesson".
"""
import importlib.util
import os

_A1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "a1", "writing_prompts.py")
_spec = importlib.util.spec_from_file_location("a1_writing_prompts", _A1)
_a1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_a1)

PROMPTS = {
    # Week 1 · Past and Stories (G15 past continuous, G16 used to)
    "w1-my-childhood": {
        "lesson": "a2-w1-l1-your-childhood",
        "title": "Viết: Tuổi thơ của tôi",
        "promptVi": "Viết một bài ngắn về tuổi thơ của bạn: bạn lớn lên ở đâu, hồi đó thường làm gì, điều gì khác bây giờ.",
        "promptEn": "Write about your childhood: where you grew up, what you used to do and what is different now.",
        "frame": ["I grew up in ...", "When I was a child, I used to ...", "I didn't use to ...", "My favourite ... was ...",
                  "Now ...", "I miss ... because ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g16-used-to", "g8-past-simple"],
        "targetVocabulary": ["a2-childhood", "a2-grow-up", "a2-used-to", "a2-neighborhood"],
        "modelAnswer": "I grew up in a small town near Thai Nguyen. My parents worked in a tea factory, so I used to stay with my grandmother after school. "
                       "She used to cook my favourite soup every Friday. I didn't use to like school, but I loved the long summer holidays. "
                       "My friends and I used to swim in the river and climb trees. We didn't have a TV, so we played outside until it was dark. "
                       "When I was twelve, we moved to Hanoi. Now I live in a flat, and I spend a lot of time on my phone. "
                       "I miss the river because it was quiet and green.",
    },
    "w1-what-happened": {
        "lesson": "a2-w1-l2-telling-what-happened",
        "title": "Viết: Email giải thích vì sao đến muộn",
        "promptVi": "Viết email cho quản lý giải thích vì sao bạn đến muộn hoặc lỡ cuộc họp: bạn đang làm gì thì chuyện gì xảy ra, bạn đã xử lý thế nào.",
        "promptEn": "Write an email to your manager to explain why you were late.",
        "frame": ["Dear ...,", "I am writing to explain why ...", "I was ...ing when ...", "While I was ..., ...",
                  "At first, I ...", "In the end, ...", "I will ... next time.", "Best regards,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g15-past-continuous", "g8-past-simple"],
        "targetVocabulary": ["a2-suddenly", "a2-at-first", "a2-in-the-end", "a2-unfortunately"],
        "modelAnswer": "Dear Mr Long, I am writing to explain why I missed the meeting this morning. I was driving to work when I saw a small accident on Kim Ma Street. "
                       "An old man was lying on the road next to his bicycle. At first, nobody stopped, so I helped him and called an ambulance. "
                       "While we were waiting, I tried to call you, but my phone had no signal. In the end, the ambulance arrived after forty minutes. "
                       "Unfortunately, I arrived at the office at ten. I am sorry for the problem. I will read the meeting notes and send my report today. "
                       "Best regards, Hai",
    },
    "w1-holiday": {
        "lesson": "a2-w1-l3-describing-a-holiday",
        "title": "Viết: Một kỳ nghỉ đáng nhớ",
        "promptVi": "Kể về một kỳ nghỉ đáng nhớ: đi đâu, với ai, thời tiết, một chuyện bất ngờ đã xảy ra và cảm nhận của bạn.",
        "promptEn": "Write about a memorable holiday and one surprising thing that happened.",
        "frame": ["Last ..., I went to ... with ...", "When we arrived, it was ...ing.", "We stayed in ...", "One day, we were ...ing when ...",
                  "It was ...", "I'd like to go back because ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g15-past-continuous", "g8-past-simple"],
        "targetVocabulary": ["a2-sightseeing", "a2-explore", "a2-amazing", "a2-memorable"],
        "modelAnswer": "Last summer, I went to Da Lat with my two best friends. When we arrived, it was raining and very cold. "
                       "We stayed in a small hotel with a beautiful garden. On the second day the sun was shining, so we rented motorbikes and explored the lakes. "
                       "We were taking photos at a flower farm when an old woman invited us into her house for tea. "
                       "She told us stories about the city fifty years ago. It was the most memorable part of the trip. "
                       "In the evening we went to the night market and ate grilled corn. I'd like to go back because the people were so friendly.",
    },
    "w1-my-last-job": {
        "lesson": "a2-w1-l5-your-last-job",
        "title": "Viết: Công việc trước đây của tôi",
        "promptVi": "Viết về công việc trước đây (hoặc việc làm thêm): công ty, bạn từng làm gì hằng ngày, phụ trách gì, vì sao nghỉ và học được gì.",
        "promptEn": "Write about your last job: what you used to do, what you were responsible for and why you left.",
        "frame": ["I used to work for/at ...", "I was a/an ...", "Every day, I used to ...", "I was responsible for ...",
                  "I didn't use to ...", "I left because ...", "I learned how to ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g16-used-to", "g8-past-simple"],
        "targetVocabulary": ["a2-responsible", "a2-in-charge-of", "a2-quit", "a2-salary"],
        "modelAnswer": "I used to work for a small travel company in Hue. I was a tour guide for two years. "
                       "Every day, I used to meet tourists at their hotel and show them the old city. "
                       "I was responsible for the tickets, the lunch and the bus. In the high season, I was also in charge of two new guides. "
                       "I didn't use to earn much, but tourists often gave me tips. "
                       "I quit in 2022 because the company closed after the pandemic. I learned how to speak to people from many countries. "
                       "Now I want to use these skills in customer service.",
    },
    "w1-funny-story": {
        "lesson": "a2-w1-l7-a-funny-story",
        "title": "Viết: Một chuyện vui (hoặc xấu hổ)",
        "promptVi": "Kể một chuyện vui hoặc xấu hổ đã xảy ra với bạn: bối cảnh, chuyện gì xảy ra, mọi người phản ứng thế nào và kết thúc ra sao.",
        "promptEn": "Tell a funny or embarrassing story that happened to you.",
        "frame": ["It happened when I was ...", "I was ...ing when suddenly ...", "At first, I ...", "Then ...",
                  "Everyone was ...ing.", "In the end, ...", "Now I ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g15-past-continuous", "g16-used-to"],
        "targetVocabulary": ["a2-embarrassed", "a2-suddenly", "a2-at-first", "a2-in-the-end"],
        "modelAnswer": "It happened two years ago at my sister's birthday party. I was singing karaoke with my friends when suddenly the electricity went off. "
                       "It was completely dark, and I was still singing! At first, nobody said anything. "
                       "Then my little nephew turned on his phone light and pointed it at me. Everyone was laughing, and I was so embarrassed. "
                       "In the end, we sang without music for the rest of the evening. It was the best part of the party. "
                       "Now my family asks me to sing in the dark every year.",
    },

    # Week 2 · Experiences (G17 present perfect: ever / never, just / already / yet)
    "w2-travel-experiences": {
        "lesson": "a2-w2-l1-travel-experiences",
        "title": "Viết: Những nơi tôi đã đến",
        "promptVi": "Viết về kinh nghiệm du lịch của bạn: những nơi đã đến, những việc chưa bao giờ làm, và một chuyến đi cụ thể (khi nào, làm gì).",
        "promptEn": "Write about places you have been to and things you have never done, with details of one trip.",
        "frame": ["I've been to ...", "I've never ...", "The best place I've visited is ...", "I went there in ...",
                  "We ... and ...", "I'd like to go to ... because I've never ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g17-present-perfect", "g8-past-simple"],
        "targetVocabulary": ["a2-experience", "a2-abroad", "a2-destination", "a2-explore"],
        "modelAnswer": "I haven't travelled abroad much, but I've been to many places in Vietnam. I've been to Sa Pa, Hue and Phu Quoc. "
                       "I've never seen snow, and I've never flown on a long flight. The best place I've visited is Ha Giang. "
                       "I went there in 2022 with my brother. We rented motorbikes and rode through the mountains for four days. "
                       "We stayed with a local family and ate dinner with them every evening. It was cold, but the views were amazing. "
                       "Next year I'd like to go to Japan because I've never seen cherry blossoms.",
    },
    "w2-big-news": {
        "lesson": "a2-w2-l2-sharing-news",
        "title": "Viết: Tin nhắn báo tin vui",
        "promptVi": "Viết tin nhắn cho bạn bè hoặc gia đình kể một tin mới của bạn (việc mới, nhà mới, khóa học…): việc gì vừa xảy ra, đã làm gì, chưa làm gì.",
        "promptEn": "Write a message to share some news: what has just happened, what you have already done and what you haven't done yet.",
        "frame": ["Guess what! I've just ...", "It happened ...", "I've already ...", "I haven't ... yet.",
                  "I'm so ...", "Let's ... to celebrate!"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g17-present-perfect", "g8-past-simple"],
        "targetVocabulary": ["a2-recently", "a2-delighted", "a2-promotion", "a2-congratulations"],
        "modelAnswer": "Hi everyone! Guess what? I've just passed my IELTS exam! I got the results this morning, and my score is 6.5. "
                       "I've studied for this exam for almost a year, so I'm delighted. I've already told my parents, and my mum cried a little. "
                       "I haven't told my manager yet, because she is on holiday. Now I can apply for the master's course in Australia. "
                       "I've already downloaded the application form, but I haven't filled it in yet. "
                       "Let's have dinner on Saturday to celebrate! I'll pay this time.",
    },
    "w2-film-review": {
        "lesson": "a2-w2-l4-films-and-books",
        "title": "Viết: Giới thiệu một bộ phim hoặc cuốn sách",
        "promptVi": "Viết một bài đánh giá ngắn về một bộ phim hoặc cuốn sách bạn đã xem / đọc: nội dung, nhân vật, điều bạn thích và không thích, có nên xem không.",
        "promptEn": "Write a short review of a film or book you have seen or read.",
        "frame": ["I've just watched / read ...", "It's a ... about ...", "The main character is ...", "I liked ... because ...",
                  "I didn't like ...", "Have you seen / read it yet? I recommend it to ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g17-present-perfect", "g8-past-simple"],
        "targetVocabulary": ["a2-plot", "a2-character", "a2-ending", "a2-recommend"],
        "modelAnswer": "I've just watched the Korean series Crash Landing on You. It's a love story about a rich South Korean woman and a North Korean soldier. "
                       "One day, she has an accident and lands in North Korea. The main character is funny, brave and very stubborn. "
                       "I liked the plot because it was different from other love stories. The actors were excellent, and the music was beautiful. "
                       "I didn't like the ending very much, because it was too fast. I've watched all sixteen episodes in two weeks! "
                       "Have you seen it yet? I recommend it to anyone who likes romantic comedies.",
    },
    "w2-hotel-complaint": {
        "lesson": "a2-w2-l7-hotel-problems",
        "title": "Viết: Email phàn nàn với khách sạn",
        "promptVi": "Viết email cho quản lý khách sạn về những vấn đề trong kỳ nghỉ: chuyện gì đã xảy ra, điều gì tốt, bạn muốn khách sạn làm gì.",
        "promptEn": "Write an email to a hotel manager about problems during your stay.",
        "frame": ["Dear Manager,", "I stayed at your hotel from ... to ...", "When we arrived, ...", "The ... has / hasn't ...",
                  "However, ... was excellent.", "Could you ...?", "Yours faithfully,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g17-present-perfect", "g15-past-continuous"],
        "targetVocabulary": ["a2-complain", "a2-reservation", "a2-facilities", "a2-receptionist"],
        "modelAnswer": "Dear Manager, I stayed at your hotel from 10 to 12 May with my family. I am writing to tell you about some problems. "
                       "When we arrived, our room wasn't ready, and we waited for two hours. "
                       "On the first night, the people next door were singing until two in the morning. We called reception, but nothing changed. "
                       "Also, I have checked my bank account, and you have charged me twice for breakfast. "
                       "However, the receptionist was very kind, and the pool was excellent. "
                       "Could you check the payment and send me a refund? Yours faithfully, Le Van Nam",
    },
    "w2-message-home": {
        "lesson": "a2-w2-l9-video-call-with-family",
        "title": "Viết: Tin nhắn gửi gia đình",
        "promptVi": "Viết tin nhắn cho gia đình khi bạn đang ở xa: tuần này bạn đã làm gì, chưa làm được gì, hỏi thăm mọi người và kế hoạch về nhà.",
        "promptEn": "Write a message to your family about your week and your plans to visit.",
        "frame": ["Hi Mum and Dad!", "This week I've ...", "Yesterday I ...", "I haven't ... yet, but ...",
                  "Have you ... yet?", "I miss ...", "I'll come home ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g17-present-perfect", "g8-past-simple"],
        "targetVocabulary": ["a2-homesick", "a2-lately", "a2-keep-in-touch", "a2-video-call"],
        "modelAnswer": "Hi Mum and Dad! Sorry I haven't called lately. This week has been very busy. I've finished my training, and I've started my first real project. "
                       "Yesterday I went to a Vietnamese market and bought some fish sauce, so I can cook at home now. "
                       "I haven't made many friends yet, but my flatmate is very kind. "
                       "Have you fixed the roof yet? How is Grandma's leg? I miss your cooking, and I feel a bit homesick sometimes. "
                       "I've already booked my ticket for Tet. I'll come home on the twentieth. Let's have a video call on Sunday!",
    },

    # Week 3 · Work (G18 present perfect or past simple, for / since)
    "w3-cover-letter": {
        "lesson": "a2-w3-l1-job-interview",
        "title": "Viết: Email ứng tuyển",
        "promptVi": "Viết email ứng tuyển một vị trí bạn thích: bạn đã làm việc bao lâu, ở đâu, đã làm được gì, vì sao phù hợp.",
        "promptEn": "Write a short email to apply for a job.",
        "frame": ["Dear ...,", "I am writing to apply for the position of ...", "I have worked as ... for ... / since ...",
                  "Before that, I worked at ...", "I have ...", "I am ... and ...", "I look forward to hearing from you."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g18-perfect-vs-past", "g17-present-perfect"],
        "targetVocabulary": ["a2-position", "a2-experienced", "a2-skill", "a2-look-forward-to"],
        "modelAnswer": "Dear Ms Chen, I am writing to apply for the position of customer service officer. "
                       "I have worked in customer service for six years. I have been at VietPhone since 2021, where I answer calls and emails in English. "
                       "Before that, I worked at a hotel in Da Nang for three years. "
                       "I have dealt with many difficult customers, and last year I won the company's Best Service award. "
                       "I am patient, reliable and good with computers. I have attached my CV. I look forward to hearing from you. "
                       "Yours sincerely, Nguyen Thi Lan",
    },
    "w3-weekly-update": {
        "lesson": "a2-w3-l4-progress-update",
        "title": "Viết: Email báo cáo tiến độ tuần",
        "promptVi": "Viết email báo cáo tiến độ cho quản lý: tuần này đã xong gì, hôm nào làm gì, việc nào chưa xong và vì sao, kế hoạch tiếp theo.",
        "promptEn": "Write a weekly progress update to your manager.",
        "frame": ["Hi ...,", "Here is my update for this week.", "So far I have ...", "On Tuesday I ...", "I haven't ... yet because ...",
                  "Next week I will ...", "Best regards,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g18-perfect-vs-past"],
        "targetVocabulary": ["a2-progress", "a2-deadline", "a2-on-track", "a2-complete"],
        "modelAnswer": "Hi Mark, here is my update for this week. So far I have completed the new price list and sent it to all our shops. "
                       "On Tuesday I met the designer, and we chose the photos for the summer brochure. "
                       "On Thursday I visited two shops in Ha Dong to check the new posters. "
                       "I haven't finished the sales report yet because the data from Da Nang arrived late. "
                       "I will finish it on Monday morning, so we are still on track for the deadline. "
                       "Next week I will start the plan for the Tet campaign. Best regards, Hoa",
    },
    "w3-complaint-supplier": {
        "lesson": "a2-w3-l5-complaining-about-a-delay",
        "title": "Viết: Email khiếu nại giao hàng chậm",
        "promptVi": "Viết email khiếu nại một đơn hàng bị giao chậm: đặt khi nào, đã chờ bao lâu, đã liên hệ mấy lần, ảnh hưởng thế nào và bạn muốn gì.",
        "promptEn": "Write an email to complain about a late delivery.",
        "frame": ["Dear Sir or Madam,", "I am writing to complain about ...", "We ordered ... on ...", "We have waited for ...",
                  "I have called / emailed ... times.", "This has caused ...", "Please ... by ...", "Yours faithfully,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g18-perfect-vs-past"],
        "targetVocabulary": ["a2-complaint", "a2-delay", "a2-order-number", "a2-solution"],
        "modelAnswer": "Dear Sir or Madam, I am writing to complain about order 5521. We ordered three printers on 2 March, and you promised delivery within one week. "
                       "We have now waited for almost a month, and the printers still haven't arrived. "
                       "I have called your office three times, and each time someone promised to call me back. Nobody has called. "
                       "This has caused problems for our team, because we have had to print everything in another department. "
                       "Please deliver the printers by Friday or give us a full refund. Yours faithfully, Pham Van Duc",
    },
    "w3-my-career": {
        "lesson": "a2-w3-l8-getting-to-know-a-colleague",
        "title": "Viết: Giới thiệu bản thân cho bản tin công ty",
        "promptVi": "Viết đoạn giới thiệu bản thân cho bản tin nội bộ: bạn làm ở đây bao lâu, trước đây làm gì, đã làm được gì và sở thích ngoài giờ.",
        "promptEn": "Write a short profile of yourself for the company newsletter.",
        "frame": ["I joined ... in ...", "I have worked in ... since / for ...", "Before that, I used to ...", "Since I joined, I have ...",
                  "Outside work, I ...", "My advice for new colleagues is ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g18-perfect-vs-past", "g16-used-to"],
        "targetVocabulary": ["a2-join", "a2-role", "a2-background", "a2-teammate"],
        "modelAnswer": "Hi everyone! I'm Long, and I joined the sales team in March. Before that, I used to sell cars for a Japanese company for four years. "
                       "I have a background in marketing, because I studied it at university. "
                       "Since I joined, I have visited more than forty customers and signed two big contracts. "
                       "My teammates have helped me a lot, especially with our new software. "
                       "Outside work, I play badminton three times a week, and I have just started learning the guitar. "
                       "My advice for new colleagues is simple: have lunch with people from other teams.",
    },
    "w3-self-review": {
        "lesson": "a2-w3-l9-performance-review",
        "title": "Viết: Tự đánh giá công việc",
        "promptVi": "Viết bản tự đánh giá trước buổi review: đã đạt được gì trong sáu tháng, một khó khăn đã xảy ra và bạn đã thay đổi gì, mục tiêu sắp tới.",
        "promptEn": "Write a short self-review for your performance review.",
        "frame": ["In the last six months, I have ...", "I have also ...", "In ..., I ...", "Since then, I have ...",
                  "My goals for the next six months are ...", "I would like support with ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g18-perfect-vs-past"],
        "targetVocabulary": ["a2-achieve", "a2-improve", "a2-target", "a2-feedback"],
        "modelAnswer": "In the last six months, I have completed three projects and trained two new team members. "
                       "I have also improved my English, and I now write all client emails myself. "
                       "In April, I missed the deadline for the sales report because I didn't check the data early enough. "
                       "Since then, I have changed how I work, and I haven't missed a deadline. "
                       "The client has given us very good feedback, and they have renewed their contract. "
                       "My goals for the next six months are to lead a small project and finish my data course. "
                       "I would like support with presentation skills.",
    },

    # Week 4 · Review 1 (G15-G18 mixed)
    "w4-theft-report": {
        "lesson": "a2-w4-l1-reporting-a-stolen-phone",
        "title": "Viết: Tường trình mất đồ",
        "promptVi": "Viết bản tường trình ngắn cho công an về việc bạn bị mất đồ: ở đâu, lúc đó đang làm gì, chuyện gì xảy ra, đồ trông thế nào, bạn đã làm gì sau đó.",
        "promptEn": "Write a short report for the police about something that was stolen.",
        "frame": ["On ... at about ..., I was ...ing ...", "Suddenly, ...", "The man was wearing ...", "My ... is ...", "Since then, I have ...", "I haven't ... yet."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g15-past-continuous", "g17-present-perfect"],
        "targetVocabulary": ["a2-stolen", "a2-thief", "a2-statement", "a2-crowded"],
        "modelAnswer": "On Monday 3 June at about 6 p.m., I was standing on the number 32 bus near the door. The bus was very crowded, and I was looking at a map on my phone. When the bus stopped at Kim Ma, a young man pushed past me and took my phone. He was wearing a black cap and a grey jacket, and he got off very quickly. My phone is a white iPhone 13 with a green case and a crack on the screen. Since then, I have blocked my SIM card and changed my passwords. I called my bank this morning, too. I haven't found the serial number yet, but I will bring the box tomorrow.",
    },
    "w4-insurance-claim": {
        "lesson": "a2-w4-l2-an-insurance-claim",
        "title": "Viết: Email yêu cầu bồi thường bảo hiểm",
        "promptVi": "Viết email cho công ty bảo hiểm: chuyện gì đã xảy ra trong chuyến đi, đồ gì bị hỏng hoặc mất, bạn mua khi nào, bạn gửi kèm giấy tờ gì.",
        "promptEn": "Write an email to your insurance company to make a claim.",
        "frame": ["Dear Sir or Madam,", "I would like to make a claim. My policy number is ...", "I was ...ing when ...", "I bought it in ...", "It hasn't ... since then.", "I have attached ...", "Yours faithfully,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g15-past-continuous", "g18-perfect-vs-past"],
        "targetVocabulary": ["a2-claim", "a2-damage", "a2-receipt", "a2-proof"],
        "modelAnswer": "Dear Sir or Madam, I would like to make a claim. My policy number is ST 5508 213. On 12 May I was on a boat trip in Ha Long Bay. I was taking photos when a big wave hit the boat, and my camera fell on the floor. The lens broke, and the camera hasn't worked since then. I bought it in Singapore in 2022 for about twenty million dong. I have lost the receipt, but I have attached my bank statement and a report from a repair shop. Please let me know if you need anything else. Yours faithfully, Le Minh Tuan",
    },
    "w4-travel-story": {
        "lesson": "a2-w4-l3-a-travel-story-at-work",
        "title": "Viết: Kể một chuyến đi cho đồng nghiệp",
        "promptVi": "Viết bài ngắn cho nhóm chat công ty kể về một chuyến đi gần đây: bạn đã từng đến đó chưa, chuyện gì xảy ra trên đường, điều bạn thích và lời khuyên.",
        "promptEn": "Write a short post for your team chat about a recent trip, with one problem and some advice.",
        "frame": ["Last weekend I went to ...", "I had never ... / I've been there ...", "We were ...ing when ...", "At first, ... In the end, ...", "The best part was ...", "My advice: ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g15-past-continuous", "g17-present-perfect", "g16-used-to"],
        "targetVocabulary": ["a2-journey", "a2-adventure", "a2-exhausted", "a2-recommend"],
        "modelAnswer": "Hi team! Last weekend I went to Mai Chau with my family. I've been to many places in the north, but this was my first time there. We were driving over the mountain pass when a thick fog came down, so we had to stop. At first, I was worried, but a kind woman gave us tea at her café. In the end, we arrived at our homestay just before dark. On Sunday we cycled through the rice fields for three hours. We were exhausted but very happy. My advice: leave Hanoi early, and bring a warm jacket.",
    },
    "w4-reunion-message": {
        "lesson": "a2-w4-l7-a-school-reunion",
        "title": "Viết: Tin nhắn gửi bạn cũ",
        "promptVi": "Viết tin nhắn cho một người bạn cũ đã lâu không gặp: nhắc lại một kỷ niệm hồi xưa, kể bạn đã làm gì từ khi ra trường, hỏi thăm và rủ gặp.",
        "promptEn": "Write a message to an old friend you haven't seen for years.",
        "frame": ["Hi ...! It's been ... years!", "Do you remember when we used to ...?", "After school, I ...", "I've worked / lived ... since ...", "Have you ...?", "Let's meet ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g16-used-to", "g18-perfect-vs-past"],
        "targetVocabulary": ["a2-lose-touch", "a2-keep-in-touch", "a2-at-that-time", "a2-recently"],
        "modelAnswer": "Hi Quang! It's been ten years since we left school. Do you remember when we used to sit at the back and draw pictures in maths? Mrs Binh was always angry with us! After school, I went to university in Hue and studied tourism. I have had my own travel company since 2021. I got married three years ago, and we have a little daughter. Hoa told me you have become a doctor. Congratulations! Are you still in Hanoi? Let's meet at the reunion on 15 June and keep in touch this time.",
    },
    "w4-my-year": {
        "lesson": "a2-w4-l9-my-year-so-far",
        "title": "Viết: Một năm của tôi",
        "promptVi": "Viết về năm nay của bạn: đã làm được gì, một khó khăn đã xảy ra và cách bạn giải quyết, điều chưa làm được và kế hoạch.",
        "promptEn": "Write about your year so far: what you have done, a problem you had and your plans.",
        "frame": ["This year I have ...", "In ..., I ...", "I was ...ing when ...", "At first, ... but in the end ...", "I haven't ... yet.", "Before the end of the year, I'm going to ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g18-perfect-vs-past", "g15-past-continuous", "g17-present-perfect"],
        "targetVocabulary": ["a2-achieve", "a2-effort", "a2-proud", "a2-finally"],
        "modelAnswer": "This year has been busy but good. I have changed my job, and I have started running. In March I joined a software company as a customer support officer. In June I was working on a big project when my laptop suddenly broke. At first I panicked, but my teammates helped me, and in the end we finished on time. I've run two 10K races so far, and I'm proud of that. I haven't saved enough money for my trip to Japan yet. Before the end of the year, I'm going to cook at home more and book my flights.",
    },

    # Week 5 · Home and Food (G19 quantifiers, G21 verb + -ing / to)
    "w5-shopping-plan": {
        "lesson": "a2-w5-l1-grocery-shopping",
        "title": "Viết: Kế hoạch đi chợ cả tuần",
        "promptVi": "Viết tin nhắn cho bạn cùng nhà về kế hoạch mua đồ ăn cả tuần: cần bao nhiêu, thứ gì đã có nhiều, thứ gì không đủ, ngân sách.",
        "promptEn": "Write a message to your flatmate about shopping for the week.",
        "frame": ["Hi ...! Here's the plan for the shopping.", "We need a few ... and a little ...", "We've got plenty of ...", "We haven't got enough ...", "Let's not buy too much / too many ...", "Our budget is ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g19-quantifiers"],
        "targetVocabulary": ["a2-shopping-list", "a2-budget", "a2-plenty-of", "a2-too-much"],
        "modelAnswer": "Hi Jake! Here's the plan for the shopping this week. We've got plenty of rice and pasta, so we don't need to buy any. We need a few onions, a little garlic and a lot of vegetables, because we want to cook more. We haven't got enough eggs, so let's get ten. Please don't buy too many snacks this time! We only need a little meat, maybe half a kilo of pork. Our budget is five hundred thousand dong. If there's money left, let's buy some fruit. I can go to the market on Saturday morning.",
    },
    "w5-my-recipe": {
        "lesson": "a2-w5-l2-following-a-recipe",
        "title": "Viết: Công thức món ăn của tôi",
        "promptVi": "Viết công thức một món bạn biết nấu: nguyên liệu (bao nhiêu), các bước, một mẹo nhỏ.",
        "promptEn": "Write the recipe for a dish you can cook.",
        "frame": ["This is how to make ...", "You need ... a few ... and a little ...", "First, ...", "Then, ...", "Don't add too much ...", "Serve it with ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g19-quantifiers", "g21-verb-ing-to"],
        "targetVocabulary": ["a2-recipe", "a2-ingredient", "a2-chop", "a2-boil"],
        "modelAnswer": "This is how to make my mother's tomato and egg soup. You need four tomatoes, two eggs, a few spring onions and a little fish sauce. First, wash the tomatoes and cut them into small pieces. Then, fry them in a little oil for three minutes. Next, add a litre of water and boil it. Mix the eggs in a bowl and pour them slowly into the soup while you stir. Don't add too much fish sauce, because it makes the soup too salty. Finally, add the spring onions. Serve it with rice. It only takes fifteen minutes!",
    },
    "w5-email-landlord": {
        "lesson": "a2-w5-l6-asking-for-repairs",
        "title": "Viết: Email báo hỏng hóc cho chủ nhà",
        "promptVi": "Viết email cho chủ nhà báo một vài hỏng hóc: cái gì hỏng, từ khi nào, bạn đã làm gì, khi nào thợ có thể đến.",
        "promptEn": "Write an email to your landlord about some problems in your flat.",
        "frame": ["Dear ...,", "I'm writing to tell you about ...", "It started ...", "I've tried to ...", "Would you mind ...?", "I need to ... so ...", "Best regards,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g21-verb-ing-to", "g17-present-perfect"],
        "targetVocabulary": ["a2-leak", "a2-plumber", "a2-urgent", "a2-as-soon-as-possible"],
        "modelAnswer": "Dear Mr Hung, I'm writing to tell you about two problems in the flat. First, there is a leak under the kitchen sink. It started on Monday, and the floor is always wet now. I've turned off the water under the sink, but I can't use the kitchen. Second, the light in the bathroom doesn't work. I've tried to change the bulb, but it didn't help. Would you mind sending a plumber and an electrician this week? I need to work at the office on weekdays, so Saturday morning is best. My neighbour can also open the door. Best regards, Lan",
    },
    "w5-party-invitation": {
        "lesson": "a2-w5-l8-planning-a-party",
        "title": "Viết: Thư mời dự tiệc",
        "promptVi": "Viết tin nhắn mời đồng nghiệp đến một bữa tiệc: lý do, thời gian, địa điểm, mỗi người cần mang gì, những điều cần nhớ.",
        "promptEn": "Write a message to invite colleagues to a party.",
        "frame": ["Hi everyone!", "We're planning to ... for ...", "It's on ... at ...", "We've got plenty of ..., so please bring ...", "We need a few ...", "Please remember to ...", "Hope to see you there!"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g19-quantifiers", "g21-verb-ing-to"],
        "targetVocabulary": ["a2-invitation", "a2-organize", "a2-bring-a-dish", "a2-budget"],
        "modelAnswer": "Hi everyone! We're planning to have a small party for Minh, because he is leaving for Japan next month. It's on Friday at 5 p.m. in Meeting Room 3. We don't have a big budget, so please bring a dish to share. We've got plenty of rice and drinks, so maybe bring fruit, snacks or a salad. We need a few more chairs, so can the sales team bring some? Please remember to keep it a secret! Minh thinks it's a normal meeting. If you want to give him a card, please sign it on my desk before Thursday. Hope to see you there!",
    },
    "w5-thank-neighbour": {
        "lesson": "a2-w5-l9-asking-a-neighbour",
        "title": "Viết: Tin nhắn cảm ơn hàng xóm",
        "promptVi": "Viết tin nhắn cảm ơn hàng xóm đã giúp bạn khi đi vắng: họ đã làm gì, chuyến đi của bạn, bạn muốn đáp lại thế nào.",
        "promptEn": "Write a thank-you message to a neighbour who helped you.",
        "frame": ["Dear ...,", "Thank you so much for ...ing ...", "I really appreciate ...", "My trip was ...", "I've brought you ... from ...", "If you ever need ..., I'm happy to ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g21-verb-ing-to", "g19-quantifiers"],
        "targetVocabulary": ["a2-favor", "a2-appreciate", "a2-in-return", "a2-feed"],
        "modelAnswer": "Dear Mrs Lien, thank you so much for feeding Mochi while I was in Da Nang. I really appreciate it, because I know you were very busy with your grandchildren. Mochi looks very happy, and the flat is clean. You even watered my plants! My trip was good, but I had too many meetings and only a little free time. I've brought you some dried squid and a few bags of coffee from Da Nang. If you ever need someone to water your plants or take a parcel, I'm happy to help in return. Thank you again! Linh, flat B14",
    },

    # Week 6 · Rules, Health and Services (G20 have to / mustn't, might / could)
    "w6-rules-for-new-colleague": {
        "lesson": "a2-w6-l1-workplace-rules",
        "title": "Viết: Nội quy cho đồng nghiệp mới",
        "promptVi": "Viết email ngắn giải thích nội quy công ty (hoặc lớp học) cho một người mới: việc phải làm, không cần làm, bị cấm và lời khuyên.",
        "promptEn": "Write an email to explain the rules of your workplace to a new colleague.",
        "frame": ["Hi ...! Welcome to the team.", "Here are a few rules.", "You have to ...", "You don't have to ...", "You mustn't ...", "You should ...", "See you on ...!"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g20-obligation-possibility", "g7-can-must-should"],
        "targetVocabulary": ["a2-dress-code", "a2-allow", "a2-compulsory", "a2-day-off"],
        "modelAnswer": "Hi Nam! Welcome to the team. Here are a few rules that might help you in your first week. You have to arrive by 8:30, but you don't have to sign in, because your badge does it. You don't have to wear a suit, but you mustn't wear shorts. On Fridays we can wear jeans. You mustn't eat at your desk, so please use the kitchen. The fire training is compulsory, and it's on Thursday morning. If you want a day off, you have to ask Ms Lan a week before. You should also bring a jacket, because the office is cold! See you on Monday!",
    },
    "w6-gym-message": {
        "lesson": "a2-w6-l2-joining-a-gym",
        "title": "Viết: Tin nhắn rủ bạn đi tập",
        "promptVi": "Viết tin nhắn rủ bạn tập cùng phòng gym bạn vừa đăng ký: giá, giờ mở cửa, quy định, khi nào bạn có thể đến.",
        "promptEn": "Write a message to invite a friend to join your new gym.",
        "frame": ["Hi ...! I've just joined ...", "It costs ...", "You don't have to ...", "You have to ...", "I might go ...", "Do you want to ...?"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g20-obligation-possibility", "g21-verb-ing-to"],
        "targetVocabulary": ["a2-membership", "a2-work-out", "a2-get-in-shape", "a2-personal-trainer"],
        "modelAnswer": "Hi Mai! I've just joined FitLife Gym near my office, and I think you might like it. It costs five hundred thousand a month, and you don't have to sign a long contract. It opens at 5:30 a.m., so we could go before work. You have to bring a swimming cap if you want to use the pool. The first session with a personal trainer is free. I might go on Tuesday and Thursday mornings. I want to get in shape before my sister's wedding. Do you want to come with me? It's more fun with a friend!",
    },
    "w6-health-advice": {
        "lesson": "a2-w6-l5-pharmacy-advice",
        "title": "Viết: Lời khuyên cho bạn bị ốm",
        "promptVi": "Bạn của bạn bị cảm. Viết tin nhắn khuyên bạn ấy: có thể do đâu, phải làm gì, không được làm gì, khi nào cần đi khám.",
        "promptEn": "Write a message with health advice to a friend who has a cold.",
        "frame": ["Oh no, I'm sorry you're ill.", "It might be ...", "You have to ...", "You mustn't ...", "You don't have to ...", "If ..., you should see a doctor."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g20-obligation-possibility", "g7-can-must-should"],
        "targetVocabulary": ["a2-symptom", "a2-painkiller", "a2-prescription", "a2-temperature"],
        "modelAnswer": "Oh no, I'm sorry you're ill! It might be the flu, because everyone in my office has it too. You have to rest and drink a lot of warm water. You could try honey and lemon, it always helps me. You don't have to buy antibiotics, because they don't work for a cold. You can take a painkiller for the headache, but you mustn't take more than the box says. You mustn't go to work tomorrow either! If you still have a temperature after three days, you should see a doctor. Get well soon!",
    },
    "w6-complaint-building": {
        "lesson": "a2-w6-l6-building-rules",
        "title": "Viết: Email góp ý với ban quản lý tòa nhà",
        "promptVi": "Viết email cho ban quản lý tòa nhà về một vấn đề (tiếng ồn, rác, chỗ đỗ xe): chuyện gì xảy ra, quy định nói gì, bạn đề nghị gì.",
        "promptEn": "Write an email to your building manager about a problem in the building.",
        "frame": ["Dear ...,", "I'm writing about ...", "The rules say residents have to / mustn't ...", "However, ...", "It might be ...", "Could you ...?", "Best regards,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g20-obligation-possibility"],
        "targetVocabulary": ["a2-quiet-hours", "a2-against-the-rules", "a2-recycling", "a2-parking-space"],
        "modelAnswer": "Dear Mr Son, I'm writing about the noise from flat 905. The rules say residents mustn't make noise after 10 p.m. However, for the last two weeks there has been loud music until midnight almost every night. I have a baby, and she wakes up every time. I have spoken to my neighbours, but nothing has changed. It might be a party flat, because different people come every evening. Could you remind them about the quiet hours? You could also put a notice in the lift. Thank you for your help. Best regards, Lan, flat 805",
    },
    "w6-visa-email": {
        "lesson": "a2-w6-l9-visa-appointment",
        "title": "Viết: Email gửi đại sứ quán",
        "promptVi": "Viết email gửi đại sứ quán kèm giấy tờ còn thiếu: số hồ sơ, gửi gì, vì sao gửi muộn, câu hỏi về thời gian xử lý.",
        "promptEn": "Write an email to the embassy to send a missing document for your visa application.",
        "frame": ["Dear Sir or Madam,", "My application number is ...", "At my interview on ..., the officer said I have to ...", "I have attached ...", "Do I have to ...?", "Could you tell me ...?", "Yours faithfully,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g20-obligation-possibility", "g21-verb-ing-to"],
        "targetVocabulary": ["a2-visa", "a2-bank-statement", "a2-process", "a2-purpose"],
        "modelAnswer": "Dear Sir or Madam, my application number is AU-55721. At my interview on 3 February, the officer said I have to send a bank statement for one more month. I have attached the statements for November, December and January. I'm sorry that I didn't bring them to the interview. The website said two months. The purpose of my visit is to visit my sister in Melbourne, and I'm planning to travel on 10 March. Do I have to send anything else? Could you tell me how long it might take to process my application now? Yours faithfully, Pham Thi Thu",
    },

    # Week 7 · Plans and People (G22 first conditional, G23 relative clauses)
    "w7-trip-plan": {
        "lesson": "a2-w7-l1-planning-a-trip",
        "title": "Viết: Kế hoạch chuyến đi có phương án dự phòng",
        "promptVi": "Viết tin nhắn cho bạn đồng hành về kế hoạch chuyến đi cuối tuần: đi đâu, khi đến làm gì, nếu thời tiết xấu thì sao, cần mang gì.",
        "promptEn": "Write a message about your weekend trip plan, with a plan B.",
        "frame": ["Here's our plan for ...", "As soon as we arrive, we'll ...", "If it rains, we'll ...", "If the weather is good, ...", "We won't ... unless ...", "Don't forget to bring ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g22-first-conditional", "g9-future"],
        "targetVocabulary": ["a2-itinerary", "a2-forecast", "a2-unless", "a2-as-soon-as"],
        "modelAnswer": "Hi Huy! Here's our plan for Sa Pa this weekend. The bus arrives at six on Saturday morning. As soon as we arrive, we'll leave our bags at the homestay and have breakfast. If it rains on Saturday, we'll visit the market and the museum, because they're indoors. If the weather is good, we'll walk to Cat Cat village in the afternoon. We won't do the long trek on Sunday unless the paths are dry. If the bus is cancelled because of the storm, we'll go next weekend. Don't forget to bring a raincoat and warm clothes!",
    },
    "w7-recommend-city": {
        "lesson": "a2-w7-l6-recommending-places",
        "title": "Viết: Giới thiệu thành phố của bạn",
        "promptVi": "Một người bạn nước ngoài sẽ đến thành phố của bạn một ngày. Viết email gợi ý những nơi nên đi, nên ăn gì và mẹo tránh đông người.",
        "promptEn": "Write an email to recommend places in your city to a foreign friend.",
        "frame": ["Dear ...,", "If you like ..., you'll love ...", "There's a ... where you can ...", "Try ..., which is ...", "If you go early, ...", "Enjoy your day!"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g23-relative-clauses", "g22-first-conditional"],
        "targetVocabulary": ["a2-recommend", "a2-worth", "a2-local", "a2-crowded"],
        "modelAnswer": "Dear Kate, I'm so happy you're coming to Hanoi! You only have one day, so here are my ideas. If you like history, you'll love the Temple of Literature, which was Vietnam's first university. If you go at eight, it won't be crowded. For lunch, there's a small restaurant near the temple where they make amazing bun cha. In the afternoon, visit the Women's Museum, which tells the stories of Vietnamese women. In the evening, go to a café where you can watch the sunset over West Lake. If you need help, call me. Enjoy your day!",
    },
    "w7-my-team": {
        "lesson": "a2-w7-l7-introducing-your-team",
        "title": "Viết: Giới thiệu nhóm của tôi",
        "promptVi": "Viết đoạn giới thiệu các thành viên trong nhóm (hoặc gia đình) cho một người mới: ai làm gì, ai phụ trách gì, nên hỏi ai khi cần.",
        "promptEn": "Write a short introduction to the people in your team for a new colleague.",
        "frame": ["Welcome to the team!", "... is the person who ...", "..., who joined ..., is in charge of ...", "If you have a question about ..., ask ...", "... is the one who ...", "We have lunch together ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g23-relative-clauses", "g18-perfect-vs-past"],
        "targetVocabulary": ["a2-teammate", "a2-role", "a2-in-charge-of", "a2-contact-person"],
        "modelAnswer": "Welcome to the team, Mark! Here's a quick introduction. Hoa, who has been here since 2018, is in charge of sales. She's the person who knows every client personally. Nam is the designer who makes our website and app. Tuan is the one who looks after our data, and he usually works from home on Fridays. Linh, who joined last month, answers customer emails. I'm the person who plans our marketing campaigns. If you have a question about the office, ask me. We have lunch together every Friday, so please join us!",
    },
    "w7-instructions": {
        "lesson": "a2-w7-l8-explaining-how-something-works",
        "title": "Viết: Hướng dẫn sử dụng một thiết bị",
        "promptVi": "Viết hướng dẫn ngắn cách dùng một thiết bị (máy giặt, máy pha cà phê, hệ thống phòng họp…): các bước, nút nào làm gì, nếu lỗi thì làm gì.",
        "promptEn": "Write short instructions for a machine at home or at work.",
        "frame": ["This is how to use ...", "First, press the button which ...", "Then, ...", "When the light is ..., ...", "If it doesn't work, ...", "Don't forget to ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g23-relative-clauses", "g22-first-conditional"],
        "targetVocabulary": ["a2-switch", "a2-turn-on", "a2-turn-off", "a2-settings"],
        "modelAnswer": "This is how to use the coffee machine in our kitchen. First, check the water tank, which is at the back of the machine. If it's empty, fill it with cold water. Then, press the round button which is on the top. When the light is green, the machine is ready. Put your cup under the coffee, and press the button that has a small cup on it. If you want a bigger coffee, press it twice. If the red light comes on, the machine needs cleaning, so please tell Huong. Don't forget to turn it off when you leave.",
    },
    "w7-meeting-follow-up": {
        "lesson": "a2-w7-l9-online-meeting-problems",
        "title": "Viết: Email sau cuộc họp có sự cố",
        "promptVi": "Viết email cho khách hàng sau cuộc họp online bị sự cố: xin lỗi, giải thích, gửi tài liệu, nói bước tiếp theo và phương án nếu lại lỗi.",
        "promptEn": "Write an email after an online meeting that had technical problems.",
        "frame": ["Dear ...,", "Thank you for ... and I'm sorry about ...", "The problem was ...", "I've attached the file which ...", "If you ..., we'll ...", "As soon as ..., I'll ...", "Best regards,"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g22-first-conditional", "g23-relative-clauses"],
        "targetVocabulary": ["a2-connection", "a2-share-your-screen", "a2-link", "a2-agenda"],
        "modelAnswer": "Dear Mr Lee, thank you for your patience in today's meeting, and I'm sorry about the technical problems. The problem was our internet connection, which was very slow because of work in the building. I've attached the slides which we discussed, including the new prices. If your team agrees with the prices, we'll send the contract next week. As soon as I get your reply, I'll ask Hoa, who is in charge of sales, to prepare it. For the next meeting, I'll send a new link. If there are problems again, we'll continue by phone. Best regards, Thu",
    },

    # Week 8 · Opinions and Review 2 (G24 comparison and adverbs, A2 review)
    "w8-compare-options": {
        "lesson": "a2-w8-l1-comparing-options",
        "title": "Viết: So sánh hai lựa chọn",
        "promptVi": "Bạn đang phân vân giữa hai món đồ (laptop, xe máy, điện thoại…). Viết tin nhắn cho bạn: so sánh giá, chất lượng, ưu nhược điểm và bạn sẽ chọn cái nào.",
        "promptEn": "Write a message comparing two options and say which one you will choose.",
        "frame": ["I can't decide between ... and ...", "... is cheaper than ..., but ...", "... isn't as ... as ...", "... is too ... for me.", "... is ... enough.", "In my opinion, ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g24-comparison-adverbs", "g6-adjectives-comparison"],
        "targetVocabulary": ["a2-quality", "a2-reasonable", "a2-in-my-opinion", "a2-although"],
        "modelAnswer": "Hi Lan! I can't decide between two laptops, and I need your help. The Dell costs fifteen million, and the Lenovo costs seventeen million. The Dell is cheaper, but it's quite heavy. The Lenovo isn't as heavy as the Dell, and its battery lasts much longer. The Dell screen is bigger, although it isn't as bright. I often work in cafés, so a heavy laptop is too difficult for me to carry. The Lenovo is fast enough for my office work. In my opinion, the quality is better too. So I think I'll buy the Lenovo, even though it's more expensive. What do you think?",
    },
    "w8-film-review": {
        "lesson": "a2-w8-l2-opinions-on-a-film",
        "title": "Viết: Nhận xét một bộ phim",
        "promptVi": "Viết một bài nhận xét ngắn về bộ phim bạn xem gần đây: nội dung, diễn viên, điều bạn thích và không thích, có nên xem không.",
        "promptEn": "Write a short review of a film you saw recently.",
        "frame": ["Last week, I saw ...", "It tells the story of ...", "The actors played ... brilliantly.", "However, it was too ...", "It wasn't as ... as ...", "I'd give it ... stars."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g24-comparison-adverbs", "g23-relative-clauses"],
        "targetVocabulary": ["a2-in-my-opinion", "a2-although", "a2-recommend", "a2-quality"],
        "modelAnswer": "Last weekend, I saw the new film Hello Summer with my sister. It tells the story of a girl who moves from Hue to Saigon for university. The actors played their roles brilliantly, especially the girl's grandmother. The music was beautiful, and the city looked amazing. However, the film was too long. The middle part moved very slowly, and I nearly fell asleep. It wasn't as funny as the trailer, although some scenes made me laugh loudly. In my opinion, it's a good film for a quiet evening. I'd give it three stars out of five, and I'd recommend it to families.",
    },
    "w8-hotel-feedback": {
        "lesson": "a2-w8-l7-feedback-on-a-service",
        "title": "Viết: Góp ý cho một dịch vụ",
        "promptVi": "Viết email góp ý cho một nhà hàng hoặc khách sạn bạn vừa dùng: điều tốt, điều chưa tốt và đề xuất cải thiện, giọng lịch sự.",
        "promptEn": "Write a polite email giving feedback on a restaurant or hotel.",
        "frame": ["Dear Manager,", "I'm writing to give some feedback on ...", "We were very satisfied with ...", "However, ... too ...", "... wasn't ... enough.", "Maybe you could ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g24-comparison-adverbs", "g20-obligation-possibility"],
        "targetVocabulary": ["a2-feedback", "a2-satisfied", "a2-politely", "a2-reasonable"],
        "modelAnswer": "Dear Manager, I'm writing to give some feedback on our dinner at your restaurant last Saturday. We were very satisfied with the food. The fish was cooked perfectly, and the prices were reasonable. The waiter was friendly and explained the menu clearly. However, we waited too long for our main dishes, almost forty minutes. The dining room also wasn't quiet enough, because the music was very loud. Maybe you could tell customers about the wait when they order, so they don't worry. We enjoyed our evening, and we'll definitely come back. Best regards, Huy",
    },
    "w8-farewell-card": {
        "lesson": "a2-w8-l8-a-farewell-party",
        "title": "Viết: Thiệp chia tay đồng nghiệp",
        "promptVi": "Một đồng nghiệp sắp chuyển công tác. Viết thiệp chia tay: đã làm việc cùng bao lâu, kỷ niệm đáng nhớ, cảm ơn và lời chúc.",
        "promptEn": "Write a farewell card for a colleague who is leaving.",
        "frame": ["Dear ...,", "We've worked together for ...", "You used to ...", "I remember when we were ...", "You're the person who ...", "If you ever ..., ... Keep in touch!"],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g18-perfect-vs-past", "g16-used-to", "g15-past-continuous", "g23-relative-clauses"],
        "targetVocabulary": ["a2-grateful", "a2-memorable", "a2-keep-in-touch", "a2-proud"],
        "modelAnswer": "Dear Nam, I can't believe you're leaving! We've worked together for three years, and it has been a lot of fun. You used to bring coffee for everyone on Monday mornings. I remember when we were preparing for the trade fair and the printer broke at midnight. You stayed calm and found another printer in ten minutes. You're the person who taught me how to talk to customers. I'm really grateful for your help, and we're all proud of you. If you ever come back to Hanoi, lunch is on me. Good luck in Da Nang, and keep in touch! Love, Huy",
    },
    "w8-then-and-now": {
        "lesson": "a2-w8-l9-then-and-now",
        "title": "Viết: Mười năm trước và bây giờ",
        "promptVi": "Viết một đoạn văn so sánh cuộc sống của bạn mười năm trước và bây giờ: sống ở đâu, làm gì, điều gì đã thay đổi, điều gì tốt hơn hoặc tệ hơn.",
        "promptEn": "Write a paragraph comparing your life ten years ago and now.",
        "frame": ["Ten years ago, I used to ...", "At that time, I was ...", "I've lived in ... since ...", "These days, ...", "Life isn't as ... as ...", "If ..., I'll ..."],
        "minSentences": 8, "maxSentences": 12,
        "targetGrammar": ["g16-used-to", "g18-perfect-vs-past", "g24-comparison-adverbs", "g22-first-conditional"],
        "targetVocabulary": ["a2-decade", "a2-these-days", "a2-in-the-past", "a2-although"],
        "modelAnswer": "My life has changed a lot in the past decade. Ten years ago, I used to live with my parents in a small town near Nam Dinh. At that time, I was studying at high school, and I rode my bicycle everywhere. I've lived in Hanoi since 2018, and now I work for a software company. These days, I earn more money, and I've travelled to four countries. However, life isn't as relaxed as it was. There are too many cars, and I spend too much time in traffic. I miss my family and the quiet evenings in my town. If I can work online, I'll move back home one day.",
    },
}


def writing_activity(key, required=False):
    """A WRITING activity for one A2 prompt (same format as A1)."""
    return _a1.writing_activity(key, required, PROMPTS)
