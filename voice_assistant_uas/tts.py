from gtts import gTTS
from playsound import playsound
import os


class TTS:

    def __init__(self):
        pass

    def say(self, text):

        try:

            filename = "voice.mp3"

            tts = gTTS(
                text=text,
                lang="id",
                slow=False
            )

            tts.save(filename)

            playsound(filename)

            if os.path.exists(filename):
                os.remove(filename)

        except Exception as e:
            print("TTS Error:", e)