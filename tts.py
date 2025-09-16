import pyttsx3

settings = {
    "rate":125,
    "volume":1.0,
    "voice":1
}

engine = pyttsx3.init()
voices = engine.getProperty("voices")

def say(text: str = "Hello World") -> None:
    # Set all settings
    for setting in settings.keys():
        engine.setProperty(setting, settings[setting])
    # Speak
    engine.say(text)
    engine.runAndWait()


if __name__ == "__main__":
    # Test
    say("")