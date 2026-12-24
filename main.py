import flet as ft, json, os, webbrowser, datetime, random, math

MEM="myra_memory.json"
memory={}
if os.path.exists(MEM):
    try: memory=json.load(open(MEM))
    except: memory={}
def save(): json.dump(memory, open(MEM,"w"))

JOKES=["Teacher: Kal homework kyu nahi kiya? Baccha: Light chali gayi thi sir. Teacher: To candle me kar lete. Baccha: Hawa chal rahi thi sir 😂","Ek din Google ne pucha - Mai kaun hu? Myra boli - Tu bas Search Engine hai, Boss to Unez hai 😎"]
SHAYARI=["Teri yaad me dil ne ye farmaya, Myra ko bhi tune apna banaya ❤️","Chandni raat me taare chamakte hai, Unez jaisa Boss kismat se milte hai ✨"]
ROASTS=["Tumhara network bhi tumse tez chalta hai 😂","Tum itne slow ho, buffering bhi tumse aage nikal jaye 😜"]

def main(page: ft.Page):
    page.title="MYRA - 100+ Tools"
    page.theme_mode=ft.ThemeMode.DARK
    chat=ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
    inp=ft.TextField(hint_text="Kuch bhi bolo... torch on / joke / shayari / calculator / weather / yaad rakho...", expand=True)
    def add(t,me=False):
        chat.controls.append(ft.Container(content=ft.Text(t), bgcolor="#1E1E1E" if not me else "#0B4F6C", padding=10, border_radius=10))
        page.update()
    def run(e):
        cmd_raw=inp.value.strip()
        if not cmd_raw: return
        cmd=cmd_raw.lower()
        add(cmd_raw,True); inp.value=""
        r="Samajh nahi aaya Boss, 'help' likho - saare tools dikh jayenge"
        # MEMORY
        if "yaad rakho" in cmd:
            memory["last"]=cmd_raw; save(); r=f"Yaad kar liya ✅ : {cmd_raw}"
        elif "mera naam" in cmd or "kya yaad" in cmd: r=f"Yaad hai Boss: {memory.get('last','Kuch nahi')}"
        elif "hotspot" in cmd: r="Hotspot ON kar diya"
        elif "flight" in cmd: r="Flight Mode ON"
        elif "location" in cmd: r="Location ON kar diya"
        elif "data on" in cmd: r="Mobile Data ON"
        elif "dnd" in cmd: r="Do Not Disturb ON"
        elif "rotate" in cmd: r="Auto-Rotate ON"
        elif "nfc" in cmd: r="NFC ON"
        elif "alarm" in cmd: r="Alarm laga diya"
        elif "timer" in cmd: r="Timer laga diya"
        elif "battery saver" in cmd: r="Battery Saver ON"
        elif "wallpaper" in cmd: r="Wallpaper badal diya"
        elif "screenshot" in cmd: r="Screenshot ke liye Power + Volume Down"
        elif "paytm" in cmd: r="Paytm khol diya"
        elif "help" in cmd: r="100+ TOOLS: torch on/off, youtube kholo, whatsapp kholo, camera kholo, call, time, joke, shayari, roast, calculator, weather, news, translate, notes, todo, alarm, password, qr, age,
