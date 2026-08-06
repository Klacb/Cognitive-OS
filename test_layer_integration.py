#!/usr/bin/env python3
"""
测试四层架构集成 - pytest版本
验证跨层协调器和统一接口的功能
"""

import asyncio
import logging
import sys
from pathlib import Path
from unittest.mock import AsyncMock, Mock

import pytest

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from layer_integration import (
    COORDINATOR_AVAILABLE,
    LLM_AVAILABLE,
    ComputationLayerFacade,
    ExecutionLayerFacade,
    IntegratedCognitiveSystem,
    KnowledgeLayerFacade,
    ThinkingLayerFacade,
    create_integrated_system,
)

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


# ============== Fixtures ==============

@pytest.fixture
def thinking_layer():
    """创建思考层实例"""
    return ThinkingLayerFacade()


@pytest.fixture
def computation_layer():
    """创建计算层实例"""
    return ComputationLayerFacade()


@pytest.fixture
def knowledge_layer():
    """创建知识层实例"""
    return KnowledgeLayerFacade()


@pytest.fixture
def execution_layer():
    """创建执行层实例"""
    return ExecutionLayerFacade()


@pytest.fixture
def integrated_system():
    """创建集成系统实例"""
    return IntegratedCognitiveSystem()


@pytest.fixture
def mock_llm_gateway():
    """Mock LLM网关"""
    gateway = Mock()
    gateway.route_request = AsyncMock(return_value={"result": "test_response", "status": "success"})
    return gateway


@pytest.fixture
def sample_user_input():
    """示例用户输入"""
    return "帮我分析这个项目的技术架构"


@pytest.fixture
def sample_task():
    """示例任务"""
    return {
        "id": "task_001",
        "action": "test",
        "data": {"key": "value"}
    }


# ============== ThinkingLayer Tests ==============

class TestThinkingLayerFacade:
    """思考层门面测试"""

    def test_initialization(self, thinking_layer):
        """测试思考层初始化"""
        assert thinking_layer is not None
        assert thinking_layer.core_loop is None

    def test_parse_goal_valid_input(self, thinking_layer, sample_user_input):
        """测试有效的目标解析"""
        result = thinking_layer.parse_goal(sample_user_input)

        assert result is not None
        assert "goal_id" in result
        assert "description" in result
        assert "status" in result
        assert result["description"] == sample_user_input
        assert result["status"] == "pending"
        assert result["goal_id"].startswith("goal_")

    def test_parse_goal_empty_input(self, thinking_layer):
        """测试空输入目标解析"""
        with pytest.raises(ValueError, match="user_input不能为空"):
            thinking_layer.parse_goal("")

        with pytest.raises(ValueError, match="user_input不能为空"):
            thinking_layer.parse_goal("   ")

    def test_create_plan_valid_goal_id(self, thinking_layer):
        """测试有效的计划创建"""
        result = thinking_layer.create_plan("goal_1234")

        assert result is not None
        assert "plan_id" in result
        assert "steps" in result
        assert "estimated_resources" in result
        assert result["plan_id"] == "plan_goal_1234"
        assert len(result["steps"]) == 3
        assert result["estimated_resources"]["cpu"] == "low"

    def test_create_plan_empty_goal_id(self, thinking_layer):
        """测试空目标ID计划创建"""
        with pytest.raises(ValueError, match="goal_id不能为空"):
            thinking_layer.create_plan("")


# ============== ComputationLayer Tests ==============

class TestComputationLayerFacade:
    """计算层门面测试"""

    def test_initialization(self, computation_layer):
        """测试计算层初始化"""
        assert computation_layer is not None
        assert computation_layer.gateway is None
        assert not computation_layer.initialized

    @pytest.mark.asyncio
    async def test_initialize(self, computation_layer):
        """测试计算层异步初始化"""
        await computation_layer.initialize()
        assert computation_layer.initialized

    @pytest.mark.asyncio
    async def test_process_text_without_initialization(self, computation_layer, sample_user_input):
        """测试未初始化时的文本处理"""
        result = await computation_layer.process_text(sample_user_input)

        assert result is not None
        assert computation_layer.initialized
        # 在降级模式下应该返回fallback结果
        if not LLM_AVAILABLE:
            assert result["status"] == "degraded"
            assert result["result"] == "fallback_processing"

    @pytest.mark.asyncio
    async def test_process_text_empty_input(self, computation_layer):
        """测试空输入文本处理"""
        await computation_layer.initialize()

        with pytest.raises(ValueError, match="text不能为空"):
            await computation_layer.process_text("")

    @pytest.mark.asyncio
    async def test_process_text_with_mock_gateway(self, computation_layer, mock_llm_gateway, sample_user_input):
        """测试使用Mock网关的文本处理"""
        computation_layer.gateway = mock_llm_gateway
        computation_layer.initialized = True

        result = await computation_layer.process_text(sample_user_input, task="analysis")

        assert result is not None
        assert result["status"] == "success"
        assert result["result"] == "test_response"
        mock_llm_gateway.route_request.assert_called_once()


