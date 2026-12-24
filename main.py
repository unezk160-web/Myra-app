import flet as ft
import requests

def main(page: ft.Page):
    page.title = "Myra"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0B0F14"

    chat = ft.ListView(expand=True, spacing=10, auto_scroll=True)
    inp = ft.TextField(hint_text="Myra se kuch bolo...", expand=True, border_radius=20)

    def send(e):
        if not inp.value: return
        chat.controls.append(ft.Text(f"Tum: {inp.value}", color="white"))
        try:
            r = requests.post("http://127.0.0.1:8765/api/chat", json={"text": inp.value}, headers={"X-Myra-Token": "myra123"}, timeout=30)
            chat.controls.append(ft.Text(f"Myra: {r.json().get('reply','...')}", color="#00E5FF"))
        except Exception as ex:
            chat.controls.append(ft.Text(f"Error: Server band hai! Pehle myra-termux chalao", color="red"))
        inp.value = ""
        page.update()

    page.add(
        ft.Text("✨ MYRA ✨", size=30, weight="bold", color="#00E5FF", text_align="center"),
        chat,
        ft.Row([inp, ft.IconButton(ft.icons.SEND, on_click=send)])
    )

ft.app(target=main)
