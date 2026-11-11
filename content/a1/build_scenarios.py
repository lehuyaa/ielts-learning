"""A1 role-play scenarios (Task D10): one per situation lesson (9 a week:
36 for weeks 1-4, 72 once weeks 5-8 are added to WEEKS and CHECKPOINTS),
plus one longer role-play per week for the week's checkpoint (Task 75).

Builds a1-scenarios.json (a bundle with only "scenarios"), imported at
/admin/content/import before the week bundles. Each SPEAKING activity links
to its scenario with "scenarioSlug". Scenarios of built weeks use the lesson's
listening dialogue as the model dialogue (passageSlug) once the week is built.

Usage (from content/a1):  python3 build_scenarios.py
"""
import json

# (key, title, situation, AI role, learner task, target patterns, opening line, max turns)
WEEKS = {
    1: ("Week 1 · Meeting People", [
        ("greetings", "Chào buổi sáng ở văn phòng",
         "Morning at the office. You meet a colleague near the lift.",
         "a friendly colleague called Lan",
         "greet Lan, ask how she is, answer her questions and say goodbye",
         ["Good morning!", "How are you?", "I'm fine, thanks. And you?", "See you later!"],
         "Good morning! How are you today?", 6),
        ("introducing-yourself", "Ngày đầu đi làm",
         "First day at a new company. A colleague comes to say hello.",
         "a new colleague called Minh",
         "introduce yourself: your name, job, where you are from and where you live",
         ["My name is ...", "I'm a/an ...", "I'm from ...", "I live in ..."],
         "Hi! I'm Minh. Are you new here?", 7),
        ("introducing-others", "Giới thiệu đồng nghiệp",
         "You are with your colleague Peter. You meet your manager in the corridor.",
         "the learner's manager, Ms Hoa",
         "introduce your colleague Peter to the manager: his name, job and country",
         ["This is ...", "He is our new ...", "He is from ...", "He is very ..."],
         "Oh, hello! Who is this?", 6),
        ("personal-information", "Điền thông tin ở lễ tân",
         "At the reception desk of a gym. The receptionist fills in a form for you.",
         "a polite receptionist",
         "answer questions about your name (spell it), phone number, age and email",
         ["My name is ...", "It's ... (spelling)", "My phone number is ...", "I'm ... years old."],
         "Hello! Welcome to City Gym. What's your name, please?", 7),
        ("family", "Ảnh gia đình",
         "At lunch. A colleague sees a family photo on your phone.",
         "a curious colleague called Sarah",
         "talk about your family: who is in the photo, their jobs and ages",
         ["This is my ...", "He/She is a/an ...", "I have ... brothers/sisters.", "These are my ..."],
         "Oh, nice photo! Is this your family?", 7),
        ("hobbies", "Cuối tuần bạn làm gì?",
         "Coffee break. A colleague asks about your free time.",
         "a friendly colleague called Nam",
         "say what you like doing in your free time and ask Nam about his hobbies",
         ["I like ...", "My hobby is ...", "What about you?", "Do you like ...?"],
         "So, what do you do in your free time?", 7),
        ("describing-your-job", "Bạn làm nghề gì?",
         "At a friend's party you meet someone new.",
         "a guest at a party called Anna",
         "say what you do, where you work and what your office is like",
         ["I'm a/an ...", "I work for ...", "My office is in ...", "It's a big/small company."],
         "Hi, I'm Anna. Nice to meet you! What do you do?", 7),
        ("places-in-the-building", "Hỏi đường trong tòa nhà",
         "You are a visitor in a big office building. You talk to the security guard.",
         "a helpful security guard",
         "ask where the meeting room, the toilets and the cafe are, and say thank you",
         ["Excuse me, where is ...?", "Is there a ...?", "Which floor is it on?", "Thank you very much."],
         "Good morning. Can I help you?", 6),
        ("borrowing-things", "Mượn đồ đồng nghiệp",
         "At your desk. You need a pen and a charger.",
         "a kind colleague called Peter",
         "ask to borrow a pen and a phone charger, and thank him",
         ["Can I use your ..., please?", "Do you have a ...?", "Here you are.", "Thank you so much!"],
         "Hi! You look busy. Do you need something?", 6),
    ]),
    2: ("Week 2 · Work and Money", [
        ("daily-schedule", "Lịch làm việc hằng ngày",
         "A new colleague asks about a normal working day in the company.",
         "a new colleague called Tom",
         "describe your daily work schedule: start time, lunch, meetings and finish time",
         ["I start work at ...", "I usually ...", "I have lunch at ...", "I finish at ..."],
         "Hi! I'm new here. What time do you start work?", 7),
        ("asking-for-leave", "Xin nghỉ phép",
         "You go to your manager's office to ask for a day off.",
         "the learner's manager, Mr Long",
         "ask for a day off: say the date and the reason, and who can do your work",
         ["Can I take a day off on ...?", "I need to ...", "... can do my work.", "Thank you."],
         "Come in! What can I do for you?", 6),
        ("scheduling-a-meeting", "Hẹn lịch họp",
         "On the phone with a client. You need to arrange a meeting.",
         "a client called Ms Smith",
         "agree on a day, a time and a place for a meeting",
         ["Are you free on ...?", "How about ... at ...?", "Let's meet at ...", "See you on ..."],
         "Hello, this is Jane Smith. You wanted to meet?", 7),
        ("booking-a-table", "Đặt bàn nhà hàng",
         "You phone a restaurant to book a table for dinner.",
         "a restaurant waiter on the phone",
         "book a table: day, time, number of people and your name and phone number",
         ["I'd like to book a table for ...", "At ... o'clock, please.", "For ... people.", "My name is ..."],
         "Good afternoon, Saigon Garden restaurant. How can I help you?", 7),
        ("ordering-food", "Gọi món",
         "In a restaurant. The waiter comes to your table.",
         "a waiter",
         "order a main dish and a drink, and ask a question about the menu",
         ["I'd like ..., please.", "Can I have ...?", "What is ...?", "That's all, thank you."],
         "Hello! Are you ready to order?", 6),
        ("paying-the-bill", "Thanh toán hóa đơn",
         "At the end of the meal you want to pay.",
         "a waiter",
         "ask for the bill, check the price and pay by card",
         ["Can I have the bill, please?", "How much is it?", "Can I pay by card?", "Keep the change."],
         "Did you enjoy your meal?", 6),
        ("asking-prices", "Hỏi giá",
         "At a market stall that sells fruit and T-shirts.",
         "a friendly market seller",
         "ask the price of two things, ask for a lower price and buy one",
         ["How much is this?", "How much are these?", "That's expensive.", "I'll take it."],
         "Hello! Fresh mangoes and nice T-shirts! What do you need?", 7),
        ("choosing-a-size", "Chọn cỡ quần áo",
         "In a clothes shop. You want a shirt.",
         "a shop assistant",
         "ask for a shirt in your size and colour, try it on and say if it fits",
         ["Do you have this in ...?", "Can I try it on?", "It's too big/small.", "Do you have a medium?"],
         "Hi there! Can I help you?", 7),
        ("returning-items", "Đổi trả hàng",
         "You go back to a shop with a jacket you bought yesterday.",
         "a shop assistant",
         "return the jacket: say what is wrong, show the receipt and ask for a refund or another one",
         ["I bought this yesterday.", "It's too ...", "Here is the receipt.", "Can I change it / get a refund?"],
         "Good morning. How can I help you?", 7),
    ]),
    3: ("Week 3 · Travel and Health", [
        ("asking-directions", "Hỏi đường",
         "You are lost in the city centre and stop a person in the street.",
         "a local person in the street",
         "ask the way to the post office, check the directions and say thank you",
         ["Excuse me, how do I get to ...?", "Is it far?", "Go straight / turn left.", "Thanks for your help."],
         "Hi! You look lost. Can I help you?", 7),
        ("taking-a-taxi", "Đi taxi",
         "You get into a taxi at the airport.",
         "a taxi driver",
         "say where you want to go, ask how long it takes and how much it costs",
         ["To ..., please.", "How long does it take?", "How much is it?", "Can you stop here, please?"],
         "Good evening! Where to?", 6),
        ("buying-tickets", "Mua vé",
         "At the ticket office of a train station.",
         "a ticket seller",
         "buy two tickets: destination, day, time, one-way or return",
         ["Two tickets to ..., please.", "One-way / return.", "What time does it leave?", "How much is that?"],
         "Next, please! Where are you going?", 7),
        ("airport-check-in", "Làm thủ tục sân bay",
         "At the airport check-in desk.",
         "an airline check-in agent",
         "check in: show your passport, say how many bags you have and ask for a window seat",
         ["Here is my passport.", "I have one bag.", "Can I have a window seat?", "What time is boarding?"],
         "Good morning. Can I see your passport, please?", 7),
        ("hotel-check-in", "Nhận phòng khách sạn",
         "At the reception of a hotel in the evening.",
         "a hotel receptionist",
         "check in: give your name and booking, ask about breakfast time and Wi-Fi",
         ["I have a booking for ...", "My name is ...", "What time is breakfast?", "What's the Wi-Fi password?"],
         "Good evening and welcome! Do you have a booking?", 7),
        ("train-bus-times", "Giờ tàu xe",
         "At the bus station information desk.",
         "a person at an information desk",
         "ask when the next bus to the beach leaves, how long it takes and where it leaves from",
         ["When is the next bus to ...?", "How long does it take?", "Which platform/gate?", "Is there a later one?"],
         "Hello, how can I help?", 6),
        ("describing-symptoms", "Đi khám bệnh",
         "At the doctor's. You don't feel well.",
         "a kind doctor",
         "describe your symptoms, say since when, and ask what you should do",
         ["I have a headache / a cough.", "I feel ...", "Since yesterday.", "What should I do?"],
         "Hello, please sit down. What's the problem?", 7),
        ("buying-medicine", "Mua thuốc",
         "At a pharmacy.",
         "a pharmacist",
         "ask for something for a cold, ask how often to take it and how much it is",
         ["Do you have something for ...?", "How often should I take it?", "Can I take it with food?", "How much is it?"],
         "Hi! How can I help you today?", 6),
        ("at-the-bank", "Ở ngân hàng",
         "At a bank counter.",
         "a bank clerk",
         "change 100 dollars into dong and ask about opening an account",
         ["I'd like to change ...", "What's the rate today?", "Can I open an account?", "What do I need?"],
         "Good morning. What can I do for you?", 7),
    ]),
    4: ("Week 4 · Plans and Problems", [
        ("phone-messages", "Nhắn lại qua điện thoại",
         "You phone a company to speak to Mr Brown, but he is not there.",
         "a receptionist on the phone",
         "ask for Mr Brown, leave a message with your name, number and why you called",
         ["Can I speak to ..., please?", "Can I leave a message?", "My number is ...", "Please ask him to call me."],
         "Good morning, Green Tech, Mai speaking.", 7),
        ("invitations", "Lời mời",
         "A friend calls you on Friday.",
         "a friend called Linh",
         "accept or politely refuse an invitation to a birthday party, and ask about time and place",
         ["I'd love to.", "Sorry, I can't. I'm ...", "What time does it start?", "Where is it?"],
         "Hi! Are you free on Saturday evening? It's my birthday!", 6),
        ("arranging-to-meet", "Hẹn gặp bạn",
         "Chatting with a friend about meeting this weekend.",
         "a friend called Huy",
         "agree on when and where to meet and what to do",
         ["Are you free on ...?", "Let's ...", "How about ...?", "See you at ..."],
         "Hey! We haven't met for ages. Let's meet this weekend!", 7),
        ("changing-plans", "Đổi kế hoạch",
         "You phone a friend because you can't come to your meeting tomorrow.",
         "a friend called Sarah",
         "say you can't come, explain why and suggest a new day and time",
         ["I'm sorry, I can't come tomorrow.", "I have to ...", "Can we meet on ... instead?", "Is that OK?"],
         "Hi! See you tomorrow at the cinema, right?", 6),
        ("weather-small-talk", "Nói chuyện thời tiết",
         "Waiting for the lift with a neighbour.",
         "a friendly neighbour",
         "make small talk about the weather today and tomorrow and your plans",
         ["It's hot/cold today.", "I think it will rain.", "I like ... weather.", "Have a nice day!"],
         "Phew, it's so hot today, isn't it?", 6),
        ("your-weekend", "Cuối tuần của bạn",
         "Monday morning at the office.",
         "a colleague called Peter",
         "talk about what you did last weekend and ask about his weekend",
         ["I went to ...", "I visited ...", "It was great/boring.", "What did you do?"],
         "Good morning! How was your weekend?", 7),
        ("sending-a-parcel", "Gửi bưu kiện",
         "At the post office with a small box.",
         "a post office clerk",
         "send a parcel abroad: say where, ask how long it takes and how much it costs",
         ["I'd like to send this to ...", "How long does it take?", "How much is it?", "By express, please."],
         "Hello! What can I do for you?", 6),
        ("reporting-a-problem", "Báo sự cố",
         "You phone the IT help desk because your laptop doesn't work.",
         "an IT help desk worker",
         "describe the problem, say what you tried and when it started, and ask when they can fix it",
         ["My ... doesn't work.", "It stopped working ...", "I tried to ...", "When can you fix it?"],
         "IT help desk, this is Kevin. What's the problem?", 7),
        ("emergency-help", "Gọi trợ giúp khẩn cấp",
         "Someone fell down in the street and is hurt. You call for help.",
         "an emergency phone operator",
         "say what happened, where you are and how the person is",
         ["I need an ambulance.", "A man fell down.", "I'm on ... Street, near ...", "He can't move his leg."],
         "Emergency services. What's happening?", 6),
    ]),
}


