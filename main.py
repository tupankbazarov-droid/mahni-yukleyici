import os
import threading
import time

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.clock import Clock

try:
    import certifi
    os.environ["SSL_CERT_FILE"] = certifi.where()
except ImportError:
    pass

DOWNLOAD_DIR = "/storage/emulated/0/Download"
DELAY_SECONDS = 5


class Root(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.links = TextInput(hint_text="Linkləri bura yapışdır", size_hint_y=0.55)
        self.button = Button(text="Yüklə", size_hint_y=0.1)
        self.status = Label(text="Hazırdır", size_hint_y=0.35,
                            halign="center", valign="middle")
        self.status.bind(size=lambda w, s: setattr(w, "text_size", s))
        self.button.bind(on_press=self.start)
        self.add_widget(self.links)
        self.add_widget(self.button)
        self.add_widget(self.status)

    def set_status(self, text):
        Clock.schedule_once(lambda dt: setattr(self.status, "text", text))

    def start(self, *args):
        urls = [u.strip() for u in self.links.text.splitlines() if u.strip()]
        if not urls:
            self.status.text = "Link yoxdur"
            return
        self.button.disabled = True
        threading.Thread(target=self.run, args=(urls,), daemon=True).start()

    def run(self, urls):
        ok, error = 0, ""
        try:
            from yt_dlp import YoutubeDL
            opts = {
                "format": "bestaudio[ext=m4a]/bestaudio/best",
                "outtmpl": os.path.join(DOWNLOAD_DIR, "%(title).80s.%(ext)s"),
                "noplaylist": True,
                "quiet": True,
            }
            for i, url in enumerate(urls, 1):
                self.set_status(f"{i}/{len(urls)} yüklənir...")
                try:
                    with YoutubeDL(opts) as ydl:
                        ydl.extract_info(url, download=True)
                    ok += 1
                except Exception as e:
                    error = str(e)[-300:]
                if i < len(urls):
                    time.sleep(DELAY_SECONDS)
        except Exception as e:
            error = str(e)[-300:]
        self.set_status(f"Uğurlu: {ok}/{len(urls)}\n{error}")
        Clock.schedule_once(lambda dt: setattr(self.button, "disabled", False))


class MahniApp(App):
    def build(self):
        return Root()


if __name__ == "__main__":
    MahniApp().run()
