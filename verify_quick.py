#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速验证脚本 - 验证所有代码审查修复的基础检查
适用于Windows系统
"""

import sys
import io
from pathlib import Path

# 设置标准输出为UTF-8编码（解决Windows GBK编码问题）
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


def check_file_exists(filepath: str, description: str) -> bool:
    """检查文件是否存在"""
    if Path(filepath).exists():
        print(f"  [PASS] {description}")
        return True
    else:
        print(f"  [FAIL] {description} - 文件不存在")
        return False


def check_content_exists(filepath: str, pattern: str, description: str) -> bool:
    """检查文件中是否包含指定内容"""
    try:
        content = Path(filepath).read_text(encoding='utf-8')
        if pattern in content:
            print(f"  [PASS] {description}")
            return True
        else:
            print(f"  [FAIL] {description} - 未找到模式")
            return False
    except Exception as e:
        print(f"  [FAIL] {description} - 错误: {e}")
        return False


def check_content_not_exists(filepath: str, pattern: str, description: str) -> bool:
    """检查文件中是否不包含指定内容（排除注释和字符串）"""
    try:
        content = Path(filepath).read_text(encoding='utf-8')
        lines = content.split('\n')

        # 检查每一行，排除注释
        for i, line in enumerate(lines, 1):
            # 移除行内注释
            code_part = line.split('#')[0] if '#' in line else line
            code_part = code_part.strip()

            # 跳过空行和纯注释行
            if not code_part or code_part.startswith('#'):
                continue

            # 检查是否包含模式（但排除ast.literal_eval）
            if pattern in code_part and 'ast.literal_eval' not in code_part:
                print(f"  [FAIL] {description} - 第{i}行仍包含: {pattern}")
                return False

        print(f"  [PASS] {description}")
        return True
    except Exception as e:
        print(f"  [FAIL] {description} - 错误: {e}")
        return False


def main():
    """运行所有检查"""
    print("="*60)
    print("Cognitive-OS 代码审查修复快速验证")
    print("="*60)
    print()

    all_passed = True

    # P0: eval()安全漏洞修复
    print("P0: 检查eval()安全漏洞修复...")
    all_passed &= check_content_not_exists(
        "modules/skills/multi_source_registry.py",
        "eval(",
        "eval()已移除"
    )
    all_passed &= check_content_exists(
        "modules/skills/multi_source_registry.py",
        "import json",
        "json模块已导入"
    )
    all_passed &= check_content_exists(
        "modules/skills/multi_source_registry.py",
        "import ast",
        "ast模块已导入"
    )
    print()

    # P1: 类型注解
    print("P1: 检查类型注解...")
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "from typing import",
        "typing模块已导入"
    )
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "-> None:",
        "返回类型注解已添加"
    )
    print()

    # P1: 输入验证
    print("P1: 检查输入验证...")
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "from pydantic import",
        "Pydantic已导入"
    )
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "class LayerMessage(BaseModel):",
        "LayerMessage继承BaseModel"
    )
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "@validator",
        "验证器已添加"
    )
    print()

    # P1: 线程安全
    print("P1: 检查线程安全...")
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "import threading",
        "threading模块已导入"
    )
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "threading.RLock()",
        "RLock已创建"
    )
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "with self._lock:",
        "锁已使用"
    )
    print()

    # P1: 依赖导入失败处理
    print("P1: 检查依赖导入失败处理...")
    all_passed &= check_content_exists(
        "layer_integration.py",
        "try:",
        "try/except已添加"
    )
    all_passed &= check_content_exists(
        "layer_integration.py",
        "COORDINATOR_AVAILABLE",
        "可用性标志已添加"
    )
    all_passed &= check_content_exists(
        "layer_integration.py",
        "LLM_AVAILABLE",
        "LLM可用性标志已添加"
    )
    print()

    # P1: pytest框架
    print("P1: 检查pytest框架...")
    all_passed &= check_content_exists(
        "test_layer_integration.py",
        "import pytest",
        "pytest已导入"
    )
    all_passed &= check_content_exists(
        "test_layer_integration.py",
        "@pytest.fixture",
        "fixture已添加"
    )
    all_passed &= check_content_exists(
        "test_layer_integration.py",
        "@pytest.mark.asyncio",
        "asyncio标记已添加"
    )
    all_passed &= check_content_exists(
        "test_layer_integration.py",
        "class Test",
        "测试类已添加"
    )
    print()

    # P2: 文档字符串
    print("P2: 检查文档字符串...")
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "Args:",
        "Args文档已添加"
    )
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "Returns:",
        "Returns文档已添加"
    )
    print()

    # P2: 消息队列处理
    print("P2: 检查消息队列处理...")
    all_passed &= check_content_exists(
        "core/layer_coordinator.py",
        "_message_queue",
        "消息队列已重命名为私有属性"
    )
    print()

    # 文件存在性检查
    print("检查文件完整性...")
    all_passed &= check_file_exists(
        "modules/skills/multi_source_registry.py",
        "multi_source_registry.py存在"
    )
    all_passed &= check_file_exists(
        "core/layer_coordinator.py",
        "layer_coordinator.py存在"
    )
    all_passed &= check_file_exists(
        "layer_integration.py",
        "layer_integration.py存在"
    )
    all_passed &= check_file_exists(
        "test_layer_integration.py",
        "test_layer_integration.py存在"
    )
    all_passed &= check_file_exists(
        "verify_fixes.py",
        "verify_fixes.py存在"
    )
    all_passed &= check_file_exists(
        "FIX_SUMMARY.md",
        "FIX_SUMMARY.md存在"
    )
    print()

    # 结果汇总
    print("="*60)
    if all_passed:
        print("[SUCCESS] 所有基础检查通过！")
        print("="*60)
        print()
        print("下一步：")
        print("1. 运行详细验证: python verify_fixes.py")
        print("2. 运行pytest测试: pytest test_layer_integration.py -v")
        print("3. 查看修复摘要: type FIX_SUMMARY.md")
        return 0
    else:
        print("[ERROR] 部分检查失败，请查看详细信息")
        print("="*60)
        return 1


if __name__ == "__main__":
    sys.exit(main())