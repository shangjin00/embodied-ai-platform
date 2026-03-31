class PDP:
    def __init__(self, opa):
        self.opa = opa

    def decide(self, request: dict) -> bool:
        print(f"[PDP] 策略决策中...")
        decision = self.opa.evaluate(request)
        return decision
