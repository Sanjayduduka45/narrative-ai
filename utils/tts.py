from gtts import gTTS
import os


def text_to_speech(text):
    os.makedirs("temp", exist_ok=True)

    file_path = "temp/story.mp3"

    tts = gTTS(text=text)
    tts.save(file_path)

    return file_path