import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import pyttsx3
import json
import datetime

model = Model("model")
recognizer = KaldiRecognizer(model, 16000)
audio_queue = queue.Queue()
tts_engine = pyttsx3.init()

def callback(indata, frames, time, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))

def process_query(query):
    query = query.lower()
    if "time" in query:
        now = datetime.datetime.now().strftime("%H:%M")
        response  = f"The current time is {now}"
    elif "date" in query:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        response = f"Today's date is {today}"
    else:
        response = "I'm sorry, I didn't understand that"
    return response

def speak(text):
    tts_engine.say(text)
    tts.engine.runAndWait()

def main():
    print("Listening.... (say 'exit' to stop)")

    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1, callback=callback):
        while True:
            data = audio_queue.get()

            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                query = result.get("text","")

                if query:
                    print("You said:" ,query)
                    if not process_query(query):
                        break

if __name__ == "__main__":
    main()