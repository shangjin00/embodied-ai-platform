import json
import numpy as np
from typing import Dict, Any

class OpenShellSandbox:
    def __init__(self):
        self.sandbox_id = "power-inspection-sandbox"
        self.isolation_level = "strict"
        self.allowed_actions = [
            "read_sensors",
            "send_safe_actuator_cmd",
            "navigate_safe",
            "thermal_inspection",
            "visual_detect"
        ]
        self.blocked_actions = [
            "system_command",
            "file_write",
            "network_access",
            "overwrite_config"
        ]

    def is_action_allowed(self, action: str) -> bool:
        if action in self.blocked_actions:
            return False
        if action in self.allowed_actions:
            return True
        return False

    def run_sandboxed(self, func, *args, action_name: str = "unknown", **kwargs):
        print(f"[OpenShell] 沙盒校验动作: {action_name}")

        if not self.is_action_allowed(action_name):
            print(f"[OpenShell] ❌ 拦截越权操作: {action_name}")
            return False

        try:
            result = func(*args, **kwargs)
            print(f"[OpenShell] ✅ 沙盒内安全执行: {action_name}")
            return result
        except Exception as e:
            print(f"[OpenShell] ⚠️ 执行异常并隔离: {str(e)}")
            return False
