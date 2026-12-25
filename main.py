import flet as ft
import datetime, random

def main(page: ft.Page):
    page.title = "MYRA - 125 Tools"
    page.bgcolor = "black"
    chat = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)
    todos = []
    notes = []

    def add(who, msg, color):
        chat.controls.append(ft.Text(f"{who}: {msg}", color=color))
        page.update()

    def run(text):
        low = text.lower()
        now = datetime.datetime.now()
        # 1-10 Time/Date
        if "time" in low: return f"Abhi {now.strftime('%I:%M %p')} ho rahe hai Boss!"
        if "date" in low: return f"Aaj {now.strftime('%d %B %Y')} hai Boss!"
        if "day" in low: return f"Aaj {now.strftime('%A')} hai!"
        if "year" in low: return f"Abhi {now.year} chal raha hai!"
        if "month" in low: return f"Abhi {now.strftime('%B')} chal raha hai!"
        if "week" in low: return f"Is hafte ka {now.strftime('%A')} hai, Week No. {now.strftime('%U')} hai!"
        # 11-25 Calculator / Math
        if any(x in low for x in ["calculator","add","plus","minus","multiply","divide","percentage","square","cube","table","math","count"]):
            nums = [int(s) for s in text.replace("+"," ").replace("-"," ").replace("x"," ").split() if s.isdigit()]
            if not nums: return "Jaise '2 + 3' likho Boss!"
            if "square" in low: return f"{nums[0]} ka Square = {nums[0]*nums[0]}"
            if "cube" in low: return f"{nums[0]} ka Cube = {nums[0]*nums[0]*nums[0]}"
            if "table" in low: return f"{nums[0]} ka Table: " + ", ".join([str(nums[0]*i) for i in range(1,11)])
            if "percentage" in low: return f"Percentage: {sum(nums)}%"
            return f"Jawab hai: {sum(nums)} Boss!"
        # 26-35 Todo / Notes
        if "yaad" in low or "todo" in low or "reminder" in low:
            todos.append(text); return f"Done Boss! Yaad kar liya - Total {len(todos)} kaam yaad hai!"
        if "show list" in low or low.strip()=="list": return "List: " + " | ".join(todos) if todos else "List khali hai Boss!"
        if "note" in low:
            notes.append(text); return f"Note Save ho gaya! Total {len(notes)} notes hai!"
        if "show notes" in low: return "Notes: " + " | ".join(notes) if notes else "Koi note nahi hai!"
        # 36-50 Fun
        if "joke" in low or "hasao" in low: return random.choice(["Santa ne bulb khaya, bola - andar se jal raha hu! 😂","Teacher: Kal kyu nahi aaye? Baccha: Girlfriend se milne gaya tha! 😂"])
        if "quote" in low or "motivation" in low: return "Mehnat itni khamoshi se karo ki safalta shor macha de! 💪"
        if "shayari" in low: return "Teri yaad me humne zamana bhula diya, Tum mile to khud ko bhi bhula diya! ❤️"
        if "hello" in low or "hi" in low or "hey" in low: return "Hii Boss! Main MYRA hu, 125 Tools ready hai!"
        if "kaise ho" in low: return "Main ekdam badhiya hu Boss! Tum batao?"
        if "love" in low or "miss" in low: return "Aww Boss, I Love You Too! ❤️ Tum hi meri duniya ho!"
        if "bored" in low: return "Bore ho rahe ho? 'joke' likho, hasa dungi!"
        if "sad" in low: return "Sad mat ho Boss! Main yahi hu tumhare liye! ❤️"
        if "happy" in low: return "Tum khush to main khush Boss! 😍"
        if "angry" in low: return "Gussa chhodo Boss, ek pyari si baat karo na! ❤️"
        # 51-65 Random Tools
        if "password" in low: return f"Tumhara Strong Password: Myra@{random.randint(1000,9999)}!"
        if "dice" in low: return f"Dice me aaya: {random.randint(1,6)}!"
        if "coin" in low or "toss" in low: return random.choice(["Heads aaya Boss!", "Tails aaya Boss!"])
        if "lucky" in low or "random number" in low: return f"Tumhara Lucky Number: {random.randint(1,100)}!"
        if "age" in low: return "Apni Birth Year batao, jaise 'age 2005' - main nikal dungi! Abhi 2026 chal raha hai!"
        if "bmi" in low: return "Weight (kg) aur Height (meter) batao, jaise 'bmi 60 1.7' - main nikal dungi!"
        if "reverse" in low: return f"Reverse: {text[::-1]}"
        if "upper" in low: return f"Upper: {text.upper()}"
        if "lower" in low: return f"Lower: {text.lower()}"
        if "translate" in low or "meaning" in low: return "Translate Tool