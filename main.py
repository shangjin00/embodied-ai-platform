"""
🧠 通用具身智能平台
OM1 + LeRobot + OpenShell 安全沙盒
⚡ 电力巡检机器人 - 大脑+小脑+安全隔离
"""
from om1_brain.task_agent import TaskAgent
from lerobot_cerebellum.policy_executor import PolicyExecutor
from hal.inspection_robot_hal import InspectionRobotHAL
from openshell_security.security_manager import SecurityManager

def main():
    print("=" * 65)
    print("🧠 Embodied AI Platform: OM1 + LeRobot + OpenShell")
    print("🔒 安全沙盒已启动 | 智能体隔离运行")
    print("⚡ Power Inspection Robot (Brain + Cerebellum + Secure Sandbox)")
    print("=" * 65)

    # 1. 安全体系
    sec = SecurityManager()

    # 2. HAL
    hal = InspectionRobotHAL()

    # 3. 大脑
    brain = TaskAgent()

    # 4. 小脑（传入安全管理器）
    cerebellum = PolicyExecutor(hal=hal, security=sec)

    # 指令
    instruction = "巡检变电站设备，检测温度、识别缺陷、生成报告"
    print(f"\n📝 User Instruction: {instruction}\n")

    # 任务
    tasks = brain.plan_task(instruction)

    # 安全执行
    for task in tasks:
        print(f"\n👉 Executing Task: {task}")
        success = cerebellum.run_policy(task)
        brain.report_result(task, success)

    print("\n🎉 【安全沙盒】巡检任务完成！")

if __name__ == "__main__":
    main()
