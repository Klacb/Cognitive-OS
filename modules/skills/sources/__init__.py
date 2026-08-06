"""
modules/skills/sources/__init__.py

技能源适配器模块
"""

from .base_source import BaseSkillSource, SourceInfo, SkillMetadata
from .github_source import GitHubSkillSource
from .local_source import LocalSkillSource

__all__ = [
    "BaseSkillSource",
    "SourceInfo",
    "SkillMetadata",
    "GitHubSkillSource",
    "LocalSkillSource",
]