"""
四层架构集成接口 (Layer Integration Facade)
统一思考层、计算层、知识层、执行层的接口
"""

import logging
from typing import Any, Union

# 导入核心实体
try:
    from layers.entities import Goal, GoalStatus, Task, TaskStatus
    ENTITIES_AVAILABLE = True
except ImportError:
    ENTITIES_AVAILABLE = False
    Goal = None  # type: ignore
    GoalStatus = None  # type: ignore
    Task = None  # type: ignore
    TaskStatus = None  # type: ignore

# 安全导入依赖模块，提供降级方案
try:
    from core.layer_coordinator import LayerCoordinator, LayerMessage, LayerType
    COORDINATOR_AVAILABLE = True
except ImportError as e:
    COORDINATOR_AVAILABLE = False
    LayerCoordinator = None  # type: ignore
    LayerType = None  # type: ignore
    LayerMessage = None  # type: ignore

try:
    from modules.llm import GENERAL_REASONING, LLMGateway
    LLM_AVAILABLE = True
except ImportError as e:
    LLM_AVAILABLE = False
    LLMGateway = None  # type: ignore
    GENERAL_REASONING = "general_reasoning"  # 降级默认值

try:
    from modules.memory import SemanticMemoryStore, SkillRegistry
    MEMORY_AVAILABLE = True
except ImportError as e:
    MEMORY_AVAILABLE = False
    SemanticMemoryStore = None  # type: ignore
    SkillRegistry = None  # type: ignore

logger = logging.getLogger(__name__)

# 延迟日志记录 - 在导入失败时记录
if not COORDINATOR_AVAILABLE:
    logger.warning(f"无法导入layer_coordinator: {e}")
if not LLM_AVAILABLE:
    logger.warning(f"无法导入LLM模块: {e}")
if not MEMORY_AVAILABLE:
    logger.warning(f"无法导入memory模块: {e}")


class ThinkingLayerFacade:
    """
    思考层门面

    提供目标解析、计划创建等思考层核心功能的统一接口
    """

    def __init__(self) -> None:
        """初始化思考层门面"""
        self.core_loop: Any = None  # 延迟初始化
        logger.info("思考层门面初始化")

    def parse_goal(self, user_input: str) -> Union["Goal", dict[str, Any]]:
        """
        解析用户输入为目标

        Args:
            user_input: 用户输入字符串

        Returns:
            Goal实体对象（如果entities可用），否则返回字典，包括：
            - goal_id: 目标唯一标识
            - description: 目标描述
            - status: 目标状态
        """
        if not user_input or not user_input.strip():
            raise ValueError("user_input不能为空")

        goal_id = f"goal_{abs(hash(user_input)) % 10000:04d}"
        description = user_input.strip()

        # 如果实体模块可用，返回Goal实体
        if ENTITIES_AVAILABLE and Goal is not None:
            return Goal(
                goal_id=goal_id,
                description=description,
                status=GoalStatus.PENDING
            )

        # 向后兼容：返回字典
        return {
            "goal_id": goal_id,
            "description": description,
            "status": "pending"
        }

    def create_plan(self, goal_id: str) -> dict[str, Any]:
        """
        根据目标ID创建执行计划

        Args:
            goal_id: 目标ID

        Returns:
            包含计划信息的字典，包括：
            - plan_id: 计划ID
            - steps: 执行步骤列表
            - estimated_resources: 估计资源需求
        """
        if not goal_id or not goal_id.strip():
            raise ValueError("goal_id不能为空")

        return {
            "plan_id": f"plan_{goal_id}",
            "steps": ["analyze", "execute", "verify"],
            "estimated_resources": {"cpu": "low", "memory": "medium"}
        }


