"""
modules/skills/sources/base_source.py

技能源基础接口定义
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional
from pathlib import Path


@dataclass
class SourceInfo:
    """技能源信息"""
    id: str
    name: str
    type: str  # github, local, npm
    url: Optional[str] = None
    branch: Optional[str] = None
    enabled: bool = True
    priority: int = 5
    last_updated: Optional[datetime] = None
    status: str = "unknown"  # unknown, active, error, disabled
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SkillMetadata:
    """技能元数据"""
    skill_id: str
    source_id: str
    name: str
    version: str
    description: str
    tags: List[str]
    path: str
    hash: Optional[str] = None
    author: Optional[str] = None
    dependencies: List[str] = field(default_factory=list)
    last_accessed: Optional[datetime] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Skill:
    """技能对象"""
    id: str
    name: str
    version: str
    description: str
    source_id: str
    content: str  # SKILL.md 的完整内容
    path: Path
    tags: List[str] = field(default_factory=list)
    author: Optional[str] = None
    dependencies: List[str] = field(default_factory=list)
    parameters: Dict[str, Any] = field(default_factory=dict)
    examples: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


class BaseSkillSource(ABC):
    """
    技能源基础接口

    所有技能源适配器必须实现此接口
    """

    def __init__(self, config: Dict[str, Any]):
        """
        初始化技能源

        Args:
            config: 源配置字典，包含 url, branch, enabled 等
        """
        self.config = config
        self._info: Optional[SourceInfo] = None

    @abstractmethod
    def fetch_skill_index(self) -> List[SkillMetadata]:
        """
        获取该源的所有技能索引

        Returns:
            技能元数据列表
        """
        pass

    @abstractmethod
    def load_skill(self, skill_id: str) -> Optional[Skill]:
        """
        加载指定的技能

        Args:
            skill_id: 技能ID

        Returns:
            技能对象，如果不存在返回 None
        """
        pass

    @abstractmethod
    def update_cache(self) -> bool:
        """
        更新本地缓存

        Returns:
            是否成功更新
        """
        pass

    @abstractmethod
    def get_source_info(self) -> SourceInfo:
        """
        获取源的信息

        Returns:
            源信息对象
        """
        pass

    def initialize(self) -> bool:
        """
        初始化源（可选实现）

        Returns:
            是否成功初始化
        """
        return True

    def cleanup(self) -> bool:
        """
        清理源资源（可选实现）

        Returns:
            是否成功清理
        """
        return True

    def health_check(self) -> bool:
        """
        健康检查（可选实现）

        Returns:
            源是否健康
        """
        return True

    def _log(self, level: str, message: str, **kwargs):
        """内部日志方法"""
        import logging
        logger = logging.getLogger(f"skill_source.{self.config.get('id', 'unknown')}")
        getattr(logger, level)(message, **kwargs)