"""
跨层协调器 (Layer Coordinator)
管理思考层、计算层、知识层、执行层之间的通信和资源调度
"""

import asyncio
import logging
import threading
from datetime import datetime
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator

logger = logging.getLogger(__name__)


class LayerType(Enum):
    """层类型"""
    THINKING = "thinking"
    COMPUTATION = "computation"
    KNOWLEDGE = "knowledge"
    EXECUTION = "execution"


class LayerMessage(BaseModel):
    """
    层间消息 - 使用Pydantic进行输入验证

    Attributes:
        message_id: 消息唯一标识符
        from_layer: 发送方层类型
        to_layer: 接收方层类型
        message_type: 消息类型
        payload: 消息负载数据
        priority: 消息优先级（1-10，默认1）
        callback_id: 可选的回调ID
        timestamp: 消息创建时间戳
    """
    model_config = ConfigDict(
        use_enum_values=True,
        arbitrary_types_allowed=True
    )

    message_id: str = Field(..., min_length=1, max_length=100)
    from_layer: LayerType
    to_layer: LayerType
    message_type: str = Field(..., min_length=1, max_length=50)
    payload: dict[str, Any] = Field(default_factory=dict)
    priority: int = Field(default=1, ge=1, le=10)
    callback_id: str | None = Field(default=None, max_length=100)
    timestamp: datetime = Field(default_factory=datetime.now)

    @field_validator('message_id')
    @classmethod
    def validate_message_id(cls, v: str) -> str:
        """验证消息ID格式"""
        if not v or not v.strip():
            raise ValueError('message_id不能为空')
        # 允许字母、数字、下划线、连字符
        import re
        if not re.match(r'^[a-zA-Z0-9_-]+$', v):
            raise ValueError('message_id只能包含字母、数字、下划线和连字符')
        return v

    @field_validator('message_type')
    @classmethod
    def validate_message_type(cls, v: str) -> str:
        """验证消息类型"""
        if not v or not v.strip():
            raise ValueError('message_type不能为空')
        return v.strip().lower()


