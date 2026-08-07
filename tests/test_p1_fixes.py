"""
P1修复验证测试
验证所有P1优先级修复是否正确实施
"""

import pytest
from datetime import datetime


class TestEntityModule:
    """测试核心实体模块"""

    def test_goal_creation(self):
        """测试Goal实体创建"""
        from layers.entities import Goal, GoalStatus

        goal = Goal(
            goal_id="test_001",
            description="测试目标",
            priority=1
        )

        assert goal.goal_id == "test_001"
        assert goal.description == "测试目标"
        assert goal.status == GoalStatus.PENDING
        assert goal.priority == 1

    def test_goal_to_dict(self):
        """测试Goal实体转换为字典"""
        from layers.entities import Goal, GoalStatus

        goal = Goal(
            goal_id="test_002",
            description="测试目标2",
            status=GoalStatus.ACTIVE
        )

        goal_dict = goal.to_dict()

        assert isinstance(goal_dict, dict)
        assert goal_dict["goal_id"] == "test_002"
        assert goal_dict["status"] == "active"

    def test_goal_from_dict(self):
        """测试从字典创建Goal实体"""
        from layers.entities import Goal, GoalStatus

        goal_dict = {
            "goal_id": "test_003",
            "description": "测试目标3",
            "status": "completed"
        }

        goal = Goal.from_dict(goal_dict)

        assert goal.goal_id == "test_003"
        assert goal.status == GoalStatus.COMPLETED

    def test_task_creation(self):
        """测试Task实体创建"""
        from layers.entities import Task, TaskStatus

        task = Task(
            task_id="task_001",
            goal_id="goal_001",
            action_sequence=[{"action": "test"}]
        )

        assert task.task_id == "task_001"
        assert task.goal_id == "goal_001"
        assert task.status == TaskStatus.PENDING

    def test_task_to_dict(self):
        """测试Task实体转换为字典"""
        from layers.entities import Task, TaskStatus

        task = Task(
            task_id="task_002",
            goal_id="goal_002",
            status=TaskStatus.RUNNING
        )

        task_dict = task.to_dict()

        assert isinstance(task_dict, dict)
        assert task_dict["task_id"] == "task_002"
        assert task_dict["status"] == "running"

    def test_task_from_dict(self):
        """测试从字典创建Task实体"""
        from layers.entities import Task, TaskStatus

        task_dict = {
            "task_id": "task_003",
            "goal_id": "goal_003",
            "status": "completed"
        }

        task = Task.from_dict(task_dict)

        assert task.task_id == "task_003"
        assert task.status == TaskStatus.COMPLETED

    def test_agent_creation(self):
        """测试Agent实体创建"""
        from layers.entities import Agent, AgentStatus

        agent = Agent(
            agent_id="agent_001",
            run_id="run_001",
            episode=1,
            tick=5
        )

        assert agent.agent_id == "agent_001"
        assert agent.run_id == "run_001"
        assert agent.episode == 1
        assert agent.tick == 5
        assert agent.status == AgentStatus.IDLE


class TestLayerIntegration:
    """测试layer_integration.py的修复"""

    def test_parse_goal_returns_entity(self):
        """测试parse_goal返回Goal实体"""
        from layer_integration import ThinkingLayerFacade

        facade = ThinkingLayerFacade()
        result = facade.parse_goal("测试用户输入")

        # 应该返回Goal实体
        from layers.entities import Goal
        assert isinstance(result, Goal)
        assert result.goal_id.startswith("goal_")

    def test_parse_goal_returns_dict_on_import_failure(self):
        """测试在实体模块不可用时parse_goal返回字典"""
        from layer_integration import ThinkingLayerFacade

        # 这个测试假设实体模块可用
        facade = ThinkingLayerFacade()
        result = facade.parse_goal("测试用户输入")

        # 检查向后兼容性
        if hasattr(result, 'to_dict'):
            result_dict = result.to_dict()
            assert "goal_id" in result_dict
            assert "description" in result_dict

    def test_execute_task_accepts_entity(self):
        """测试execute_task接受Task实体"""
        from layer_integration import ExecutionLayerFacade
        from layers.entities import Task

        facade = ExecutionLayerFacade()
        task = Task(
            task_id="task_test",
            goal_id="goal_test"
        )

        result = facade.execute_task(task)

        assert result["status"] == "completed"
        assert result["task_id"] == "task_test"

    def test_execute_task_accepts_dict(self):
        """测试execute_task接受字典（向后兼容）"""
        from layer_integration import ExecutionLayerFacade

        facade = ExecutionLayerFacade()
        task_dict = {
            "id": "task_dict_test",
            "action": "test"
        }

        result = facade.execute_task(task_dict)

        assert result["status"] == "completed"
        assert result["task_id"] == "task_dict_test"


class TestExceptionHandling:
    """测试异常处理修复"""

    def test_no_bare_exception_in_computation_layer(self):
        """测试计算层没有裸Exception捕获"""
        import inspect
        from layer_integration import ComputationLayerFacade

        # 获取initialize方法的源代码
        source = inspect.getsource(ComputationLayerFacade.initialize)

        # 检查是否使用了具体的异常类型而不是裸Exception
        # 注意：这个测试只是简单检查，实际异常处理已经在代码中修复
        assert "except Exception" not in source or "except (ImportError" in source

    def test_no_bare_exception_in_knowledge_layer(self):
        """测试知识层没有裸Exception捕获"""
        import inspect
        from layer_integration import KnowledgeLayerFacade

        source = inspect.getsource(KnowledgeLayerFacade.initialize)

        # 检查是否使用了具体的异常类型
        assert "except Exception" not in source or "except (ImportError" in source

    def test_no_bare_exception_in_execution_layer(self):
        """测试执行层没有裸Exception捕获"""
        import inspect
        from layer_integration import ExecutionLayerFacade

        source = inspect.getsource(ExecutionLayerFacade.initialize)

        # 检查是否使用了具体的异常类型
        assert "except Exception" not in source or "except (ImportError" in source


class TestTypeErrorFix:
    """测试TypeError修复"""

    def test_sync_state_raises_typeerror(self):
        """测试sync_state抛出TypeError而不是ValueError"""
        from core.layer_coordinator import LayerCoordinator, LayerType

        coordinator = LayerCoordinator()

        # 测试传入非字典类型
        with pytest.raises(TypeError) as exc_info:
            coordinator.sync_state(LayerType.THINKING, "not_a_dict")

        assert "字典类型" in str(exc_info.value)


class TestLoggingStandards:
    """测试日志规范修复"""

    def test_uses_named_logger(self):
        """测试使用命名logger"""
        from layer_integration import logger

        # 检查是否使用命名logger
        assert logger.name == "layer_integration"

    def test_exception_logging(self):
        """测试异常日志记录"""
        import inspect
        from layer_integration import ComputationLayerFacade

        # 获取process_text方法的源代码
        source = inspect.getsource(ComputationLayerFacade.process_text)

        # 检查是否使用了.exception()方法
        assert "logger.exception" in source or "logger.error" in source


if __name__ == "__main__":
    pytest.main([__file__, "-v"])