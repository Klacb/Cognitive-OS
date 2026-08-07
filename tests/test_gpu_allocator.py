"""
GPU调度器单元测试 (GPU Allocator Unit Tests)
测试layers/gpu_allocator.py中的GPU动态调度器
"""

import pytest

from layers.gpu_allocator import GPUAllocator, LayerType


class TestGPUAllocator:
    """GPUAllocator动态调度器测试"""

    def setup_method(self) -> None:
        """测试前准备"""
        self.allocator = GPUAllocator(total_memory_mb=4096)  # 4GB

    def test_init_gpu_allocator(self) -> None:
        """测试初始化GPU调度器"""
        assert self.allocator.total_memory_mb == 4096
        assert self.allocator.allocated_memory == 0
        assert len(self.allocator.allocations) == 0
        assert self.allocator.get_current_layer() is None

    def test_allocate_success(self) -> None:
        """测试成功分配GPU内存"""
        result = self.allocator.allocate(LayerType.COMPUTATION, 2048)  # 2GB

        assert result is True
        assert self.allocator.allocated_memory == 2048
        assert self.allocator.get_current_layer() == LayerType.COMPUTATION
        assert len(self.allocator.allocations) == 1

    def test_allocate_insufficient_memory(self) -> None:
        """测试内存不足时的分配"""
        # 先分配3GB
        self.allocator.allocate(LayerType.COMPUTATION, 3072)

        # 尝试再分配2GB（应该失败）
        result = self.allocator.allocate(LayerType.THINKING, 2048)

        assert result is False
        assert self.allocator.allocated_memory == 3072

    def test_allocate_with_layer_switch(self) -> None:
        """测试层切换时的分配"""
        # 先分配给计算层
        self.allocator.allocate(LayerType.COMPUTATION, 2048)
        assert self.allocator.get_current_layer() == LayerType.COMPUTATION

        # 分配给思考层（应该自动卸载计算层）
        self.allocator.allocate(LayerType.THINKING, 1024)
        assert self.allocator.get_current_layer() == LayerType.THINKING
        assert self.allocator.allocated_memory == 1024

    def test_deallocate_success(self) -> None:
        """测试成功释放GPU内存"""
        self.allocator.allocate(LayerType.COMPUTATION, 2048)
        self.allocator.deallocate(LayerType.COMPUTATION)

        assert self.allocator.allocated_memory == 0
        assert len(self.allocator.allocations) == 0
        assert self.allocator.get_current_layer() is None

    def test_deallocate_non_existent(self) -> None:
        """测试释放未分配的层"""
        # 应该不会抛出异常
        self.allocator.deallocate(LayerType.COMPUTATION)
        assert self.allocator.allocated_memory == 0

    def test_get_status(self) -> None:
        """测试获取GPU状态"""
        self.allocator.allocate(LayerType.COMPUTATION, 2048)
        status = self.allocator.get_status()

        assert status["total_memory_mb"] == 4096
        assert status["allocated_memory_mb"] == 2048
        assert status["free_memory_mb"] == 2048
        assert status["utilization_percent"] == 50.0
        assert status["current_layer"] == "computation"
        assert len(status["allocations"]) == 1

    def test_can_allocate(self) -> None:
        """测试检查是否可以分配"""
        self.allocator.allocate(LayerType.COMPUTATION, 2048)

        # 可以分配2GB（总共4GB，已用2GB）
        assert self.allocator.can_allocate(2048) is True

        # 不能分配3GB
        assert self.allocator.can_allocate(3072) is False

    def test_clear_all(self) -> None:
        """测试清除所有分配"""
        self.allocator.allocate(LayerType.COMPUTATION, 2048)
        self.allocator.allocate(LayerType.THINKING, 1024)

        self.allocator.clear_all()

        assert self.allocator.allocated_memory == 0
        assert len(self.allocator.allocations) == 0
        assert self.allocator.get_current_layer() is None

    def test_multiple_allocations_same_layer(self) -> None:
        """测试同一层的多次分配"""
        # 注意：根据实现，同一层多次分配会累积
        self.allocator.allocate(LayerType.COMPUTATION, 1024)
        self.allocator.allocate(LayerType.COMPUTATION, 1024)

        # 两部分配都存在
        assert len(self.allocator.allocations) == 2
        assert self.allocator.allocated_memory == 2048

    def test_gpu_allocator_edge_cases(self) -> None:
        """测试边界情况"""
        # 测试零内存分配
        result = self.allocator.allocate(LayerType.COMPUTATION, 0)
        assert result is True
        assert self.allocator.allocated_memory == 0

        # 测试全内存分配
        result = self.allocator.allocate(LayerType.COMPUTATION, 4096)
        assert result is True
        assert self.allocator.allocated_memory == 4096