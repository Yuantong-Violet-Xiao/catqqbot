from intent.router import LightIntentRouter
from intent.sets.cat import CatIntentSet
from intent.sets.hug import HugIntentSet

router = LightIntentRouter(
    model_path="./models/bge-small-zh",
    threshold=0.75
)

router.add_intent_set(CatIntentSet())
router.add_intent_set(HugIntentSet())

print(router.match("来摸摸你"))
print(router.match("可以抱一下吗"))
print(router.match("你好"))