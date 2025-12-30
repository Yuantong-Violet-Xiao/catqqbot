from .encoder import SentenceEncoder
from .matcher import IntentMatcher

class LightIntentRouter:
    def __init__(self, model_path: str, threshold: float = 0.75):
        self.encoder = SentenceEncoder(model_path)
        self.matcher = IntentMatcher(threshold)
        self.intent_sets = []

    def add_intent_set(self, intent_set):
        intent_set.build_embeddings(self.encoder)
        self.intent_sets.append(intent_set)

    def match(self, text: str):
        query_emb = self.encoder.encode([text])[0]

        best_reply = None
        best_score = 0

        for intent_set in self.intent_sets:
            reply, score = self.matcher.match(query_emb, intent_set)
            if score > best_score:
                best_score = score
                best_reply = reply

        return best_reply