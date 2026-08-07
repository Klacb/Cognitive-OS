"""
modules/skills/multi_source_registry.py

多源技能注册中心

统一管理多个技能源（GitHub、本地等），提供统一的技能查询和加载接口。
"""

from __future__ import annotations

import ast
import json
import logging
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any

from .sources import (
    BaseSkillSource,
    GitHubSkillSource,
    LocalSkillSource,
    Skill,
    SkillMetadata,
    SourceInfo,
)

logger = logging.getLogger(__name__)


class MultiSourceSkillRegistry:
    """
    多源技能注册中心

    职责：
    1. 统一管理多个技能源
    2. 提供统一的技能查询、加载接口
    3. 处理技能冲突和版本管理
    4. 维护技能索引和元数据
    """

    def __init__(
        self,
        config_path: Path | None = None,
        cache_root: Path | None = None,
        db_path: Path | None = None,
    ):
        """
        初始化多源技能注册中心

        Args:
            config_path: 配置文件路径（默认: config/skill_sources.yaml）
            cache_root: 缓存根目录
            db_path: 数据库路径（默认: modules/skills/cache/metadata.db）
        """
        self.config_path = config_path or Path("config/skill_sources.yaml")
        self.cache_root = cache_root or Path.home() / '.conos' / 'skill_cache'
        self.db_path = db_path or Path("modules/skills/cache/metadata.db")

        # 源注册表
        self._sources: dict[str, BaseSkillSource] = {}

        # 技能索引缓存
        self._skill_index: dict[str, SkillMetadata] = {}

        # 初始化数据库
        self._init_database()

        # 加载配置
        self._load_config()

    def _init_database(self):
        """初始化 SQLite 数据库"""
        # 确保目录存在
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        # 创建技能源表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skill_sources (
                id TEXT PRIMARY KEY,
                name TEXT,
                type TEXT,
                url TEXT,
                last_updated TIMESTAMP,
                status TEXT
            )
        ''')

        # 创建技能索引表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skill_index (
                skill_id TEXT PRIMARY KEY,
                source_id TEXT,
                name TEXT,
                version TEXT,
                description TEXT,
                tags JSON,
                path TEXT,
                hash TEXT,
                last_accessed TIMESTAMP,
                FOREIGN KEY (source_id) REFERENCES skill_sources(id)
            )
        ''')

        # 创建技能依赖表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skill_dependencies (
                skill_id TEXT,
                dependency TEXT,
                version_constraint TEXT,
                PRIMARY KEY (skill_id, dependency)
            )
        ''')

        conn.commit()
        conn.close()

    def _load_config(self):
        """加载配置文件"""
        if not self.config_path.exists():
            logger.warning(f"Config file not found: {self.config_path}")
            return

        try:
            import yaml
            with open(self.config_path, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)

            sources_config = config.get('sources', [])
            for source_config in sources_config:
                self.register_source(source_config)

            logger.info(f"Loaded {len(self._sources)} skill sources from config")
        except (yaml.YAMLError, FileNotFoundError, PermissionError) as e:
            logger.error(f"Error loading config: {e}")

    def register_source(self, source_config: dict[str, Any]) -> str:
        """
        注册一个新的技能源

        Args:
            source_config: 源配置字典

        Returns:
            源ID
        """
        source_id = source_config.get('id')
        if not source_id:
            raise ValueError("Source config must have 'id' field")

        source_type = source_config.get('type', 'github')

        # 根据类型创建对应的源适配器
        source_class: type[BaseSkillSource]
        if source_type == 'github':
            source_class = GitHubSkillSource
        elif source_type == 'local':
            source_class = LocalSkillSource
        else:
            raise ValueError(f"Unsupported source type: {source_type}")

        # 创建源实例
        if source_type == 'github':
            source = source_class(source_config, cache_root=self.cache_root / 'github')
        else:
            source = source_class(source_config)

        # 初始化源
        if source.initialize():
            self._sources[source_id] = source
            logger.info(f"Successfully registered source: {source_id}")

            # 更新数据库
            self._update_source_db(source_id, source)

            # 索引技能
            self._index_skills(source_id, source)
        else:
            logger.error(f"Failed to initialize source: {source_id}")

        return source_id

    def load_skill(self, skill_id: str) -> Skill | None:
        """
        从合适的源加载技能

        Args:
            skill_id: 技能ID

        Returns:
            技能对象，如果不存在返回 None
        """
        # 从索引中查找技能
        if skill_id not in self._skill_index:
            # 尝试从数据库查找
            self._load_skill_index_from_db(skill_id)

        if skill_id not in self._skill_index:
            logger.warning(f"Skill not found: {skill_id}")
            return None

        metadata = self._skill_index[skill_id]
        source_id = metadata.source_id

        # 从对应的源加载技能
        if source_id not in self._sources:
            logger.error(f"Source not found: {source_id}")
            return None

        source = self._sources[source_id]
        skill = source.load_skill(skill_id)

        if skill:
            # 更新最后访问时间
            self._update_last_accessed(skill_id)

        return skill

    def search_skills(self, query: str, filters: dict[str, Any] | None = None) -> list[SkillMetadata]:
        """
        跨源搜索技能

        Args:
            query: 搜索查询（技能名称或描述）
            filters: 过滤条件（tags, source_id, etc.）

        Returns:
            匹配的技能元数据列表
        """
        filters = filters or {}
        results = []

        query_lower = query.lower()

        # 在索引中搜索
        for skill_id, metadata in self._skill_index.items():
            # 文本匹配
            if query_lower in metadata.name.lower() or query_lower in metadata.description.lower():
                # 应用过滤器
                if self._matches_filters(metadata, filters):
                    results.append(metadata)

        # 按优先级和相关性排序
        results.sort(key=lambda m: (
            -self._sources.get(m.source_id, LocalSkillSource({})).get_source_info().priority,
            m.name
        ))

        return results

    def update_source(self, source_id: str) -> bool:
        """
        更新指定源的技能索引

        Args:
            source_id: 源ID

        Returns:
            是否成功更新
        """
        if source_id not in self._sources:
            logger.warning(f"Source not found: {source_id}")
            return False

        source = self._sources[source_id]

        if source.update_cache():
            # 重新索引技能
            self._index_skills(source_id, source)
            return True

        return False

    def update_all_sources(self) -> dict[str, bool]:
        """
        更新所有源

        Returns:
            源ID到更新结果的映射
        """
        results = {}
        for source_id in self._sources:
            results[source_id] = self.update_source(source_id)
        return results

    def list_sources(self) -> list[SourceInfo]:
        """
        列出所有已注册的技能源

        Returns:
            源信息列表
        """
        return [source.get_source_info() for source in self._sources.values()]

    def get_skill_count(self) -> int:
        """获取已索引的技能总数"""
        return len(self._skill_index)

    def _index_skills(self, source_id: str, source: BaseSkillSource):
        """索引源中的所有技能"""
        logger.info(f"Indexing skills for source: {source_id}")

        skills_metadata = source.fetch_skill_index()

        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        for metadata in skills_metadata:
            # 添加到内存索引
            self._skill_index[metadata.skill_id] = metadata

            # 添加到数据库
            cursor.execute('''
                INSERT OR REPLACE INTO skill_index
                (skill_id, source_id, name, version, description, tags, path, hash, last_accessed)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                metadata.skill_id,
                metadata.source_id,
                metadata.name,
                metadata.version,
                metadata.description,
                str(metadata.tags),
                metadata.path,
                metadata.hash,
                metadata.last_accessed or datetime.now()
            ))

        conn.commit()
        conn.close()

        logger.info(f"Indexed {len(skills_metadata)} skills for source: {source_id}")

    def _update_source_db(self, source_id: str, source: BaseSkillSource):
        """更新源信息到数据库"""
        info = source.get_source_info()

        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        cursor.execute('''
            INSERT OR REPLACE INTO skill_sources
            (id, name, type, url, last_updated, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            info.id,
            info.name,
            info.type,
            info.url,
            info.last_updated or datetime.now(),
            info.status
        ))

        conn.commit()
        conn.close()

    def _load_skill_index_from_db(self, skill_id: str):
        """从数据库加载技能索引"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        cursor.execute('''
            SELECT skill_id, source_id, name, version, description, tags, path, hash, last_accessed
            FROM skill_index
            WHERE skill_id = ?
        ''', (skill_id,))

        row = cursor.fetchone()
        conn.close()

        if row:
            # 安全解析tags - 避免eval()的安全漏洞
            tags_data = []
            if row[5]:
                try:
                    # 首先尝试json解析（推荐格式）
                    tags_data = json.loads(row[5])
                except (json.JSONDecodeError, TypeError):
                    try:
                        # 回退到ast.literal_eval（比eval安全）
                        tags_data = ast.literal_eval(row[5])
                    except (ValueError, SyntaxError):
                        logger.warning(f"无法解析tags数据: {row[5]}")
                        tags_data = []

            metadata = SkillMetadata(
                skill_id=row[0],
                source_id=row[1],
                name=row[2],
                version=row[3],
                description=row[4],
                tags=tags_data,
                path=row[6],
                hash=row[7],
                last_accessed=row[8] if row[8] else None,
            )
            self._skill_index[skill_id] = metadata

    def _update_last_accessed(self, skill_id: str):
        """更新技能的最后访问时间"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE skill_index
            SET last_accessed = ?
            WHERE skill_id = ?
        ''', (datetime.now(), skill_id))

        conn.commit()
        conn.close()

    def _matches_filters(self, metadata: SkillMetadata, filters: dict[str, Any]) -> bool:
        """检查技能是否匹配过滤器"""
        # 按源过滤
        if 'source_id' in filters and metadata.source_id != filters['source_id']:
            return False

        # 按标签过滤
        if 'tags' in filters:
            filter_tags = set(filters['tags'])
            skill_tags = set(metadata.tags)
            if not filter_tags.intersection(skill_tags):
                return False

        return True