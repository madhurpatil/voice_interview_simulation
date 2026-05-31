import speech_recognition as sr

class MicrophoneInput:

    def __init__(self):
        self.recognizer = sr.Recognizer()

    def listen(self, timeout=10):
        try:
            with sr.Microphone() as source:
                print("\nListening...")
                self.recognizer.adjust_for_ambient_noise(source)

                audio = self.recognizer.listen(
                    source,
                    timeout=timeout
                )

                return audio

        except sr.WaitTimeoutError:
            raise TimeoutError("No speech detected.")