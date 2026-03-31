class OPA:
    def evaluate(self, request: dict) -> bool:
        action = request.get("action")
        user = request.get("agent", "unknown")
        resource = request.get("resource", "unknown")

        # 安全策略规则
        if "inspection" in action and resource == "sensor":
            return True
        if "navigate" in action and resource == "robot":
            return True
        if "actuator" in action and "safe" in action:
            return True

        print(f"[OPA] 策略不匹配，拒绝执行")
        return False