class LayerCoordinator:
    """
    跨层协调器

    职责：
    - 层间消息路由
    - 错误处理与恢复
    - 状态同步管理
    - 资源调度优化

    线程安全：使用锁保护共享状态
    """

    def __init__(self) -> None:
        """
        初始化协调器

        创建层注册表、状态缓存和错误计数器，
        并初始化线程锁保护共享资源
        """
        # 共享状态 - 需要锁保护
        self._lock: threading.RLock = threading.RLock()
        self._layers: dict[LayerType, Any] = {}
        self._state_cache: dict[LayerType, dict[str, Any]] = {}
        self._error_count: dict[LayerType, int] = {}

        # 消息队列（当前未使用，但保留以备将来扩展）
        self._message_queue: asyncio.Queue[LayerMessage] = asyncio.Queue()

        logger.info("跨层协调器初始化完成")

    def register_layer(self, layer_type: LayerType, layer_instance: Any) -> None:
        """
        注册层实例到协调器

        Args:
            layer_type: 层类型枚举值
            layer_instance: 层实例对象

        Raises:
            ValueError: 如果层实例为None
        """
        if layer_instance is None:
            raise ValueError("层实例不能为None")

        with self._lock:
            self._layers[layer_type] = layer_instance
            self._state_cache[layer_type] = {}
            self._error_count[layer_type] = 0

        logger.info(f"注册层: {layer_type.value}")

    def unregister_layer(self, layer_type: LayerType) -> bool:
        """
        从协调器注销层实例

        Args:
            layer_type: 要注销的层类型

        Returns:
            bool: 是否成功注销
        """
        with self._lock:
            if layer_type in self._layers:
                del self._layers[layer_type]
                del self._state_cache[layer_type]
                del self._error_count[layer_type]
                logger.info(f"注销层: {layer_type.value}")
                return True
            return False

    async def route_request(self, message: LayerMessage) -> dict[str, Any] | None:
        """
        路由请求到目标层

        Args:
            message: 层间消息对象（已验证）

        Returns:
            目标层的响应字典，如果层未注册返回错误字典

        Note:
            此方法会自动处理错误计数
        """
        logger.info(f"路由消息: {message.from_layer} -> {message.to_layer}")

        with self._lock:
            target_layer = self._layers.get(message.to_layer)
            if not target_layer:
                logger.error(f"目标层未注册: {message.to_layer}")
                return {"error": "layer_not_registered", "layer": message.to_layer}

        try:
            # 根据消息类型调用相应的层方法
            if message.to_layer == LayerType.THINKING:
                result: dict[str, Any] | None = await self._call_thinking_layer(target_layer, message)
            elif message.to_layer == LayerType.COMPUTATION:
                result = await self._call_computation_layer(target_layer, message)
            elif message.to_layer == LayerType.KNOWLEDGE:
                result = await self._call_knowledge_layer(target_layer, message)
            elif message.to_layer == LayerType.EXECUTION:
                result = await self._call_execution_layer(target_layer, message)
            else:
                result = {"error": "unknown_layer_type"}

            return result

        except (AttributeError, RuntimeError, KeyError) as e:
            logger.exception(f"层调用失败: {e}")
            with self._lock:
                self._error_count[message.to_layer] += 1
            return {"error": str(e), "layer": message.to_layer}
    
    async def _call_thinking_layer(self, layer: Any, message: LayerMessage) -> dict[str, Any]:
        """
        调用思考层处理消息

        Args:
            layer: 思考层实例
            message: 层间消息

        Returns:
            处理结果字典
        """
        if message.message_type == "parse_goal":
            goal = layer.parse_goal(message.payload.get("input", ""))
            return {"goal_id": goal.goal_id, "description": goal.description}
        elif message.message_type == "plan":
            # 需要先有goal对象，简化处理
            return {"plan_id": "plan_001", "steps": ["analyze", "execute", "verify"]}
        return {"error": "unknown_message_type", "message_type": message.message_type}

    async def _call_computation_layer(self, layer: Any, message: LayerMessage) -> dict[str, Any]:
        """
        调用计算层处理消息

        Args:
            layer: 计算层实例
            message: 层间消息

        Returns:
            处理结果字典
        """
        if hasattr(layer, 'gateway'):
            result = await layer.gateway.route_request(
                capability=message.payload.get("capability"),
                context=message.payload.get("context", {})
            )
            return result
        return {"error": "no_gateway"}

    async def _call_knowledge_layer(self, layer: Any, message: LayerMessage) -> dict[str, Any]:
        """
        调用知识层处理消息

        Args:
            layer: 知识层实例
            message: 层间消息

        Returns:
            处理结果字典
        """
        if message.message_type == "query":
            if hasattr(layer, 'semantic_store'):
                results = layer.semantic_store.query(message.payload.get("query", ""))
                return {"results": results}
        return {"error": "unknown_message_type", "message_type": message.message_type}

    async def _call_execution_layer(self, layer: Any, message: LayerMessage) -> dict[str, Any]:
        """
        调用执行层处理消息

        Args:
            layer: 执行层实例
            message: 层间消息

        Returns:
            处理结果字典
        """
        if message.message_type == "execute":
            if hasattr(layer, 'adapter'):
                result = layer.adapter.execute(message.payload.get("action", {}))
                return result
        return {"error": "unknown_message_type", "message_type": message.message_type}

    def handle_error(self, layer_type: LayerType, error: Exception) -> dict[str, Any]:
        """
        处理层错误并尝试恢复

        Args:
            layer_type: 发生错误的层
            error: 错误对象

        Returns:
            包含恢复动作的字典
        """
        logger.exception(f"{layer_type.value} 层错误: {error}")

        with self._lock:
            self._error_count[layer_type] += 1
            error_count = self._error_count[layer_type]

        # 恢复策略：错误次数过多时降级
        if error_count > 3:
            logger.warning(f"{layer_type.value} 层错误次数过多，标记为降级")
            return {"action": "degrade", "layer": layer_type.value}

        return {"action": "retry", "layer": layer_type.value}

    def sync_state(self, layer_type: LayerType, state: dict[str, Any]) -> bool:
        """
        同步层状态到缓存

        Args:
            layer_type: 层类型
            state: 状态数据字典

        Returns:
            是否同步成功

        Raises:
            TypeError: 如果state不是字典类型
        """
        if not isinstance(state, dict):
            raise TypeError(f"state必须是字典类型，得到: {type(state).__name__}")

        with self._lock:
            self._state_cache[layer_type] = state

        logger.info(f"同步状态: {layer_type.value}")
        return True

    def get_layer_status(self, layer_type: LayerType) -> dict[str, Any]:
        """
        获取层状态信息

        Args:
            layer_type: 层类型

        Returns:
            包含层状态信息的字典
        """
        with self._lock:
            if layer_type not in self._layers:
                return {"status": "not_registered", "layer": layer_type.value}

            return {
                "status": "operational",
                "layer": layer_type.value,
                "error_count": self._error_count.get(layer_type, 0),
                "state": dict(self._state_cache.get(layer_type, {}))
            }

    def get_all_layers_status(self) -> dict[str, dict[str, Any]]:
        """
        获取所有已注册层的状态

        Returns:
            层类型到状态信息的映射字典
        """
        with self._lock:
            return {
                layer_type.value: self.get_layer_status(layer_type)
                for layer_type in self._layers.keys()
            }

    def reset_error_count(self, layer_type: LayerType) -> None:
        """
        重置指定层的错误计数

        Args:
            layer_type: 要重置的层类型
        """
        with self._lock:
            if layer_type in self._error_count:
                self._error_count[layer_type] = 0
                logger.info(f"重置错误计数: {layer_type.value}")


def create_coordinator() -> LayerCoordinator:
    """
    创建协调器实例的便捷函数

    Returns:
        新的LayerCoordinator实例
    """
    return LayerCoordinator()
