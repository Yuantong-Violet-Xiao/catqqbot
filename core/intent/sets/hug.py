from .base import IntentSet

class HugIntentSet(IntentSet):
    def __init__(self):
        super().__init__(
            name="hug",
            intents={
                "hug": {
                    "examples": [
                        "抱抱", "给我抱抱", "想被抱", "要抱", "抱", "抱猫", "抱抱猫"
                    ],
                    "reply": [
                        "（抱紧）",
                        "抱抱~",
                        "贴贴~",
                        "呜喵！（扑过来抱）"
                    ]
                }
            }
        )