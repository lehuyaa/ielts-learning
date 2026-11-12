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
}


def writing_activity(key, required=False):
    """A WRITING activity for one A2 prompt (same format as A1)."""
    return _a1.writing_activity(key, required, PROMPTS)
