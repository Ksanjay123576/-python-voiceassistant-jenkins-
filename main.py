from speech import speak, take_command
from apps import (
    open_notepad,
    open_calculator,
    open_paint,
    open_command_prompt,
)
from Browser import (
    open_google,
    open_youtube,
    open_github,
    open_linkedin,
)
from search import google_search
from utils import get_date
from weather import get_weather
from wikipedia_helper import search_wikipedia
from calculator import calculate
from ai import ask_ai

# -------------------- GUI Callbacks --------------------

gui_callback = None
status_callback = None


def set_gui_callback(callback):
    global gui_callback
    gui_callback = callback


def set_status_callback(callback):
    global status_callback
    status_callback = callback


def update_status(status):
    if status_callback:
        status_callback(status)


def reply(message):
    if gui_callback:
        gui_callback("Jenkins", message)

    update_status("Speaking")

    speak(message)

    update_status("Ready")


# -------------------- Main Assistant --------------------

def start_jenkins():

    reply("Hello Sanjay. I am Jenkins. How can I help you?")

    no_command_count = 0

    while True:

        update_status("Listening")

        command = take_command()

        update_status("Ready")

        if command and gui_callback:
            gui_callback("You", command)

        if not command:
            no_command_count += 1

            if no_command_count >= 3:
                reply("No command received three times. Closing the assistant.")
                break

            reply("I didn't hear anything. Please try again.")
            continue

        no_command_count = 0

        # ---------------- Greetings ----------------

        if "hello" in command:
            reply("Hello Sanjay.")

        elif "your name" in command:
            reply("My name is Jenkins.")

        elif "how are you" in command:
            reply("I am fine. Thank you for asking.")

        # ---------------- Applications ----------------

        elif "open notepad" in command:
            reply("Opening Notepad.")
            open_notepad()

        elif "open calculator" in command:
            reply("Opening Calculator.")
            open_calculator()

        elif "open paint" in command:
            reply("Opening Paint.")
            open_paint()

        elif "open cmd" in command:
            reply("Opening Command Prompt.")
            open_command_prompt()

        # ---------------- Date ----------------

        elif "date" in command:
            today = get_date()
            reply(f"Today is {today}")

        # ---------------- Browser ----------------

        elif "open google" in command:
            reply("Opening Google.")
            open_google()

        elif "open youtube" in command:
            reply("Opening YouTube.")
            open_youtube()

        elif "open github" in command:
            reply("Opening GitHub.")
            open_github()

        elif "open linkedin" in command:
            reply("Opening LinkedIn.")
            open_linkedin()

        # ---------------- Google Search ----------------

        elif "search" in command:

            reply("What should I search for?")

            query = take_command()

            if not query:
                reply("I did not get that. Please try again.")
                continue

            reply(f"Searching Google for {query}")

            google_search(query)

        # ---------------- Weather ----------------

        elif "weather" in command:

            reply("Tell me the city name.")

            city = take_command()

            if not city:
                reply("I did not get the city name.")
                continue

            weather = get_weather(city)

            print(weather)

            reply(f"The weather in {city} is {weather}")

        # ---------------- Wikipedia ----------------

        elif "who is" in command or "what is" in command:

            query = (
                command.replace("who is", "")
                .replace("what is", "")
                .strip()
            )

            if not query:
                reply("Please tell me what you want to know.")
                continue

            reply(f"Searching Wikipedia for {query}")

            result = search_wikipedia(query)

            print(result)

            reply(result)

        # ---------------- Calculator ----------------

        elif "calculate" in command:

            answer = calculate(command)

            if answer is None:
                reply("Sorry, I could not calculate that.")
            else:
                reply(f"The answer is {answer}")

        # ---------------- AI ----------------

        elif "ask ai" in command:

            reply("What would you like to ask?")

            question = take_command()

            if not question:
                reply("I did not hear your question.")
                continue

            update_status("Thinking")

            reply("Thinking...")

            answer = ask_ai(question)

            update_status("Ready")

            print(answer)

            reply(answer)

        # ---------------- Exit ----------------

        elif "exit" in command or "bye" in command:

            reply("Closing the assistant.")

            break

        # ---------------- Unknown ----------------

        else:

            reply("Sorry, I didn't understand that. Please try again.")


if __name__ == "__main__":
    start_jarvis()