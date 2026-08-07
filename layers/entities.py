"""
核心实体定义 (Core Entities)

定义Cognitive-OS的核心领域实体：Agent、Goal、Task
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any


class AgentStatus(Enum):
    """智能体状态"""
    IDLE = "idle"
    OBSERVING = "observing"
    DECIDING = "deciding"
    ACTING = "acting"
    LEARNING = "learning"


class GoalStatus(Enum):
    """目标状态"""
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"


class TaskStatus(Enum):
    """任务状态"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Agent:
    """
    智能体实体

    系统的核心执行单元，具备感知、决策和行动能力。

    Attributes:
        agent_id: 唯一标识符
        run_id: 运行实例标识
        episode: 当前回合
        tick: 当前时钟周期
        status: 当前状态
        goals: 目标列表
        capabilities: 能力字典
        created_at: 创建时间
        updated_at: 更新时间
    """
    agent_id: str
    run_id: str
    episode: int = 0
    tick: int = 0
    status: AgentStatus = AgentStatus.IDLE
    goals: list[str] = field(default_factory=list)
    capabilities: dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def observe(self) -> dict[str, Any]:
        """观察环境"""
        self.status = AgentStatus.OBSERVING
        self.updated_at = datetime.now()
        return {"agent_id": self.agent_id, "action": "observe"}

    def decide(self) -> dict[str, Any]:
        """做出决策"""
        self.status = AgentStatus.DECIDING
        self.updated_at = datetime.now()
        return {"agent_id": self.agent_id, "action": "decide"}

    def act(self) -> dict[str, Any]:
        """执行动作"""
        self.status = AgentStatus.ACTING
        self.updated_at = datetime.now()
        return {"agent_id": self.agent_id, "action": "act"}

    def learn(self) -> dict[str, Any]:
        """学习更新"""
        self.status = AgentStatus.LEARNING
        self.updated_at = datetime.now()
        return {"agent_id": self.agent_id, "action": "learn"}


@dataclass
class Goal:
    """
    目标实体

    Agent追求的明确目标，包含目标描述、成功标准和约束条件。

    Attributes:
        goal_id: 目标唯一标识
        description: 目标描述
        priority: 优先级
        status: 目标状态
        sub_goals: 子目标列表
        constraints: 约束条件
        success_criteria: 成功标准列表
        created_at: 创建时间
        updated_at: 更新时间
    """
    goal_id: str
    description: str
    priority: int = 1
    status: GoalStatus = GoalStatus.PENDING
    sub_goals: list[str] = field(default_factory=list)
    constraints: dict[str, Any] = field(default_factory=dict)
    success_criteria: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def activate(self) -> None:
        """激活目标"""
        self.status = GoalStatus.ACTIVE
        self.updated_at = datetime.now()

    def complete(self) -> None:
        """完成目标"""
        self.status = GoalStatus.COMPLETED
        self.updated_at = datetime.now()

    def fail(self) -> None:
        """标记目标失败"""
        self.status = GoalStatus.FAILED
        self.updated_at = datetime.now()

    def to_dict(self) -> dict[str, Any]:
        """转换为字典（向后兼容）"""
        return {
            "goal_id": self.goal_id,
            "description": self.description,
            "priority": self.priority,
            "status": self.status.value,
            "sub_goals": self.sub_goals,
            "constraints": self.constraints,
            "success_criteria": self.success_criteria,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Goal":
        """从字典创建（向后兼容）"""
        status_value = data.get("status", "pending")
        if isinstance(status_value, str):
            status = GoalStatus(status_value)
        else:
            status = status_value

        return cls(
            goal_id=data.get("goal_id", ""),
            description=data.get("description", ""),
            priority=data.get("priority", 1),
            status=status,
            sub_goals=data.get("sub_goals", []),
            constraints=data.get("constraints", {}),
            success_criteria=data.get("success_criteria", [])
        )


@dataclass
class Task:
    """
    任务实体

    实现目标的具体执行步骤，具有明确的输入、输出和执行条件。

    Attributes:
        task_id: 任务唯一标识
        goal_id: 关联的目标ID
        action_sequence: 动作序列
        resources: 资源需求
        dependencies: 依赖任务列表
        verification_requirement: 验证要求
        status: 任务状态
        created_at: 创建时间
        updated_at: 更新时间
    """
    task_id: str
    goal_id: str
    action_sequence: list[dict[str, Any]] = field(default_factory=list)
    resources: dict[str, Any] = field(default_factory=dict)
    dependencies: list[str] = field(default_factory=list)
    verification_requirement: dict[str, Any] = field(default_factory=dict)
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def start(self) -> None:
        """启动任务"""
        self.status = TaskStatus.RUNNING
        self.updated_at = datetime.now()

    def complete(self) -> None:
        """完成任务"""
        self.status = TaskStatus.COMPLETED
        self.updated_at = datetime.now()

    def fail(self) -> None:
        """标记任务失败"""
        self.status = TaskStatus.FAILED
        self.updated_at = datetime.now()

    def to_dict(self) -> dict[str, Any]:
        """转换为字典（向后兼容）"""
        return {
            "task_id": self.task_id,
            "goal_id": self.goal_id,
            "action_sequence": self.action_sequence,
            "resources": self.resources,
            "dependencies": self.dependencies,
            "verification_requirement": self.verification_requirement,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Task":
        """从字典创建（向后兼容）"""
        status_value = data.get("status", "pending")
        if isinstance(status_value, str):
            status = TaskStatus(status_value)
        else:
            status = status_value

        return cls(
            task_id=data.get("task_id", data.get("id", "")),
            goal_id=data.get("goal_id", ""),
            action_sequence=data.get("action_sequence", []),
            resources=data.get("resources", {}),
            dependencies=data.get("dependencies", []),
            verification_requirement=data.get("verification_requirement", {}),
            status=status
        )


# 导出所有实体类
__all__ = [
    "Agent",
    "AgentStatus",
    "Goal",
    "GoalStatus",
    "Task",
    "TaskStatus"
]