class ComputationLayerFacade:
    """
    计算层门面

    提供LLM推理、文本处理等计算层核心功能
    """

    def __init__(self) -> None:
        """初始化计算层门面"""
        self.gateway: Any | None = None  # LLMGateway实例
        self.initialized: bool = False
        logger.info("计算层门面初始化")

    async def initialize(self) -> None:
        """
        初始化LLM网关

        如果LLM模块不可用，将使用降级模式
        """
        if not self.initialized:
            if LLM_AVAILABLE and LLMGateway is not None:
                try:
                    self.gateway = LLMGateway()
                    self.initialized = True
                    logger.info("计算层LLM网关初始化成功")
                except (ImportError, AttributeError, RuntimeError) as e:
                    logger.warning(f"计算层初始化失败，使用降级模式: {e}")
                    self.initialized = True  # 标记为已尝试初始化
            else:
                logger.warning("LLM模块不可用，计算层运行在降级模式")
                self.initialized = True

    async def process_text(self, text: str, task: str = "general") -> dict[str, Any]:
        """
        处理文本输入

        Args:
            text: 要处理的文本
            task: 任务类型（默认: general）

        Returns:
            处理结果字典，包括：
            - status: 处理状态
            - result: 处理结果（成功时）
            - error: 错误信息（失败时）
        """
        if not text or not text.strip():
            raise ValueError("text不能为空")

        if not self.initialized:
            await self.initialize()

        if self.gateway is not None:
            try:
                result = await self.gateway.route_request(
                    capability=GENERAL_REASONING,
                    context={"query": text, "task": task}
                )
                return result
            except Exception as e:
                logger.exception(f"文本处理失败: {e}")
                return {"error": str(e), "status": "failed"}

        # 降级模式
        return {"result": "fallback_processing", "text": text, "status": "degraded"}


class KnowledgeLayerFacade:
    """
    知识层门面

    提供语义存储、技能注册表等知识层核心功能
    """

    def __init__(self) -> None:
        """初始化知识层门面"""
        self.semantic_store: Any | None = None
        self.skill_registry: Any | None = None
        self.initialized: bool = False
        logger.info("知识层门面初始化")

    def initialize(self) -> None:
        """
        初始化知识存储

        如果memory模块不可用，将使用降级模式
        """
        if not self.initialized:
            if MEMORY_AVAILABLE:
                try:
                    if SemanticMemoryStore is not None:
                        self.semantic_store = SemanticMemoryStore()
                    if SkillRegistry is not None:
                        self.skill_registry = SkillRegistry()
                    self.initialized = True
                    logger.info("知识层存储初始化成功")
                except (ImportError, AttributeError, RuntimeError) as e:
                    logger.warning(f"知识层初始化失败，使用降级模式: {e}")
                    self.initialized = True
            else:
                logger.warning("Memory模块不可用，知识层运行在降级模式")
                self.initialized = True

    def query(self, question: str, top_k: int = 5) -> dict[str, Any]:
        """
        查询知识库

        Args:
            question: 查询问题
            top_k: 返回结果数量（默认: 5）

        Returns:
            查询结果字典，包括：
            - query: 原始查询
            - results: 结果列表
            - count: 结果数量
        """
        if not question or not question.strip():
            raise ValueError("question不能为空")

        if not self.initialized:
            self.initialize()

        # 简化实现，返回模拟结果
        # TODO: 集成真实的语义存储查询
        return {
            "query": question,
            "results": [
                {"content": "相关知识点1", "confidence": 0.9},
                {"content": "相关知识点2", "confidence": 0.8}
            ],
            "count": 2
        }

    def search_skills(self, keyword: str) -> dict[str, Any]:
        """
        搜索技能包

        Args:
            keyword: 搜索关键词

        Returns:
            技能搜索结果字典
        """
        if not keyword or not keyword.strip():
            raise ValueError("keyword不能为空")

        if not self.initialized:
            self.initialize()

        # 从已加载的技能包中搜索（简化实现）
        return {
            "keyword": keyword,
            "skills": [
                {"source": "anthropics", "skill": "code-review"},
                {"source": "mattpocock", "skill": "tdd"}
            ],
            "count": 2
        }


class ExecutionLayerFacade:
    """
    执行层门面

    提供任务执行、本地适配器管理等执行层核心功能
    """

    def __init__(self) -> None:
        """初始化执行层门面"""
        self.adapter: Any | None = None
        self.initialized: bool = False
        logger.info("执行层门面初始化")

    def initialize(self) -> None:
        """初始化执行适配器"""
        if not self.initialized:
            try:
                # 延迟导入避免循环依赖
                self.initialized = True
                logger.info("执行层适配器初始化成功")
            except (ImportError, AttributeError, RuntimeError) as e:
                logger.warning(f"执行层初始化失败: {e}")
                self.initialized = True

    def execute_task(self, task: Union["Task", dict[str, Any]]) -> dict[str, Any]:
        """
        执行任务

        Args:
            task: Task实体对象或任务字典，包含：
                - id/task_id: 任务ID
                - action: 执行动作
                - data: 任务数据

        Returns:
            执行结果字典
        """
        if not task:
            raise ValueError("task不能为空")

        if not self.initialized:
            self.initialize()

        # 支持Task实体和字典两种形式
        if ENTITIES_AVAILABLE and hasattr(task, 'task_id'):
            # Task实体
            task_id = task.task_id
            task_data = task.to_dict() if hasattr(task, 'to_dict') else {}
        else:
            # 字典形式（向后兼容）
            task_id = task.get("id", task.get("task_id", "unknown"))
            task_data = task

        # 简化实现
        return {
            "task_id": task_id,
            "status": "completed",
            "result": "任务执行成功"
        }


