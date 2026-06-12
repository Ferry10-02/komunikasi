from chatbot import Chatbot
from speech import SpeechRecognizer
from tts import TTS
from database import Database


def main():

    db = Database("voice_assistant.db")

    tts = TTS()

    recognizer = SpeechRecognizer()

    bot = Chatbot(
        db=db,
        tts=tts
    )

    print("=" * 50)
    print("VOICE ASSISTANT UAS")
    print("=" * 50)

    tts.say(
        "Halo, saya Voice Assistant berbasis Python. Silakan berbicara."
    )

    while True:

        try:

            print("\nMendengarkan...")

            user_text = recognizer.listen_once()

            if not user_text:
                continue

            print(f"User : {user_text}")

            response = bot.get_response(user_text)

            print(f"Bot  : {response}")

            if "keluar" in user_text:
                break

        except KeyboardInterrupt:
            print("\nProgram dihentikan.")
            break

        except Exception as e:
            print("Error:", e)

    db.close()

    print("Program selesai.")


if __name__ == "__main__":
    main()