# ============== KnowledgeLayer Tests ==============

class TestKnowledgeLayerFacade:
    """知识层门面测试"""

    def test_initialization(self, knowledge_layer):
        """测试知识层初始化"""
        assert knowledge_layer is not None
        assert not knowledge_layer.initialized

    def test_initialize(self, knowledge_layer):
        """测试知识层初始化方法"""
        knowledge_layer.initialize()
        assert knowledge_layer.initialized

    def test_query_valid_question(self, knowledge_layer):
        """测试有效问题查询"""
        result = knowledge_layer.query("什么是Python？")

        assert result is not None
        assert "query" in result
        assert "results" in result
        assert "count" in result
        assert result["count"] == 2

    def test_query_empty_question(self, knowledge_layer):
        """测试空问题查询"""
        with pytest.raises(ValueError, match="question不能为空"):
            knowledge_layer.query("")

    def test_search_skills_valid_keyword(self, knowledge_layer):
        """测试有效关键词技能搜索"""
        result = knowledge_layer.search_skills("推理")

        assert result is not None
        assert "keyword" in result
        assert "skills" in result
        assert "count" in result
        assert result["keyword"] == "推理"
        assert result["count"] == 2

    def test_search_skills_empty_keyword(self, knowledge_layer):
        """测试空关键词技能搜索"""
        with pytest.raises(ValueError, match="keyword不能为空"):
            knowledge_layer.search_skills("")


# ============== ExecutionLayer Tests ==============

class TestExecutionLayerFacade:
    """执行层门面测试"""

    def test_initialization(self, execution_layer):
        """测试执行层初始化"""
        assert execution_layer is not None
        assert not execution_layer.initialized

    def test_initialize(self, execution_layer):
        """测试执行层初始化方法"""
        execution_layer.initialize()
        assert execution_layer.initialized

    def test_execute_task_valid(self, execution_layer, sample_task):
        """测试有效任务执行"""
        result = execution_layer.execute_task(sample_task)

        assert result is not None
        assert "task_id" in result
        assert "status" in result
        assert result["task_id"] == "task_001"
        assert result["status"] == "completed"

    def test_execute_task_empty(self, execution_layer):
        """测试空任务执行"""
        with pytest.raises(ValueError, match="task不能为空"):
            execution_layer.execute_task(None)

        with pytest.raises(ValueError, match="task不能为空"):
            execution_layer.execute_task({})


# ============== IntegratedCognitiveSystem Tests ==============

class TestIntegratedCognitiveSystem:
    """集成认知系统测试"""

    def test_initialization(self, integrated_system):
        """测试集成系统初始化"""
        assert integrated_system is not None
        assert integrated_system.thinking_layer is not None
        assert integrated_system.computation_layer is not None
        assert integrated_system.knowledge_layer is not None
        assert integrated_system.execution_layer is not None

        if COORDINATOR_AVAILABLE:
            assert integrated_system.coordinator is not None

    def test_get_system_status(self, integrated_system):
        """测试获取系统状态"""
        status = integrated_system.get_system_status()

        assert status is not None
        assert "coordinator" in status
        assert "thinking_layer" in status
        assert "computation_layer" in status
        assert "knowledge_layer" in status
        assert "execution_layer" in status

        assert "status" in status["coordinator"]
        assert "available" in status["coordinator"]

    @pytest.mark.asyncio
    async def test_process_request_valid(self, integrated_system, sample_user_input):
        """测试有效请求处理"""
        result = await integrated_system.process_request(sample_user_input)

        assert result is not None
        assert result["status"] == "completed"
        assert "goal" in result
        assert "plan" in result
        assert "knowledge" in result
        assert "computation" in result
        assert "execution" in result

        # 验证目标解析
        assert result["goal"]["description"] == sample_user_input

        # 验证计划创建
        assert len(result["plan"]["steps"]) == 3

    @pytest.mark.asyncio
    async def test_process_request_empty_input(self, integrated_system):
        """测试空输入请求处理"""
        with pytest.raises(ValueError, match="user_input不能为空"):
            await integrated_system.process_request("")

    @pytest.mark.asyncio
    async def test_process_request_multiple_inputs(self, integrated_system):
        """测试多个不同输入的处理"""
        test_cases = [
            "帮我分析这个项目的技术架构",
            "生成一个代码审查报告",
            "查询知识库中的相关信息"
        ]

        for user_input in test_cases:
            result = await integrated_system.process_request(user_input)
            assert result["status"] == "completed"
            assert result["goal"]["description"] == user_input


