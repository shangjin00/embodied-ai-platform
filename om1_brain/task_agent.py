class TaskAgent:
    def __init__(self):
        self.model = "local-llama3"

    def plan_task(self, instruction: str) -> list:
        print(f"[OM1 Brain] Planning tasks for: {instruction}")
        return [
            "navigate_to_device",
            "thermal_inspection",
            "visual_anomaly_detect",
            "upload_data",
            "generate_report"
        ]

    def report_result(self, task: str, success: bool):
        status = "OK" if success else "FAILED"
        print(f"[OM1 Brain] Task {task} → {status}")
