import numpy as np
from lerobot.common.datasets.lerobot_dataset import LeRobotDataset
from lerobot.common.policies.factory import make_policy

class PolicyExecutor:
    def __init__(self, hal, security):
        self.hal = hal
        self.security = security
        self.policy = make_policy(pretrained_policy_name="lerobot/pusht_act")

    def run_policy(self, task: str) -> bool:
        print(f"[LeRobot Cerebellum] 准备执行: {task}")

        # 安全执行：读取传感器
        obs = self.security.secure_exec(
            action_name="read_sensors",
            resource="sensor",
            agent="lerobot_cerebellum",
            func=self.hal.read_sensors
        )
        if not obs:
            return False

        # 动作生成
        action = self.policy.select_action(obs)

        # 安全执行：下发动作
        ok = self.security.secure_exec(
            action_name="send_safe_actuator_cmd",
            resource="robot",
            agent="lerobot_cerebellum",
            func=self.hal.send_actuator_cmd,
            cmd=action
        )
        return ok
