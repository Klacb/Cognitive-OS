"""
领域服务单元测试 (Domain Services Unit Tests)
测试layers/domain_services.py中的领域服务
"""

import pytest

from layers.domain_services import ReasoningService, LearningService, PredictionService
from layers.entities import Goal, Task


class TestReasoningService:
    """ReasoningService领域服务测试"""

    def setup_method(self) -> None:
        """测试前准备"""
        self.service = ReasoningService()

    def test_deliberate_with_candidates(self) -> None:
        """测试有候选动作的慎思决策"""
        workspace = {"state": "active"}
        obs = {"type": "observation"}
        candidates = [
            {"action": "execute_task", "confidence": 0.8},
            {"action": "wait", "confidence": 0.3},
        ]

        result = self.service.deliberate(workspace, obs, candidates)

        assert result["decision"] == "execute_task"
        assert result["confidence"] == 0.8
        assert result["reason"] == "highest_priority"

    def test_deliberate_without_candidates(self) -> None:
        """测试无候选动作的慎思决策"""
        workspace = {}
        obs = {}
        candidates = []

        result = self.service.deliberate(workspace, obs, candidates)

        assert result["decision"] == "wait"
        assert result["reason"] == "no_candidates"

    def test_infer_goal(self) -> None:
        """测试目标推断"""
        obs = {
            "goal_id": "goal_test",
            "goal_description": "测试目标",
            "priority": 2,
        }

        goal = self.service.infer_goal(obs)

        assert isinstance(goal, Goal)
        assert goal.goal_id == "goal_test"
        assert goal.description == "测试目标"
        assert goal.priority == 2
        assert goal.status == "active"

    def test_select_action(self) -> None:
        """测试行动选择"""
        candidates = [
            {"action": "action_a", "confidence": 0.6},
            {"action": "action_b", "confidence": 0.9},
            {"action": "action_c", "confidence": 0.4},
        ]

        result = self.service.select_action(candidates)

        assert result["action"] == "action_b"
        assert result["confidence"] == 0.9

    def test_select_action_empty_candidates(self) -> None:
        """测试空候选列表的行动选择"""
        result = self.service.select_action([])

        assert result["action"] == "wait"
        assert result["reason"] == "no_candidates"


class TestLearningService:
    """LearningService领域服务测试"""

    def setup_method(self) -> None:
        """测试前准备"""
        self.service = LearningService()

    def test_learn_from_success_episode(self) -> None:
        """测试从成功回合学习"""
        episode = {
            "outcome": "success",
            "actions": ["action1", "action2"],
            "reward": 1.0,
        }

        result = self.service.learn_from_episode(episode)

        assert result is True

    def test_learn_from_failure_episode(self) -> None:
        """测试从失败回合学习"""
        episode = {
            "outcome": "failure",
            "actions": ["action1"],
            "error": "timeout",
        }

        result = self.service.learn_from_episode(episode)

        assert result is False

    def test_consolidate_memory(self) -> None:
        """测试记忆巩固"""
        result = self.service.consolidate_memory()

        assert "consolidated_items" in result
        assert "merged_items" in result
        assert "archived_items" in result
        assert "timestamp" in result

    def test_update_policy_positive_feedback(self) -> None:
        """测试正向反馈的策略更新"""
        feedback = {
            "performance_delta": 0.2,
            "source": "episode_reward",
        }

        result = self.service.update_policy(feedback)

        assert result["policy_updated"] is True
        assert result["performance_delta"] == 0.2
        assert result["adjustment_factor"] == 0.1

    def test_update_policy_negative_feedback(self) -> None:
        """测试负向反馈的策略更新"""
        feedback = {
            "performance_delta": -0.15,
            "source": "episode_reward",
        }

        result = self.service.update_policy(feedback)

        assert result["policy_updated"] is True
        assert result["adjustment_factor"] == -0.1


class TestPredictionService:
    """PredictionService领域服务测试"""

    def setup_method(self) -> None:
        """测试前准备"""
        self.service = PredictionService()

    def test_predict_outcome_simple_task(self) -> None:
        """测试简单任务的成功率预测"""
        task = Task(
            task_id="task_001",
            goal_id="goal_001",
            dependencies=[],
        )

        probability = self.service.predict_outcome(task)

        assert 0.0 <= probability <= 1.0
        assert probability > 0.8  # 简单任务成功率高

    def test_predict_outcome_complex_task(self) -> None:
        """测试复杂任务的成功率预测"""
        task = Task(
            task_id="task_002",
            goal_id="goal_002",
            dependencies=["task_a", "task_b", "task_c", "task_d"],
        )

        probability = self.service.predict_outcome(task)

        assert 0.0 <= probability <= 1.0
        # 复杂任务成功率较低

    def test_simulate_counterfactual(self) -> None:
        """测试反事实模拟"""
        state = {"status": "active", "resources": 100}
        action = {"action": "execute", "params": {}}

        result = self.service.simulate_counterfactual(state, action)

        assert "predicted_state" in result
        assert "probability" in result
        assert "alternative_outcomes" in result
        assert result["predicted_state"]["status"] == "active"
        assert result["predicted_state"]["action_executed"] == "execute"

    def test_update_model(self) -> None:
        """测试模型更新"""
        feedback = {
            "new_evidence": "evidence_001",
            "confidence": 0.9,
        }

        result = self.service.update_model(feedback)

        assert result["model_updated"] is True
        assert result["update_type"] == "incremental"
        assert "timestamp" in result