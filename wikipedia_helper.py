import wikipedia

def search_wikipedia(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        return summary

    except wikipedia.exceptions.DisambiguationError as e:
        return f"There are multiple results. Try being more specific. For example: {e.options[0]}"

    except wikipedia.exceptions.PageError:
        return "Sorry, I couldn't find anything on Wikipedia."

    except Exception as e:
        return f"An error occurred: {e}"