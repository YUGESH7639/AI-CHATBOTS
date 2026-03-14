import json
import random

with open("data/intents.json") as file:
    data = json.load(file)


def get_response(message):

    message = message.lower()

    for intent in data["intents"]:

        for pattern in intent["patterns"]:

            if pattern in message:
                return random.choice(intent["responses"])

    return "Sorry, I didn't understand your question."