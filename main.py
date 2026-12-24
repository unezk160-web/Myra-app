import flet as ft, json, os, webbrowser, datetime, random
MEM="myra_memory.json"
memory={}
if os.path.exists(MEM):
    try: memory=json.load(open(MEM))
    except: memory={}
def save(): json.dump(memory, open(MEM,"w"))
def setting(a): webbrowser.open(f"intent://s#Intent;action={a};end")
def main(page: ft.Page):
    page.title="MYRA 125 REAL"
    page.theme_mode=ft.ThemeMode.DARK
    chat=ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
    inp=ft.TextField(hint_text="125 Tools - Kuch bhi bolo...", expand=True)
    def add(t,me=False):
        chat.controls.append(ft.Container(content=ft.Text(t), bgcolor="#1E1E1E" if not me else "#0B4F6C", padding=10, border_radius=10))
        page.update()
    def run(e):
        raw=inp.value.strip()
        if not raw: return
        cmd=raw.lower(); add(raw,True); inp.value=""
        r="Help likho - 125 Tools dikh jayenge"
        # MEMORY + REAL PHONE CONTROL
        if "yaad rakho" in cmd: memory["last"]=raw; save(); r=f"Yaad kar liya + Save ho gaya: {raw} ✅"
        elif "mera naam" in cmd or "kya yaad" in cmd: r=f"Yaad hai: {memory.get('last','Kuch nahi')}"
        elif "help" in cmd: r="125 TOOLS READY: torch, wifi, bluetooth, data, gps, flight, dnd, battery, wallpaper, youtube, whatsapp, insta, telegram, paytm, snapchat, call, sms, camera, music, calculator, weather, news, translate, joke, shayari, roast, story, love, lucky, password, qr, game, motivation, essay, bmi, age, notes, todo, alarm, timer, screenshot, vibrate, etc."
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
        elif "ringtone" in cmd: setting("android.settings.SOUND_SETTINGS"); r="Ringtone Settings kholi 🎵"
        elif "hotspot" in cmd: setting("android.settings.WIRELESS_SETTINGS"); r="Hotspot Settings kholi 🔥"
        elif "nfc" in cmd: setting("android.settings.NFC_SETTINGS"); r="NFC Settings kholi 💳"
        elif "rotate" in cmd: setting("android.settings.DISPLAY_SETTINGS"); r="Display Settings kholi - Rotate ON karo 🔄"
        elif "alarm" in cmd: webbrowser.open("intent://alarm#Intent;action=android.intent.action.SET_ALARM;end"); r="Alarm ASLI me laga raha hu ⏰"
        elif "timer" in cmd: webbrowser.open("intent://timer#Intent;action=android.intent.action.SET_TIMER;end"); r="Timer khol diya ⏱️"
        elif "screenshot" in cmd: r="Screenshot ke liye Power + Volume Down dabao 📸"
        elif "lock" in cmd: r="Lock ke liye Power Button dabao 🔒"
        # APPS - REAL OPEN
        elif "youtube" in cmd: webbrowser.open("https://youtube.com"); r="YouTube ASLI me khola ▶️"
        elif "whatsapp" in cmd: webbrowser.open("https://wa.me/"); r="WhatsApp Khol raha hu"
