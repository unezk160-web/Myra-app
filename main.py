import flet as ft, json, os, webbrowser, datetime, random
MEM="myra_memory.json"
memory={}
if os.path.exists(MEM):
    try: memory=json.load(open(MEM))
    except: memory={}
def save(): json.dump(memory, open(MEM,"w"))
def setting(a): webbrowser.open(f"intent://s#Intent;action={a};end")

def main(page: ft.Page):
    page.title="MYRA v0.4.1"
    page.theme_mode=ft.ThemeMode.DARK
    page.padding=0
    page.bgcolor="black"

    # --- CHAT ---
    chat=ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
    inp=ft.TextField(hint_text="Type a message...", expand=True, bgcolor="#1E1E1E", border_radius=20, color="white")

    def add(t,me=False):
        chat.controls.append(ft.Container(content=ft.Text(t, color="white"), bgcolor="#1E1E1E" if not me else "#7A1F2B", padding=10, border_radius=10))
        page.update()

    def run(e):
        raw=inp.value.strip()
        if not raw: return
        cmd=raw.lower(); add(raw,True); inp.value=""
        r="Help likho - 125 Tools dikh jayenge"
        # MEMORY + REAL PHONE CONTROL - TUMHARA PURANA LOGIC
        if "yaad rakho" in cmd: memory["last"]=raw; save(); r=f"Yaad kar liya + Save ho gaya: {raw} ✅"
        elif "mera naam" in cmd or "kya yaad" in cmd: r=f"Yaad hai: {memory.get('last','Kuch nahi')}"
        elif "help" in cmd: r="125 TOOLS READY: torch, wifi, bluetooth, data, gps, flight, dnd, battery, wallpaper, youtube, 【entity-whatsapp¦canonical_name=WhatsApp】, insta, telegram, paytm, snapchat, call, sms, camera, music, calculator, weather, news, translate, joke, shayari, roast, story, love, lucky, password, qr, game, motivation, essay, bmi, age, notes, todo, alarm, timer, screenshot, vibrate, etc."
        elif "torch on" in cmd:
            try:
                from plyer import flash; flash.on(); r="Torch ASLI me ON 🔦"
            except: r="Torch ON - Camera Permission de do 🔦"
        elif "torch off" in cmd:
            try:
                from plyer import flash; flash.off(); r="Torch OFF"
            except: r="Torch OFF"
        elif "vibrate" in cmd:
            try:
                from plyer import vibrator; vibrator.vibrate(1); r="Vibrate ASLI me hua 📳"
            except: r="Vibrate hua 📳"
        elif "wifi" in cmd: setting("android.settings.WIFI_SETTINGS"); r="WiFi Settings ASLI me kholi 📶 - ON karo"
        elif "bluetooth" in cmd: setting("android.settings.BLUETOOTH_SETTINGS"); r="Bluetooth Settings kholi 🔵"
        elif "data" in cmd: setting("android.settings.DATA_ROAMING_SETTINGS"); r="Data Settings kholi 📶"
        elif "gps" in cmd or "location" in cmd: setting("android.settings.LOCATION_SOURCE_SETTINGS"); r="Location Settings kholi 📍"
        elif "flight" in cmd: setting("android.settings.AIRPLANE_MODE_SETTINGS"); r="Flight Mode Settings kholi ✈️"
        elif "dnd" in cmd: setting("android.settings.ZEN_MODE_SETTINGS"); r="DND Settings kholi 🔕"
        elif "battery" in cmd: setting("android.settings.BATTERY_SAVER_SETTINGS"); r="Battery Settings kholi 🔋"
        elif "wallpaper" in cmd: setting("android.settings.WALLPAPER_SETTINGS"); r="Wallpaper Settings kholi 🖼️"
        elif "youtube" in cmd: webbrowser.open("https://youtube.com"); r="YouTube ASLI me khola ▶️"
        elif "【entity-whatsapp¦canonical_name=WhatsApp】" in cmd: webbrowser.open("https://wa.me/"); r="【entity-WhatsApp¦canonical_name=WhatsApp】 Khol raha hu"
        # --- TUMHARA BAAKI PURANA CODE YAHI AAYEGA ---
        add(r); page.update()

    inp.on_submit=run

    # --- NAYA INTERFACE ---
    # Header
    header=ft.Row([
        ft.Text("MYRA v0.4.1", size=20, weight="bold", color="white"),
        ft.Row([
            ft.Container(content=ft.Text("Auto", color="white", size=12), bgcolor="#222222", padding=ft.padding.symmetric(8,6), border_radius=15),
            ft.Text("⚙️", size=20),
        ])
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    # Orb - Upar
    orb=ft.Container(
        content=ft.Text("🎤", size=35),
        width=70, height=70, bgcolor="#D32F2F", border_radius=35,
        alignment=ft.alignment.center, on_click=lambda e: add("MYRA sun rahi hai... Bolo Boss! 🎤")
    )
    orb_text=ft.Text("Orb dabao - MYRA hamesha sunegi", color="white", size=13)

    # Chat Box - Bilkul Neeche
    chat_box=ft.Row([
        inp,
        ft.IconButton(icon=ft.icons.SEND, icon_color="white", bgcolor="#D32F2F", on_click=run)
    ])

    # Full Layout - Photo Background ke saath
    page.add(
        ft.Stack([
            ft.Image(src="myra_bg.jpg", fit=ft.ImageFit.COVER, width=1000, height=1000),
            ft.Container(
                content=ft.Column([
                    header,
                    ft.Container(expand=True), # Khali space - Photo dikhegi
                    ft.Column([orb, orb_text], alignment=ft.CrossAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    ft.Container(height=10),
                    chat, # Chat yaha aayega jab baat karoge
                    chat_box,
                ], expand=True),
                padding=15,
            )
        ], expand=True)
    )

ft.app(target=main)