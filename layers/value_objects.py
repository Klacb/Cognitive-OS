"""
值对象模块 (Value Objects)
根据DOMAIN_MODEL.md实现的不可变值对象
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class TaskContract:
    """
    任务契约 (TaskContract)

    任务执行的正式合约，定义权限、验证和完成标准。

    Attributes:
        contract_id: 契约ID
        goal_ref: 目标引用
        task_ref: 任务引用
        intent: 执行意图
        target_function: 目标函数
        success_criteria: 成功标准列表
        approval: 审批要求
        verification_requirement: 验证要求
        freshness_binding: 新鲜度绑定（秒）
    """
    contract_id: str
    goal_ref: str
    task_ref: str
    intent: str
    target_function: str
    success_criteria: list[str]
    approval: bool
    verification_requirement: str
    freshness_binding: int = 3600  # 默认1小时有效期


@dataclass(frozen=True)
class ModelCallTicket:
    """
    模型调用票据 (ModelCallTicket)

    LLM调用的预算和审计记录。

    Attributes:
        ticket_id: 票据ID
        route_name: 路由名称
        capability_request: 能力请求
        prompt_tokens: 提示词token数
        reserved_response_tokens: 预留响应token数
        budget: 预算配置
        audit_event_id: 审计事件ID
    """
    ticket_id: str
    route_name: str
    capability_request: str
    prompt_tokens: int
    reserved_response_tokens: int
    budget: dict[str, Any]
    audit_event_id: str


@dataclass(frozen=True)
class ExecutionTicket:
    """
    执行票据 (ExecutionTicket)

    工具调用的权限和审计记录。

    Attributes:
        ticket_id: 票据ID
        tool_id: 工具ID
        function_name: 函数名
        capability_class: 能力类别
        approval_required: 是否需要审批
        approved: 是否已审批
        decision_reason: 决策理由
    """
    ticket_id: str
    tool_id: str
    function_name: str
    capability_class: str
    approval_required: bool
    approved: bool
    decision_reason: str


@dataclass(frozen=True)
class VerificationResult:
    """
    验证结果 (VerificationResult)

    任务执行后的验证结果。

    Attributes:
        result_id: 结果ID
        verifier_function: 验证函数
        passed: 是否通过
        requirement: 验证要求
        evidence: 验证证据
        failure_mode: 失败模式（可选）
    """
    result_id: str
    verifier_function: str
    passed: bool
    requirement: str
    evidence: dict[str, Any]
    failure_mode: str | None = None


@dataclass(frozen=True)
class AuditEvent:
    """
    审计事件 (AuditEvent)

    系统重要操作的审计记录。

    Attributes:
        audit_event_id: 审计事件ID
        event_type: 事件类型
        issued_at: 发出时间
        goal_ref: 目标引用
        task_ref: 任务引用
        tool_id: 工具ID
        payload: 事件载荷
    """
    audit_event_id: str
    event_type: str
    issued_at: datetime
    goal_ref: str | None = None
    task_ref: str | None = None
    tool_id: str | None = None
    payload: dict[str, Any] | None = None