# Checkpoint role-plays (Task 75): one per week, mixing the week's situations;
# played without hints in the CHECKPOINT activity.
CHECKPOINTS = {
    1: ("Kiểm tra tuần 1: Gặp đồng nghiệp mới",
        "Your first week at a new company. A colleague from another team sits next to you at lunch.",
        "a friendly colleague called Linh from the sales team",
        "greet Linh, introduce yourself (name, job, where you are from), talk about your family "
        "and one hobby, and ask Linh one question about her",
        ["Nice to meet you.", "I'm a/an ...", "I have ...", "I like ...", "What about you?"],
        "Hi! I don't think we've met. I'm Linh. Are you new here?", 8),
    2: ("Kiểm tra tuần 2: Một ngày làm việc",
        "Friday at work. Your manager wants to plan next week and lunch.",
        "the learner's manager, Mr Tuan",
        "say what time you start and finish work, agree a time for a meeting, "
        "and choose and order food for a team lunch with a price",
        ["I start work at ...", "Can we meet on ...?", "I'd like ...", "How much is it?", "That's fine."],
        "Good morning! Do you have a minute to plan next week?", 8),
    3: ("Kiểm tra tuần 3: Chuyến công tác",
        "You arrive in Da Nang for a business trip. You call the hotel from the airport.",
        "a hotel receptionist",
        "say you have a booking, ask how to get to the hotel and how long it takes, "
        "and say you feel unwell and ask where a pharmacy is",
        ["I have a booking for ...", "How can I get to ...?", "How long does it take?", "I have a headache.", "Where is the nearest pharmacy?"],
        "Good afternoon, Sea View Hotel. How can I help you?", 8),
    4: ("Kiểm tra tuần 4: Đổi kế hoạch",
        "A friend calls to invite you out this weekend, but you have a problem.",
        "a friend called Mai",
        "accept or refuse the invitation politely, explain your problem, "
        "suggest another day and time, and agree a place to meet",
        ["I'd love to, but ...", "I'm sorry, I can't ...", "How about ...?", "Let's meet at ...", "See you then!"],
        "Hi! Are you free on Saturday evening? Let's go to the cinema!", 8),
}


