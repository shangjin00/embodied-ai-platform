# 1. 创建所有子文件夹
md config,om1_brain,lerobot_cerebellum,hal,openshell_security
# 2. 创建__init__.py空文件
New-Item openshell_security\__init__.py -type file
# 3. 一键创建所有核心文件并写入代码（直接复制整段执行，无截断）
# main.py
@"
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

    # 1. 初始化OpenShell安全体系
    sec = SecurityManager()

    # 2. 初始化HAL硬件抽象层
    hal = InspectionRobotHAL()

    # 3. 初始化OM1大脑（任务规划）
    brain = TaskAgent()

    # 4. 初始化LeRobot小脑（绑定安全管理器+HAL）
    cerebellum = PolicyExecutor(hal=hal, security=sec)

    # 接收电力巡检自然语言指令
    instruction = "巡检变电站设备，检测温度、识别缺陷、生成报告"
    print(f"\n📝 User Instruction: {instruction}\n")

    # 大脑分解子任务
    tasks = brain.plan_task(instruction)

    # 安全沙盒内执行所有巡检任务
    for task in tasks:
        print(f"\n👉 Executing Task: {task}")
        success = cerebellum.run_policy(task)
        brain.report_result(task, success)

    print("\n🎉 【OpenShell安全沙盒】电力巡检任务全流程完成！")

if __name__ == "__main__":
    main()
"@ | Out-File main.py -Encoding utf8

# requirements.txt
@"
torch>=2.2.0
lerobot>=0.2.0
transformers>=4.39.0
accelerate>=0.29.0
numpy>=1.26.0
opencv-python>=4.9.0
pyyaml>=6.0.1
openshell>=0.0.14
"@ | Out-File requirements.txt -Encoding utf8

# README.md
@"
# 🧠 Embodied AI Platform
## OM1 (大脑) + LeRobot (小脑) + NVIDIA OpenShell (安全沙盒)
### 电力巡检机器人专属具身智能平台
基于**大脑做决策、小脑做执行、OpenShell做安全隔离**的核心设计，集成PDP/PEP/OPA安全策略体系，解决AI智能体物理执行权的安全问题，适配电力变电站/线路巡检场景。

## 🏗️ 核心架构（OpenShell深度集成）
```mermaid
flowchart TD
    A[自然语言指令<br/>电力巡检任务] --> B[OM1大脑<br/>任务规划/LLM决策]
    B --> C[OpenShell安全体系<br/>PEP拦截→PDP决策→OPA校验→沙盒执行]
    C --> D[LeRobot小脑<br/>策略推理/实时控制]
    D --> E[HAL硬件抽象层<br/>统一传感器/执行器接口]
    E --> F[电力巡检机器人<br/>摄像头/热成像/LiDAR/机械臂]
    F --> D[数据回传]
    D --> C[状态上报/安全校验]
    C --> B[结果反馈]
    B --> A[巡检报告/异常告警]
