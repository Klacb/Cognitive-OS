#!/usr/bin/env python3
"""
scripts/init_multi_source_skills.py

初始化多源技能包系统

用法:
    python scripts/init_multi_source_skills.py
    python scripts/init_multi_source_skills.py --update-all
    python scripts/init_multi_source_skills.py --list-skills
"""

import argparse
import logging
import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from modules.skills.multi_source_registry import MultiSourceSkillRegistry

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description='初始化Cognitive-OS多源技能包系统')
    parser.add_argument(
        '--update-all',
        action='store_true',
        help='更新所有技能源'
    )
    parser.add_argument(
        '--list-skills',
        action='store_true',
        help='列出所有已索引的技能'
    )
    parser.add_argument(
        '--search',
        type=str,
        help='搜索技能'
    )
    parser.add_argument(
        '--config',
        type=Path,
        default=Path('config/skill_sources.yaml'),
        help='配置文件路径'
    )

    args = parser.parse_args()

    logger.info("=" * 60)
    logger.info("Cognitive-OS 多源技能包系统初始化")
    logger.info("=" * 60)

    # 初始化注册中心
    registry = MultiSourceSkillRegistry(config_path=args.config)

    # 列出已注册的源
    logger.info("\n已注册的技能源:")
    logger.info("-" * 60)
    sources = registry.list_sources()
    for source in sources:
        logger.info(f"  [{source.priority}] {source.name} ({source.id})")
        logger.info(f"      类型: {source.type}")
        logger.info(f"      URL: {source.url}")
        logger.info(f"      状态: {source.status}")
        logger.info(f"      最后更新: {source.last_updated}")
        logger.info("")

    # 更新所有源
    if args.update_all:
        logger.info("\n更新所有技能源...")
        logger.info("-" * 60)
        results = registry.update_all_sources()
        for source_id, success in results.items():
            status = "✓ 成功" if success else "✗ 失败"
            logger.info(f"  {source_id}: {status}")

    # 列出所有技能
    if args.list_skills:
        logger.info(f"\n已索引的技能总数: {registry.get_skill_count()}")
        logger.info("-" * 60)
        for skill_id, metadata in registry._skill_index.items():
            logger.info(f"  [{metadata.source_id}] {metadata.name} ({metadata.version})")
            logger.info(f"      ID: {skill_id}")
            logger.info(f"      描述: {metadata.description[:50]}...")
            logger.info(f"      标签: {', '.join(metadata.tags)}")
            logger.info("")

    # 搜索技能
    if args.search:
        logger.info(f"\n搜索技能: '{args.search}'")
        logger.info("-" * 60)
        results = registry.search_skills(args.search)
        if results:
            logger.info(f"找到 {len(results)} 个匹配的技能:")
            for metadata in results:
                logger.info(f"  [{metadata.source_id}] {metadata.name} ({metadata.version})")
                logger.info(f"      ID: {metadata.skill_id}")
                logger.info(f"      描述: {metadata.description[:80]}...")
                logger.info("")
        else:
            logger.info("  未找到匹配的技能")

    logger.info("\n" + "=" * 60)
    logger.info("初始化完成!")
    logger.info("=" * 60)

    return 0


if __name__ == '__main__':
    sys.exit(main())