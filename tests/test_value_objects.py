"""
值对象单元测试 (Value Objects Unit Tests)
测试layers/value_objects.py中的不可变值对象
"""

import pytest
from datetime import datetime

from layers.value_objects import (
    TaskContract,
    ModelCallTicket,
    ExecutionTicket,
    VerificationResult,
    AuditEvent,
)


class TestTaskContract:
    """TaskContract值对象测试"""

    def test_create_task_contract(self) -> None:
        """测试创建任务契约"""
        contract = TaskContract(
            contract_id="contract_001",
            goal_ref="goal_001",
            task_ref="task_001",
            intent="执行数据分析任务",
            target_function="analyze_data",
            success_criteria=["数据正确加载", "分析结果符合预期"],
            approval=True,
            verification_requirement="必须验证数据完整性",
            freshness_binding=7200,
        )

        assert contract.contract_id == "contract_001"
        assert contract.goal_ref == "goal_001"
        assert contract.task_ref == "task_001"
        assert contract.intent == "执行数据分析任务"
        assert contract.target_function == "analyze_data"
        assert len(contract.success_criteria) == 2
        assert contract.approval is True
        assert contract.verification_requirement == "必须验证数据完整性"
        assert contract.freshness_binding == 7200

    def test_task_contract_immutable(self) -> None:
        """测试任务契约不可变性"""
        contract = TaskContract(
            contract_id="contract_002",
            goal_ref="goal_002",
            task_ref="task_002",
            intent="测试任务",
            target_function="test_function",
            success_criteria=["测试通过"],
            approval=False,
            verification_requirement="验证通过",
        )

        # 尝试修改应该抛出异常
        with pytest.raises(AttributeError):
            contract.contract_id = "modified"  # type: ignore[misc]

    def test_task_contract_default_freshness(self) -> None:
        """测试任务契约默认新鲜度"""
        contract = TaskContract(
            contract_id="contract_003",
            goal_ref="goal_003",
            task_ref="task_003",
            intent="测试",
            target_function="test",
            success_criteria=[],
            approval=False,
            verification_requirement="",
        )

        assert contract.freshness_binding == 3600  # 默认1小时


class TestModelCallTicket:
    """ModelCallTicket值对象测试"""

    def test_create_model_call_ticket(self) -> None:
        """测试创建模型调用票据"""
        ticket = ModelCallTicket(
            ticket_id="ticket_001",
            route_name="reasoning_route",
            capability_request="complex_reasoning",
            prompt_tokens=500,
            reserved_response_tokens=1000,
            budget={"max_tokens": 1500, "temperature": 0.7},
            audit_event_id="audit_001",
        )

        assert ticket.ticket_id == "ticket_001"
        assert ticket.route_name == "reasoning_route"
        assert ticket.capability_request == "complex_reasoning"
        assert ticket.prompt_tokens == 500
        assert ticket.reserved_response_tokens == 1000
        assert ticket.budget["max_tokens"] == 1500
        assert ticket.audit_event_id == "audit_001"

    def test_model_call_ticket_immutable(self) -> None:
        """测试模型调用票据不可变性"""
        ticket = ModelCallTicket(
            ticket_id="ticket_002",
            route_name="test",
            capability_request="test",
            prompt_tokens=100,
            reserved_response_tokens=200,
            budget={},
            audit_event_id="audit_002",
        )

        with pytest.raises(AttributeError):
            ticket.prompt_tokens = 999  # type: ignore[misc]


class TestExecutionTicket:
    """ExecutionTicket值对象测试"""

    def test_create_execution_ticket(self) -> None:
        """测试创建执行票据"""
        ticket = ExecutionTicket(
            ticket_id="exec_001",
            tool_id="tool_001",
            function_name="execute_task",
            capability_class="file_operations",
            approval_required=True,
            approved=True,
            decision_reason="权限验证通过",
        )

        assert ticket.ticket_id == "exec_001"
        assert ticket.tool_id == "tool_001"
        assert ticket.function_name == "execute_task"
        assert ticket.capability_class == "file_operations"
        assert ticket.approval_required is True
        assert ticket.approved is True
        assert ticket.decision_reason == "权限验证通过"

    def test_execution_ticket_immutable(self) -> None:
        """测试执行票据不可变性"""
        ticket = ExecutionTicket(
            ticket_id="exec_002",
            tool_id="tool_002",
            function_name="test",
            capability_class="test",
            approval_required=False,
            approved=False,
            decision_reason="",
        )

        with pytest.raises(AttributeError):
            ticket.approved = True  # type: ignore[misc]


class TestVerificationResult:
    """VerificationResult值对象测试"""

    def test_create_verification_result_pass(self) -> None:
        """测试创建通过的验证结果"""
        result = VerificationResult(
            result_id="result_001",
            verifier_function="verify_data_integrity",
            passed=True,
            requirement="数据完整性检查",
            evidence={"checksum": "abc123", "size": 1024},
        )

        assert result.result_id == "result_001"
        assert result.verifier_function == "verify_data_integrity"
        assert result.passed is True
        assert result.requirement == "数据完整性检查"
        assert result.evidence["checksum"] == "abc123"
        assert result.failure_mode is None

    def test_create_verification_result_fail(self) -> None:
        """测试创建失败的验证结果"""
        result = VerificationResult(
            result_id="result_002",
            verifier_function="verify_permissions",
            passed=False,
            requirement="权限验证",
            evidence={"missing_permissions": ["write", "execute"]},
            failure_mode="权限不足",
        )

        assert result.passed is False
        assert result.failure_mode == "权限不足"


class TestAuditEvent:
    """AuditEvent值对象测试"""

    def test_create_audit_event(self) -> None:
        """测试创建审计事件"""
        now = datetime.now()
        event = AuditEvent(
            audit_event_id="audit_001",
            event_type="action_executed",
            issued_at=now,
            goal_ref="goal_001",
            task_ref="task_001",
            tool_id="tool_001",
            payload={"action": "file_write", "result": "success"},
        )

        assert event.audit_event_id == "audit_001"
        assert event.event_type == "action_executed"
        assert event.issued_at == now
        assert event.goal_ref == "goal_001"
        assert event.task_ref == "task_001"
        assert event.tool_id == "tool_001"
        assert event.payload["action"] == "file_write"

    def test_audit_event_minimal(self) -> None:
        """测试创建最小审计事件"""
        now = datetime.now()
        event = AuditEvent(
            audit_event_id="audit_002",
            event_type="system_startup",
            issued_at=now,
        )

        assert event.audit_event_id == "audit_002"
        assert event.event_type == "system_startup"
        assert event.issued_at == now
        assert event.goal_ref is None
        assert event.task_ref is None
        assert event.tool_id is None
        assert event.payload is None