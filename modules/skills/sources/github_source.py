"""
modules/skills/sources/github_source.py

GitHub 技能源适配器
"""

from __future__ import annotations

import hashlib
import logging
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional
from .base_source import BaseSkillSource, Skill, SkillMetadata, SourceInfo

logger = logging.getLogger(__name__)


class GitHubSkillSource(BaseSkillSource):
    """
    GitHub 技能源适配器

    支持从 GitHub 仓库加载技能包
    """

    def __init__(self, config: Dict[str, Any], cache_root: Optional[Path] = None):
        """
        初始化 GitHub 技能源

        Args:
            config: 源配置，必须包含:
                - id: 源ID
                - name: 源名称
                - url: GitHub 仓库 URL
                - branch: 分支名称（默认 main）
            cache_root: 缓存根目录
        """
        super().__init__(config)

        self.url = config.get('url')
        self.branch = config.get('branch', 'main')
        self.cache_root = cache_root or Path.home() / '.conos' / 'skill_cache' / 'github'

        # 缓存路径: cache_root / source_id
        self.cache_path = self.cache_root / self.config['id']

    def initialize(self) -> bool:
        """初始化：clone 或更新仓库"""
        try:
            if not self.cache_path.exists():
                logger.info(f"Cloning {self.url} to {self.cache_path}")
                subprocess.run(
                    ['git', 'clone', '-b', self.branch, self.url, str(self.cache_path)],
                    check=True,
                    capture_output=True,
                    text=True
                )
            else:
                logger.info(f"Repository already exists at {self.cache_path}")
                # 确保在正确的分支
                subprocess.run(
                    ['git', 'checkout', self.branch],
                    cwd=str(self.cache_path),
                    check=True,
                    capture_output=True,
                    text=True
                )
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to initialize GitHub source: {e.stderr}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error initializing GitHub source: {e}")
            return False

    def update_cache(self) -> bool:
        """更新缓存：git pull"""
        try:
            if not self.cache_path.exists():
                return self.initialize()

            logger.info(f"Updating cache for {self.config['id']}")
            result = subprocess.run(
                ['git', 'pull', 'origin', self.branch],
                cwd=str(self.cache_path),
                capture_output=True,
                text=True
            )

            if result.returncode != 0:
                logger.error(f"Failed to update cache: {result.stderr}")
                return False

            logger.info(f"Cache updated successfully for {self.config['id']}")
            return True
        except Exception as e:
            logger.error(f"Error updating cache: {e}")
            return False

    def fetch_skill_index(self) -> List[SkillMetadata]:
        """
        扫描仓库中所有 SKILL.md 文件，构建技能索引
        """
        if not self.cache_path.exists():
            logger.warning(f"Cache path does not exist: {self.cache_path}")
            return []

        skills = []
        for skill_file in self.cache_path.rglob('SKILL.md'):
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
        skill_path = self.cache_path / skill_metadata.path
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

    def get_source_info(self) -> SourceInfo:
        """获取源信息"""
        last_updated = None
        status = "unknown"

        if self.cache_path.exists():
            try:
                # 获取最后一次提交时间
                result = subprocess.run(
                    ['git', 'log', '-1', '--format=%ct'],
                    cwd=str(self.cache_path),
                    capture_output=True,
                    text=True
                )
                if result.returncode == 0:
                    timestamp = int(result.stdout.strip())
                    last_updated = datetime.fromtimestamp(timestamp)
                    status = "active"
            except Exception:
                status = "error"

        return SourceInfo(
            id=self.config['id'],
            name=self.config.get('name', self.config['id']),
            type='github',
            url=self.url,
            branch=self.branch,
            enabled=self.config.get('enabled', True),
            priority=self.config.get('priority', 5),
            last_updated=last_updated,
            status=status,
            metadata=self.config
        )

    def health_check(self) -> bool:
        """健康检查"""
        if not self.cache_path.exists():
            return False

        try:
            # 检查是否是有效的 git 仓库
            result = subprocess.run(
                ['git', 'status'],
                cwd=str(self.cache_path),
                capture_output=True,
                text=True
            )
            return result.returncode == 0
        except Exception:
            return False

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

            # 相对路径（相对于缓存根目录）
            relative_path = skill_file.relative_to(self.cache_path)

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