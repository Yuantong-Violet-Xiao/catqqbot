class IntentSet:
    def __init__(self, name: str, intents: dict):
        self.name = name
        self.intents = intents
        self.embeddings = {}

    def build_embeddings(self, encoder):
        for intent, data in self.intents.items():
            self.embeddings[intent] = encoder.encode(data["examples"])