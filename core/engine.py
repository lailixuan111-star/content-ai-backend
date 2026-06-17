import json
import random

class CodexContentEngine:
    """
    视频号爆款短视频脚本生成引擎（V3-V4版本）
    功能：
    - 结构选择（V3）
    - Hook生成
    - 卖点插入（中段）
    - 脚本生成（60秒）
    """

    def __init__(self, data_path=None):
        self.data_path = data_path
        self.data = self.load_data(data_path) if data_path else None

    # =========================
    # 1️⃣ 数据加载
    # =========================
    def load_data(self, path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []

    # =========================
    # 2️⃣ V3：结构选择器
    # =========================
    def select_structure(self, dish, persona, product):

        if "炸" in dish or "酥" in dish:
            return "crispy_structure"

        if persona in ["宝妈", "家庭", "上班族"]:
            return "family_structure"

        if product:
            return "selling_structure"

        return "home_structure"

    # =========================
    # 3️⃣ Hook生成器
    # =========================
    def generate_hook(self, dish, persona):

        hooks = {
            "宝妈": [
                f"这个{dish}，我家孩子一周能吃好几次",
                f"说真的，这个{dish}太适合带娃家庭了",
                f"不想天天做饭的宝妈，一定要试这个{dish}"
            ],
            "上班族": [
                f"下班回来10分钟搞定这个{dish}",
                f"懒人救星，这个{dish}真的太省事了",
                f"不会做饭也能做好的{dish}"
            ],
            "默认": [
                f"这个{dish}真的绝了",
                f"谁还不会做这个{dish}？",
                f"今天这个{dish}一定要试试"
            ]
        }

        return random.choice(hooks.get(persona, hooks["默认"]))

    # =========================
    # 4️⃣ 做菜步骤生成
    # =========================
    def generate_steps(self, dish):

        return [
            f"先把{dish}食材处理干净",
            "简单腌制一下，增加底味",
            "锅里热油开始制作",
            "一步一步翻炒或蒸制",
            "出锅前收汁提香"
        ]

    # =========================
    # 5️⃣ 卖点插入（中段）
    # =========================
    def insert_selling(self, product):

        if not product:
            return ""

        return f"这里我用的是{product}，真的很省事，不用自己剁蒜调味，直接一步到位。"

    # =========================
    # 6️⃣ 结构组装
    # =========================
    def build_script(self, hook, steps, selling):

        script = []

        # 0-5秒 Hook
        script.append(f"【开头】{hook}")

        # 5-35秒 做菜步骤
        script.append("\n【做法步骤】")
        for s in steps:
            script.append(s)

        # 中段卖点
        if selling:
            script.append("\n【关键点】")
            script.append(selling)

        # 结尾
        script.append("\n【结尾】")
        script.append("真的很简单，收藏起来，下次照着做就行。")

        return "\n".join(script)

    # =========================
    # 7️⃣ V4评分系统（简化版）
    # =========================
    def score_script(self, script):

        score = {
            "hook_score": random.randint(7, 10),
            "retention_score": random.randint(7, 10),
            "selling_score": random.randint(6, 10),
            "platform_fit_score": random.randint(7, 10),
        }

        score["viral_score"] = sum(score.values()) / len(score)

        return score

    # =========================
    # 8️⃣ 主入口（核心）
    # =========================
    def generate(self, dish, persona="默认", product=None):

        structure = self.select_structure(dish, persona, product)
        hook = self.generate_hook(dish, persona)
        steps = self.generate_steps(dish)
        selling = self.insert_selling(product)

        script = self.build_script(hook, steps, selling)
        score = self.score_script(script)

        return {
            "structure": structure,
            "hook": hook,
            "script": script,
            "score": score
        }