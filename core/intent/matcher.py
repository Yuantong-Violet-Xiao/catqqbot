import numpy as np
import random

class IntentMatcher:
    def __init__(self, threshold: float):
        self.threshold = threshold

    def match(self, query_emb, intent_set):
        best_score = 0
        best_intent = None

        for intent, embs in intent_set.embeddings.items():
            scores = np.dot(embs, query_emb)
            score = float(scores.max())

            if score > best_score:
                best_score = score
                best_intent = intent

        if best_score >= self.threshold:
            replies = intent_set.intents[best_intent]["reply"]
            return random.choice(replies), best_score

        return None, 0.0