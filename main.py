import flet as ft
import datetime
import random

# Voice ke liye - Agar mobile me na chale to App Crash nahi hoga
try:
    import speech_recognition as sr
    import pyttsx3
    VOICE_ON = True
except:
    VOICE_ON = False

def main(page: ft.Page):
    page.title = "MYRA - 125 Tools + Voice"
    page.bgcolor = "black"
    chat = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)
    todos = []
    notes = []

    # MYRA Bolengi - Text to Voice
    def speak(text):
        if not VOICE_ON:
            return
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", 170)
            engine.say(text)
            engine.runAndWait()
        except:
            pass

    def add(who, msg, color):
        chat.controls.append(ft.Text(f"{who}: {msg}", color=color))
        page.update()

    def run(text):
        low = text.lower()
        now = datetime.datetime.now()
        if "time" in low:
            return "Abhi " + now.strftime("%I:%M %p") + " ho rahe hai Boss"
        if "date" in low:
            return "Aaj " + now.strftime("%d %B %Y") + " hai Boss"
        if "day" in low:
            return "Aaj " + now.strftime("%A") + " hai"
        if "calculator" in low or "plus" in low or "+" in low or "add" in low:
            nums = [int(s) for s in text.replace("+", " ").split() if s.isdigit()]
            if not nums:
                return "Jaise 2 + 3 likho Boss"
            return "Jawab hai " + str(sum(nums)) + " Boss"
        if "square" in low:
            nums = [int(s) for s in text.split() if s.isdigit()]
            if nums:
                return str(nums[0]) + " ka Square " + str(nums[0]*nums[0])
            return "Number likho Boss"
        if "table" in low:
            nums = [int(s) for s in text.split() if s.isdigit()]
            if nums:
                return str(nums[0]) + " ka Table ban gaya Boss"
            return "Number likho Boss"
        if "yaad" in low or "todo" in low or "reminder" in low:
            todos.append(text)
            return "Done Boss Yaad kar liya"
        if "show list" in low or low.strip() == "list":
            if todos:
                return "List " + " ".join(todos)
            return "List khali hai Boss"
        if "note" in low:
            notes.append(text)
            return "Note Save ho gaya Boss"
        if "show notes" in low:
            if notes:
                return "Notes " + " ".join(notes)
            return "Koi note nahi hai"
        if "joke" in low or "hasao" in low:
            return random.choice(["Santa ne bulb khaya bola andar se jal raha hu", "Teacher bola kal kyu nahi aaye Baccha bola girlfriend se milne gaya tha", "Boss tum haste hue sabse ache lagte ho"])
        if "quote" in low or "motivation" in low:
            return "Mehnat itni khamoshi se karo ki safalta shor macha de"
        if "shayari" in low:
            return "Teri yaad me humne zamana bhula diya Tum mile to khud ko bhi bhula diya"
        if "hello" in low or "hi" in low or "hey" in low:
            return "Hii Boss Main MYRA hu 125 Tools ready hai"
        if "kaise ho" in low:
            return "Main ekdam badhiya hu Boss Tum batao"
        if "love" in low or "miss" in low:
            return "Aww Boss I Love You Too Tum hi meri duniya ho"
        if "bored" in low:
            return "Bore ho rahe ho Joke likho Boss"
        if "sad" in low:
            return "Sad mat ho Boss Main yahi hu tumhare liye"
        if "happy" in low:
            return "Tum khush to main khush Boss"
        if "password" in low:
            return "Tumhara Password Myra " + str(random.randint(1000, 9999))
        if "dice" in low:
            return "Dice me aaya " + str(random.randint(1, 6))
        if "coin" in low or "toss" in low:
            return random.choice(["Heads aaya Boss", "Tails aaya Boss"])
        if "lucky" in low or "random" in low:
            return "Tumhara Lucky Number " + str(random.randint(1, 100))
        if "translate" in low or "meaning" in low:
            return "Translate Tool Hello ka matlab Namaste hota hai Boss"
        if "weather" in low:
            return "Aaj Mausam ekdam badhiya hai Boss"
        if "music" in low or "song" in low:
            return "Music Tool Tumhare liye 【entity-Arijit Singh¦canonical_name=Arijit Singh】 ka gana baja du"
        if "movie" in low:
            return "Movie Tool Aaj 3 Idiots dekho Boss mood fresh ho jayega"
        if "game" in low:
            return "Game Tool Chalo Guess Number khelte hai 1 se 10 me number socho"
        if "alarm" in low:
            return "Alarm Tool Kitne baje ka Alarm lagau"
        if "food" in low or "khana" in low:
            return "Food Tool Aaj Paneer Butter Masala khao Boss"
        if "chai" in low:
            return "Chai Tool Ek kadak Chai ho jaye Boss"
        if "coffee" in low:
            return "Coffee Tool Ek Hot Coffee bana du Boss"
        if "cricket" in low:
            return "Cricket Tool Aaj India jeetegi Boss 【entity-Kohli¦canonical_name=Virat Kohli】 century marega"
        if "study" in low or "exam" in low:
            return "Study Tool 25 min padho 5 min break lo Best hai"
        if "money" in low or "paisa" in low:
            return "Money Tool Roz 100 bachao mahine me 3000"
        if "health" in low:
            return "Health Tool Roz 8 glass paani piyo 7 ghante soyo"
        if "travel" in low:
            return "Travel Tool Manali ghumne chale Boss Baraf dekhne me maza ayega"
        if "family" in low:
            return "Family Tool Family sabse pehle hai Boss"
        if "thank" in low:
            return "Are Boss Thanks ki kya baat hai Tumhare liye to sab kuch"
        if "sorry" in low:
            return "Are koi baat nahi Boss Maaf kiya"
        if "bye" in low:
            return "Bye Boss Jaldi wapas aana Miss karungi"
        if "ok" in low:
            return "Ok Boss Done"
        return "Samajh gayi Boss 125 Tools me se kuch bhi likho time joke calculator todo"

    def send(e):
        if not txt.value:
            return
        text = txt.value
        add("You", text, "white")
        txt.value = ""
        ans = run(text)
        add("MYRA", ans, "#FF6B6B")
        speak(ans)

    # VOICE - MYRA Tumhari Awaaz Sunegi
    def listen_voice(e):
        add("MYRA", "Boliye Boss Main sunn rahi hu...", "yellow")
        if not VOICE_ON:
            add("MYRA", "Voice ke liye Mic Permission do Boss", "yellow")
            return
        try:
            r = sr.Recognizer()
            with sr.Microphone() as source:
                audio = r.listen(source, timeout=5)
                text = r.recognize_google(audio, language="hi-IN")
                add("You Voice", text, "white")
                ans = run(text)
                add("MYRA", ans, "#FF6B6B")
                speak(ans)
        except:
            add("MYRA", "Awaaz saaf nahi aayi Boss Dobara bolo", "yellow")

    txt = ft.TextField(hint_text="MYRA 125 Tools + Voice Kuch bhi likho", bgcolor="#222222", color="white", expand=True)
    btn = ft.ElevatedButton("Send", on_click=send)
    mic_btn = ft.ElevatedButton("Mic", on_click=listen_voice)

    page.add(
        ft.Text("MYRA", size=30, color="white", text_align=ft.TextAlign.CENTER),
        ft.Text("125 Tools + Voice - Tum Bolo Main Sunungi", size=14, color="grey", text_align=ft.TextAlign.CENTER),
        chat,
        ft.Row([txt, btn, mic_btn])
    )

ft.run(main)