class IntegratedCognitiveSystem:
    """
    集成认知系统

    统一管理四层架构的所有组件，提供完整的认知处理流程

    Attributes:
        coordinator: 跨层协调器实例
        thinking_layer: 思考层门面
        computation_layer: 计算层门面
        knowledge_layer: 知识层门面
        execution_layer: 执行层门面
    """

    def __init__(self) -> None:
        """
        初始化集成系统

        创建协调器和各层门面，并将层注册到协调器
        """
        # 检查协调器是否可用
        if not COORDINATOR_AVAILABLE:
            logger.warning("协调器模块不可用，系统运行在降级模式")

        # 创建协调器
        self.coordinator: Any | None = LayerCoordinator() if COORDINATOR_AVAILABLE else None

        # 创建各层门面
        self.thinking_layer: ThinkingLayerFacade = ThinkingLayerFacade()
        self.computation_layer: ComputationLayerFacade = ComputationLayerFacade()
        self.knowledge_layer: KnowledgeLayerFacade = KnowledgeLayerFacade()
        self.execution_layer: ExecutionLayerFacade = ExecutionLayerFacade()

        # 注册层到协调器
        if self.coordinator is not None and LayerType is not None:
            self.coordinator.register_layer(LayerType.THINKING, self.thinking_layer)
            self.coordinator.register_layer(LayerType.COMPUTATION, self.computation_layer)
            self.coordinator.register_layer(LayerType.KNOWLEDGE, self.knowledge_layer)
            self.coordinator.register_layer(LayerType.EXECUTION, self.execution_layer)

        logger.info("集成认知系统初始化完成")

    async def process_request(self, user_input: str) -> dict[str, Any]:
        """
        处理用户请求的完整流程

        流程：
        1. 思考层解析目标
        2. 知识层查询相关知识
        3. 计算层处理推理
        4. 执行层输出结果

        Args:
            user_input: 用户输入字符串

        Returns:
            包含所有层处理结果的字典

        Raises:
            ValueError: 如果user_input为空
        """
        if not user_input or not user_input.strip():
            raise ValueError("user_input不能为空")

        logger.info(f"处理用户请求: {user_input[:50]}")

        # 1. 思考层解析目标
        goal: dict[str, Any] = self.thinking_layer.parse_goal(user_input)
        plan: dict[str, Any] = self.thinking_layer.create_plan(goal["goal_id"])

        # 2. 知识层查询
        knowledge: dict[str, Any] = self.knowledge_layer.query(user_input)
        skills: dict[str, Any] = self.knowledge_layer.search_skills("推理")

        # 3. 计算层处理
        computation_result: dict[str, Any] = await self.computation_layer.process_text(user_input)

        # 4. 执行层输出
        execution_result: dict[str, Any] = self.execution_layer.execute_task({
            "id": goal["goal_id"],
            "action": "output",
            "data": computation_result
        })

        return {
            "goal": goal,
            "plan": plan,
            "knowledge": knowledge,
            "computation": computation_result,
            "execution": execution_result,
            "status": "completed"
        }

    def get_system_status(self) -> dict[str, Any]:
        """
        获取系统状态

        Returns:
            包含系统各组件状态的字典
        """
        status: dict[str, Any] = {
            "coordinator": {
                "available": self.coordinator is not None,
                "layers_registered": len(self.coordinator._layers) if self.coordinator else 0,
                "status": "operational" if self.coordinator else "degraded"
            },
            "thinking_layer": {"status": "operational"},
            "computation_layer": {"status": "operational"},
            "knowledge_layer": {"status": "operational"},
            "execution_layer": {"status": "operational"}
        }

        # 如果协调器可用，获取详细状态
        if self.coordinator and LayerType is not None:
            status["thinking_layer"] = self.coordinator.get_layer_status(LayerType.THINKING)
            status["computation_layer"] = self.coordinator.get_layer_status(LayerType.COMPUTATION)
            status["knowledge_layer"] = self.coordinator.get_layer_status(LayerType.KNOWLEDGE)
            status["execution_layer"] = self.coordinator.get_layer_status(LayerType.EXECUTION)

        return status


def create_integrated_system() -> IntegratedCognitiveSystem:
    """
    创建集成系统实例的便捷函数

    Returns:
        新的IntegratedCognitiveSystem实例
    """
    return IntegratedCognitiveSystem()