# ============== Create Functions Tests ==============

class TestCreateFunctions:
    """便捷创建函数测试"""

    def test_create_integrated_system(self):
        """测试创建集成系统函数"""
        system = create_integrated_system()

        assert system is not None
        assert isinstance(system, IntegratedCognitiveSystem)
        assert system.thinking_layer is not None
        assert system.computation_layer is not None
        assert system.knowledge_layer is not None
        assert system.execution_layer is not None


# ============== Edge Cases Tests ==============

class TestEdgeCases:
    """边界情况测试"""

    def test_parse_goal_special_characters(self, thinking_layer):
        """测试特殊字符输入"""
        special_input = "测试@#$%^&*()_+-={}[]|\\:;\"'<>,.?/~`"
        result = thinking_layer.parse_goal(special_input)

        assert result["description"] == special_input

    def test_parse_goal_long_input(self, thinking_layer):
        """测试长输入"""
        long_input = "测试" * 1000
        result = thinking_layer.parse_goal(long_input)

        assert result["description"] == long_input
        assert len(result["goal_id"]) > 0

    @pytest.mark.asyncio
    async def test_concurrent_requests(self, integrated_system):
        """测试并发请求处理"""
        inputs = [f"测试请求_{i}" for i in range(10)]

        tasks = [
            integrated_system.process_request(inp)
            for inp in inputs
        ]

        results = await asyncio.gather(*tasks)

        assert len(results) == 10
        for i, result in enumerate(results):
            assert result["status"] == "completed"
            assert result["goal"]["description"] == inputs[i]


# ============== Performance Tests ==============

class TestPerformance:
    """性能测试"""

    @pytest.mark.slow
    @pytest.mark.asyncio
    async def test_request_processing_speed(self, integrated_system, sample_user_input, benchmark):
        """测试请求处理速度"""
        async def process():
            return await integrated_system.process_request(sample_user_input)

        result = await benchmark(process)
        assert result["status"] == "completed"

    @pytest.mark.slow
    def test_system_initialization_speed(self, benchmark):
        """测试系统初始化速度"""
        system = benchmark(IntegratedCognitiveSystem)
        assert system is not None


# ============== Integration Tests ==============

class TestIntegration:
    """集成测试"""

    @pytest.mark.integration
    @pytest.mark.asyncio
    async def test_full_pipeline(self, integrated_system):
        """测试完整处理流程"""
        user_input = "帮我分析这个项目的技术架构"

        # 1. 处理请求
        result = await integrated_system.process_request(user_input)

        # 2. 验证所有层都参与了处理
        assert "goal" in result
        assert "plan" in result
        assert "knowledge" in result
        assert "computation" in result
        assert "execution" in result

        # 3. 验证系统状态正常
        status = integrated_system.get_system_status()
        assert status["coordinator"]["status"] in ["operational", "degraded"]

    @pytest.mark.integration
    def test_error_recovery(self, integrated_system):
        """测试错误恢复能力"""
        # 测试错误输入
        with pytest.raises(ValueError):
            integrated_system.thinking_layer.parse_goal("")

        # 系统应该仍然可用
        result = integrated_system.thinking_layer.parse_goal("正常输入")
        assert result["status"] == "pending"


# ============== Utility Functions ==============

def run_tests():
    """运行所有测试"""
    exit_code = pytest.main([
        __file__,
        "-v",
        "--tb=short",
        "--asyncio-mode=auto"
    ])
    return exit_code


if __name__ == "__main__":
    # 运行测试
    exit_code = run_tests()
    sys.exit(exit_code)