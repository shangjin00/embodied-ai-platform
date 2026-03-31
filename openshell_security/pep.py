class PEP:
    def __init__(self, pdp, sandbox):
        self.pdp = pdp
        self.sandbox = sandbox

    def intercept(self, request: dict, func, *args, **kwargs):
        print(f"[PEP] 拦截请求: {request}")

        decision = self.pdp.decide(request)
        if not decision:
            print("[PEP] ❌ 策略拒绝执行")
            return False

        return self.sandbox.run_sandboxed(
            func, *args,
            action_name=request.get("action"),
            **kwargs
        )
