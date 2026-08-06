"""
modules/skills/sources/local_source.py

本地技能源适配器
"""

from __future__ import annotations

import hashlib
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional
from .base_source import BaseSkillSource, Skill, SkillMetadata, SourceInfo

logger = logging.getLogger(__name__)


class LocalSkillSource(BaseSkillSource):
    """
    本地技能源适配器

    支持从本地文件系统加载技能包
    """

    def __init__(self, config: Dict[str, Any]):
        """
        初始化本地技能源

        Args:
            config: 源配置，必须包含:
                - id: 源ID
                - name: 源名称
                - path: 本地路径
        """
        super().__init__(config)
        self.path = Path(config.get('path', '.'))

    def fetch_skill_index(self) -> List[SkillMetadata]:
        """
        扫描本地路径中所有 SKILL.md 文件，构建技能索引
        """
        if not self.path.exists():
            logger.warning(f"Local path does not exist: {self.path}")
            return []

        skills = []
        for skill_file in self.path.rglob('SKILL.md'):
            try:
                metadata = self._parse_skill_file(skill_file)
                if metadata:
                    skills.append(metadata)
            except Exception as e:
                logger.error(f"Error parsing skill file {skill_file}: {e}")

        logger.info(f"Found {len(skills)} skills in {self.config['id']}")
        return skills

    def load_skill(self, skill_id: str) -> Optional[Skill]:
        """加载指定技能"""
        # 先查找技能路径
        skill_metadata = None
        for metadata in self.fetch_skill_index():
            if metadata.skill_id == skill_id:
                skill_metadata = metadata
                break

        if not skill_metadata:
            logger.warning(f"Skill {skill_id} not found in {self.config['id']}")
            return None

        # 加载技能内容
        skill_path = self.path / skill_metadata.path
        if not skill_path.exists():
            logger.error(f"Skill file does not exist: {skill_path}")
            return None

        try:
            content = skill_path.read_text(encoding='utf-8')
            skill = Skill(
                id=skill_metadata.skill_id,
                name=skill_metadata.name,
                version=skill_metadata.version,
                description=skill_metadata.description,
                source_id=self.config['id'],
                content=content,
                path=skill_path,
                tags=skill_metadata.tags,
                author=skill_metadata.author,
                dependencies=skill_metadata.dependencies,
                metadata=skill_metadata.metadata
            )
            return skill
        except Exception as e:
            logger.error(f"Error loading skill {skill_id}: {e}")
            return None

    def update_cache(self) -> bool:
        """
        本地源不需要更新缓存

        Returns:
            总是返回 True
        """
        logger.debug(f"Local source {self.config['id']} does not need cache update")
        return True

    def get_source_info(self) -> SourceInfo:
        """获取源信息"""
        return SourceInfo(
            id=self.config['id'],
            name=self.config.get('name', self.config['id']),
            type='local',
            url=self.config.get('path'),
            enabled=self.config.get('enabled', True),
            priority=self.config.get('priority', 5),
            last_updated=datetime.now(),
            status='active' if self.path.exists() else 'error',
            metadata=self.config
        )

    def health_check(self) -> bool:
        """健康检查"""
        return self.path.exists() and self.path.is_dir()

    def _parse_skill_file(self, skill_file: Path) -> Optional[SkillMetadata]:
        """
        解析 SKILL.md 文件，提取元数据

        Args:
            skill_file: SKILL.md 文件路径

        Returns:
            技能元数据
        """
        try:
            content = skill_file.read_text(encoding='utf-8')

            # 计算文件 hash
            file_hash = hashlib.sha256(content.encode()).hexdigest()

            # 相对路径（相对于源根目录）
            relative_path = skill_file.relative_to(self.path)

            # 解析 YAML frontmatter
            metadata = self._parse_frontmatter(content)

            skill_id = f"{self.config['id']}:{metadata.get('name', skill_file.parent.name)}"

            return SkillMetadata(
                skill_id=skill_id,
                source_id=self.config['id'],
                name=metadata.get('name', skill_file.parent.name),
                version=metadata.get('version', '0.1.0'),
                description=metadata.get('description', ''),
                tags=metadata.get('tags', []),
                path=str(relative_path),
                hash=file_hash,
                author=metadata.get('author'),
                dependencies=metadata.get('dependencies', []),
                metadata=metadata
            )
        except Exception as e:
            logger.error(f"Error parsing skill file {skill_file}: {e}")
            return None

    def _parse_frontmatter(self, content: str) -> Dict[str, Any]:
        """
        解析 YAML frontmatter

        Args:
            content: 文件内容

        Returns:
            解析出的元数据字典
        """
        import yaml

        # 检查是否有 frontmatter
        if not content.startswith('---'):
            return {}

        # 提取 frontmatter
        try:
            end_idx = content.index('---', 3)
            frontmatter = content[3:end_idx].strip()
            return yaml.safe_load(frontmatter) or {}
        except (ValueError, yaml.YAMLError) as e:
            logger.warning(f"Failed to parse frontmatter: {e}")
            return {}