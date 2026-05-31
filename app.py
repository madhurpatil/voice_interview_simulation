from microphone import MicrophoneInput
from speech_to_text import SpeechToText
from text_to_speech import TextToSpeech
from interviewer import AIInterviewer
from validator import Validator


def main():

    mic = MicrophoneInput()
    stt = SpeechToText()
    tts = TextToSpeech()
    interviewer = AIInterviewer()
    validator = Validator()

    results = []

    print("\n" + "=" * 50)
    print("VOICE INTERVIEW SIMULATION STARTED")
    print("=" * 50)

    while True:

        try:

            # Get Question
            question = interviewer.ask_question()

            if not question:
                break

            print(f"\nQuestion: {question}")

            # Speak Question
            tts.speak(question)

            # Listen for Candidate Response
            audio = mic.listen(timeout=10)

            # Convert Speech To Text
            answer = stt.convert(audio)

            print(f"\nCandidate Answer: {answer}")

            # STT Failure Handling
            if (
                answer == "Could not understand."
                or answer is None
                or answer.strip() == ""
            ):

                feedback = (
                    "Sorry, I could not understand your answer. "
                    "Let's move to the next question."
                )

                print("\nSTT Failure")

                tts.speak(feedback)

                validator.log(
                    f"STT Failure | Question: {question}"
                )

                results.append(
                    f"Question: {question}"
                )

                results.append(
                    "Answer: Not Recognized"
                )

                results.append(
                    f"Feedback: {feedback}"
                )

                continue

            # AI Evaluation
            feedback = interviewer.evaluate_answer(answer)

            print(f"\nFeedback: {feedback}")

            # Speak Feedback
            tts.speak(feedback)

            # Logging
            validator.log(
                f"Question: {question}"
            )

            validator.log(
                f"Answer: {answer}"
            )

            validator.log(
                f"Feedback: {feedback}"
            )

            # Save Results
            results.append(
                f"Question: {question}"
            )

            results.append(
                f"Answer: {answer}"
            )

            results.append(
                f"Feedback: {feedback}"
            )

        # -----------------------------
        # TIMEOUT HANDLING
        # -----------------------------
        except TimeoutError:

            timeout_message = (
                "You did not respond within 10 seconds."
            )

            print(f"\n{timeout_message}")

            tts.speak(timeout_message)

            validator.log(
                f"TIMEOUT | Question: {question}"
            )

            results.append(
                f"TIMEOUT | Question: {question}"
            )

            continue

        # -----------------------------
        # USER INTERRUPTION
        # CTRL + C
        # -----------------------------
        except KeyboardInterrupt:

            interruption_message = (
                "Interview interrupted by user."
            )

            print(
                f"\n{interruption_message}"
            )

            tts.speak(
                "Interview interrupted."
            )

            validator.log(
                interruption_message
            )

            results.append(
                interruption_message
            )

            break

        # -----------------------------
        # MICROPHONE ERROR
        # -----------------------------
        except OSError as e:

            error_message = (
                f"Microphone Error: {str(e)}"
            )

            print(
                f"\n{error_message}"
            )

            validator.log(
                error_message
            )

            results.append(
                error_message
            )

            break

        # -----------------------------
        # INTERNET/STT ERROR
        # -----------------------------
        except ConnectionError:

            error_message = (
                "Speech Recognition Service Unavailable"
            )

            print(
                f"\n{error_message}"
            )

            validator.log(
                error_message
            )

            results.append(
                error_message
            )

            break

        # -----------------------------
        # UNKNOWN ERROR
        # -----------------------------
        except Exception as e:

            error_message = (
                f"Unexpected Error: {str(e)}"
            )

            print(
                f"\n{error_message}"
            )

            validator.log(
                error_message
            )

            results.append(
                error_message
            )

            continue

    # ---------------------------------
    # GENERATE FINAL REPORT
    # ---------------------------------
    try:

        validator.generate_report(results)

        print("\nValidation report generated successfully.")

        tts.speak(
            "Interview completed successfully."
        )

    except Exception as e:

        print(
            f"\nReport Generation Failed: {str(e)}"
        )


if __name__ == "__main__":
    main()