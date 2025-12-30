from .base import IntentSet

class CatIntentSet(IntentSet):
    def __init__(self):
        super().__init__(
            name="cat",
            intents={
                "cat_pat": {
                    "examples": [
                        "摸摸猫", "rua", "摸猫", "撸猫", "摸", "撸", "猫摸"
                    ],
                    "reply": [
                        "喵呜~",
                        "呼噜呼噜~",
                        "猫猫被摸到惹！",
                        "呼噜噜~（露出肚子）"
                    ]
                }
            }
        )