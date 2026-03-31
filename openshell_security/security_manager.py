from .sandbox import OpenShellSandbox
from .opa import OPA
from .pdp import PDP
from .pep import PEP

class SecurityManager:
    def __init__(self):
        self.sandbox = OpenShellSandbox()
        self.opa = OPA()
        self.pdp = PDP(self.opa)
        self.pep = PEP(self.pdp, self.sandbox)
        print("[SecurityManager] OpenShell 安全体系启动完成 ✅")

    def secure_exec(self, action_name: str, resource: str, agent: str, func, *args, **kwargs):
        request = {
            "action": action_name,
            "resource": resource,
            "agent": agent
        }
        return self.pep.intercept(request, func, *args, **kwargs)
