import sounddevice as sd
import soundfile as sf
import tempfile
import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def record_audio(duration=4, fs=16000):
    print("🎙️ Listening...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
    sd.wait()
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    sf.write(tmp.name, audio, fs)
    return tmp.name

def transcribe(file_path):
    with open(file_path, "rb") as f:
        result = openai.audio.transcriptions.create(file=f, model="whisper-1")
    return result.text.strip()

