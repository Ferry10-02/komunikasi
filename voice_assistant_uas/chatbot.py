from ollama_client import OllamaClient


class Chatbot:

    def __init__(self, db, tts, ollama_model="llama3.2:1b"):
        self.db = db
        self.tts = tts
        self.ollama = OllamaClient(model=ollama_model)

    def get_response(self, text):
        text = text.strip()

        if not text:
            response = "Saya tidak mendengar apa-apa."
        elif "keluar" in text.lower():
            response = "Sampai jumpa."
        else:
            try:
                response = self.ollama.ask(text)
            except Exception as e:
                print("Ollama Error:", e)
                response = "Maaf, terjadi kesalahan saat mengambil jawaban dari Ollama."

        try:
            self.db.save_message("user", text)
            self.db.save_message("assistant", response)
        except Exception as e:
            print("Database Error:", e)

        self.tts.say(response)

        return response