import numpy as np

class InspectionRobotHAL:
    def __init__(self):
        self.type = "power_inspection_robot"
        self.joints = 16

    def read_sensors(self):
        return {
            "rgb": np.random.randn(3, 224, 224),
            "thermal": np.random.uniform(30, 80, (64,64)),
            "lidar": np.random.randn(360),
        }

    def send_actuator_cmd(self, cmd):
        print(f"[HAL] Send action: {cmd[:3]}...")
        return True
