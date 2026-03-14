import json
import random
import re
import nltk

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')

# Load intents
with open("intents.json") as file:
    data = json.load(file)


def normalize(text):
    """Lowercase, strip punctuation, trim whitespace."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    return text


def get_response(user_input):
    """
    Match user input to an intent using two strategies:
    1. Exact substring match (original behaviour)
    2. Keyword overlap match (counts how many words from the pattern appear in user input)
    Returns the best matching response, or a fallback.
    """
    user_clean = normalize(user_input)
    user_words = set(user_clean.split())

    best_intent = None
    best_score = 0

    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            pattern_clean = normalize(pattern)

            # Strategy 1: direct substring match — highest priority
            if pattern_clean in user_clean:
                return random.choice(intent["responses"])

            # Strategy 2: keyword overlap scoring
            pattern_words = set(pattern_clean.split())
            if len(pattern_words) == 0:
                continue
            overlap = len(pattern_words & user_words)
            score = overlap / len(pattern_words)

            if score > best_score:
                best_score = score
                best_intent = intent

    # Accept a match if at least 50% of pattern words are present
    if best_intent and best_score >= 0.5:
        return random.choice(best_intent["responses"])

    # Fallback suggestions
    fallbacks = [
        "I'm not sure about that. Try asking: 'latest news', 'Iran war', 'AI news', 'stock market', or 'help'.",
        "I didn't quite understand. Type 'help' to see all the topics I can answer.",
        "Hmm, I don't have info on that yet. Try 'help' to see what I know!"
    ]
    return random.choice(fallbacks)