"""
GPU动态调度模块 (GPU Allocator)
实现architecture_design_v2.md的动态GPU调度机制
"""

import logging
from dataclasses import dataclass
from enum import Enum
from typing import Any

logger = logging.getLogger(__name__)


class LayerType(Enum):
    """层类型"""
    THINKING = "thinking"
    COMPUTATION = "computation"
    KNOWLEDGE = "knowledge"
    EXECUTION = "execution"


@dataclass
class GPUAllocation:
    """GPU分配记录"""
    layer: LayerType
    size_mb: int
    allocated_at: float


class GPUAllocator:
    """
    GPU动态调度器

    根据architecture_design_v2.md设计，实现动态GPU调度机制：
    - 思考和计算不同时运行
    - 通过协调器智能切换
    - 使用模型卸载/加载机制

    Attributes:
        total_memory_mb: 总GPU内存（MB）
        allocated_memory: 已分配内存（MB）
        allocations: 分配记录列表
    """

    def __init__(self, total_memory_mb: int = 4096) -> None:
        """
        初始化GPU调度器

        Args:
            total_memory_mb: 总GPU内存容量（MB），默认4GB
        """
        self.total_memory_mb = total_memory_mb
        self.allocated_memory: int = 0
        self.allocations: list[GPUAllocation] = []
        self._current_layer: LayerType | None = None

        logger.info(f"GPU调度器初始化完成，总内存: {total_memory_mb}MB")

    def allocate(self, layer: LayerType, size_mb: int) -> bool:
        """
        为层分配GPU内存

        Args:
            layer: 层类型
            size_mb: 请求的内存大小（MB）

        Returns:
            是否分配成功
        """
        # 检查是否有足够内存
        if self.allocated_memory + size_mb > self.total_memory_mb:
            logger.warning(
                f"GPU内存不足: 请求{size_mb}MB, "
                f"已用{self.allocated_memory}MB, "
                f"总量{self.total_memory_mb}MB"
            )
            return False

        # 检查是否需要卸载其他层
        if self._current_layer and self._current_layer != layer:
            logger.info(f"卸载层: {self._current_layer.value}")
            self.deallocate(self._current_layer)

        # 执行分配
        allocation = GPUAllocation(
            layer=layer,
            size_mb=size_mb,
            allocated_at=0.0,  # 简化实现
        )
        self.allocations.append(allocation)
        self.allocated_memory += size_mb
        self._current_layer = layer

        logger.info(
            f"GPU分配成功: {layer.value} -> {size_mb}MB "
            f"(已用: {self.allocated_memory}/{self.total_memory_mb}MB)"
        )
        return True

    def deallocate(self, layer: LayerType) -> None:
        """
        释放层的GPU内存

        Args:
            layer: 要释放的层类型
        """
        # 找到该层的所有分配
        to_remove = [a for a in self.allocations if a.layer == layer]

        if not to_remove:
            logger.warning(f"层未分配GPU内存: {layer.value}")
            return

        # 释放内存
        freed_memory = sum(a.size_mb for a in to_remove)
        self.allocations = [a for a in self.allocations if a.layer != layer]
        self.allocated_memory -= freed_memory

        if self._current_layer == layer:
            self._current_layer = None

        logger.info(
            f"GPU释放成功: {layer.value} -> {freed_memory}MB "
            f"(已用: {self.allocated_memory}/{self.total_memory_mb}MB)"
        )

    def get_status(self) -> dict[str, Any]:
        """
        获取GPU使用状态

        Returns:
            包含GPU状态信息的字典
        """
        return {
            "total_memory_mb": self.total_memory_mb,
            "allocated_memory_mb": self.allocated_memory,
            "free_memory_mb": self.total_memory_mb - self.allocated_memory,
            "utilization_percent": (
                self.allocated_memory / self.total_memory_mb * 100
                if self.total_memory_mb > 0
                else 0
            ),
            "current_layer": self._current_layer.value if self._current_layer else None,
            "allocations": [
                {
                    "layer": a.layer.value,
                    "size_mb": a.size_mb,
                }
                for a in self.allocations
            ],
        }

    def can_allocate(self, size_mb: int) -> bool:
        """
        检查是否可以分配指定大小的内存

        Args:
            size_mb: 请求的内存大小（MB）

        Returns:
            是否可以分配
        """
        return self.allocated_memory + size_mb <= self.total_memory_mb

    def get_current_layer(self) -> LayerType | None:
        """
        获取当前占用GPU的层

        Returns:
            当前层类型，如果GPU空闲则返回None
        """
        return self._current_layer

    def clear_all(self) -> None:
        """清除所有GPU分配"""
        self.allocations.clear()
        self.allocated_memory = 0
        self._current_layer = None
        logger.info("清除所有GPU分配")


# 便捷函数
def create_gpu_allocator(total_memory_mb: int = 4096) -> GPUAllocator:
    """
    创建GPU调度器实例的便捷函数

    Args:
        total_memory_mb: 总GPU内存容量（MB）

    Returns:
        新的GPUAllocator实例
    """
    return GPUAllocator(total_memory_mb=total_memory_mb)