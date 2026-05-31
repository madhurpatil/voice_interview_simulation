import speech_recognition as sr

class SpeechToText:

    def __init__(self):
        self.recognizer = sr.Recognizer()

    def convert(self, audio):

        try:
            text = self.recognizer.recognize_google(audio)

            print(f"\nCandidate: {text}")

            return text

        except sr.UnknownValueError:
            return "Could not understand."

        except sr.RequestError:
         raise ConnectionError(
        "Speech Recognition Service Unavailable"
    )

        except Exception:
         return "Could not understand."