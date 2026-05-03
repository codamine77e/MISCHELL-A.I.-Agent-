import tkinter as tk
import threading
import speech_recognition as sr
import pyttsx3

class SpeechManager:
    def __init__(self):
        # Initialize the TTS engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)     # Speed of speech
        self.engine.setProperty('volume', 0.9)   # Volume (0.0 to 1.0)

        # Initialize the speech recognizer and microphone
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    def speak(self, text):
        """Speak the given text using the TTS engine."""
        self.engine.say(text)
        self.engine.runAndWait()

    def listen_and_insert(self, text_widget, status_label):
        """
        Listens to the microphone, converts speech to text,
        inserts the text into the provided text widget, and speaks it.
        Runs in a separate thread to keep the GUI responsive.
        """
        try:
            # Adjust for ambient noise (optional, improves accuracy)
            with self.microphone as source:
                status_label.config(text="Listening... Adjusting for noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                status_label.config(text="Listening... Say something:")
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)

            status_label.config(text="Recognizing...")
            # Use Google Web Speech API (requires internet)
            text = self.recognizer.recognize_google(audio, language="en-US")

            # Insert text into the text widget (must be done in the main thread)
            text_widget.delete(0, tk.END)   # Clear any existing text
            text_widget.insert(0, text)     # Insert the recognized text

            # Speak the recognized text
            self.speak(text)

            status_label.config(text="Ready")

        except sr.WaitTimeoutError:
            status_label.config(text="Timeout: No speech detected")
        except sr.UnknownValueError:
            status_label.config(text="Could not understand audio")
        except sr.RequestError as e:
            status_label.config(text=f"Recognition error: {e}")
        except Exception as e:
            status_label.config(text=f"Unexpected error: {e}")

    def on_speak_button_click(self, text_widget, status_label):
        """Start the listening process in a background thread."""
        threading.Thread(target=self.listen_and_insert, args=(text_widget, status_label), daemon=True).start()

# ------------------ Text-to-Speech Setup ------------------
engine = pyttsx3.init()
engine.setProperty('rate', 150)     # Speed of speech
engine.setProperty('volume', 0.9)   # Volume (0.0 to 1.0)

def speak(text):
    """Speak the given text using the TTS engine."""
    engine.say(text)
    engine.runAndWait()

# ------------------ Speech Recognition Setup ------------------
recognizer = sr.Recognizer()
microphone = sr.Microphone()

def listen_and_insert(text_widget, status_label):
    """
    Listens to the microphone, converts speech to text,
    inserts the text into the provided text widget, and speaks it.
    Runs in a separate thread to keep the GUI responsive.
    """
    try:
        # Adjust for ambient noise (optional, improves accuracy)
        with microphone as source:
            status_label.config(text="Listening... Adjusting for noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            status_label.config(text="Listening... Say something:")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

        status_label.config(text="Recognizing...")
        # Use Google Web Speech API (requires internet)
        text = recognizer.recognize_google(audio, language="en-US")

        # Insert text into the text widget (must be done in the main thread)
        text_widget.delete(0, tk.END)   # Clear any existing text
        text_widget.insert(0, text)     # Insert the recognized text

        # Speak the recognized text
        speak(text)

        status_label.config(text="Ready")

    except sr.WaitTimeoutError:
        status_label.config(text="Timeout: No speech detected")
    except sr.UnknownValueError:
        status_label.config(text="Could not understand audio")
    except sr.RequestError as e:
        status_label.config(text=f"Recognition error: {e}")
    except Exception as e:
        status_label.config(text=f"Unexpected error: {e}")

def on_speak_button_click(text_widget, status_label):
    """Start the listening process in a background thread."""
    threading.Thread(target=listen_and_insert, args=(text_widget, status_label), daemon=True).start()

# ------------------ GUI ------------------
def main():
    root = tk.Tk()
    root.title("Voice Command to Text Box")
    root.geometry("500x200")

    # Text box (Entry widget) where the recognized speech will appear
    text_box = tk.Entry(root, font=("Arial", 14), width=40)
    text_box.pack(pady=20)

    # Button to trigger listening
    speak_btn = tk.Button(root, text="🎤 Speak", font=("Arial", 12),
    command=lambda: on_speak_button_click(text_box, status_label))
    speak_btn.pack(pady=10)

    # Status label to show what's happening
    status_label = tk.Label(root, text="Ready", font=("Arial", 10))
    status_label.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()