# Weeks whose lessons exist: their scenarios use the lesson dialogue as the
# model dialogue (the passage must be imported with the week bundle first).
# Add 5-8 here as their build_weekN.py scripts are written (Tasks D18-D21).
BUILT_WEEKS = {1, 2, 3, 4}


def build():
    missing = sorted(set(WEEKS) ^ set(CHECKPOINTS))
    if missing:
        raise SystemExit(f"weeks {missing}: need both lesson scenarios (WEEKS) and a checkpoint (CHECKPOINTS)")
    scenarios = []
    order = 0
    for week, (group, items) in WEEKS.items():
        for lesson_number, (key, title, situation, role, task, patterns, opening, turns) in enumerate(items, start=1):
            order += 1
            scenario = {
                "slug": f"a1-w{week}-{key}", "title": title, "description": situation,
                "cefrLevel": "A1", "role": role, "task": task, "targetPatterns": patterns,
                "maxTurns": turns, "openingLine": opening, "group": group,
                "duration": "5 min", "orderIndex": order,
            }
            if week in BUILT_WEEKS:
                scenario["passageSlug"] = f"a1-w{week}-l{lesson_number}-dialogue"
            scenarios.append(scenario)
        title, situation, role, task, patterns, opening, turns = CHECKPOINTS[week]
        order += 1
        scenarios.append({
            "slug": f"a1-w{week}-checkpoint", "title": title, "description": situation,
            "cefrLevel": "A1", "role": role, "task": task, "targetPatterns": patterns,
            "maxTurns": turns, "openingLine": opening, "group": group,
            "duration": "7 min", "orderIndex": order,
        })
    return {"version": 1, "courseSlug": "foundation-english", "cefrLevel": "A1", "scenarios": scenarios}


if __name__ == "__main__":
    bundle = build()
    with open("a1-scenarios.json", "w", encoding="utf-8") as handle:
        json.dump(bundle, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(f"{len(bundle['scenarios'])} scenarios")
