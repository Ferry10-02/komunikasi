import speech_recognition as sr


class SpeechRecognizer:

    def __init__(self):
        self.recognizer = sr.Recognizer()

    def listen_once(self):

        with sr.Microphone() as source:

            print("🎤 Silakan berbicara...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            try:

                audio = self.recognizer.listen(
                    source,
                    timeout=5
                )

                text = self.recognizer.recognize_google(
                    audio,
                    language="id-ID"
                )

                return text.lower()

            except sr.UnknownValueError:
                print("Suara tidak dikenali")
                return ""

            except sr.RequestError:
                print("Koneksi speech recognition gagal")
                return ""

            except Exception as e:
                print("Error:", e)
                return ""

    def listen(self):
        return self.listen_once()