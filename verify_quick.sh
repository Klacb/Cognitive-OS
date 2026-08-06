#!/bin/bash
# 快速验证脚本 - 验证所有代码审查修复

echo "========================================"
echo "Cognitive-OS 代码审查修复验证"
echo "========================================"
echo ""

# 检查Python环境
echo "检查Python环境..."
python --version

# 1. 检查eval()是否已移除
echo ""
echo "P0: 检查eval()安全漏洞修复..."
if grep -q "eval(" modules/skills/multi_source_registry.py; then
    echo "✗ 失败: 仍然存在eval()调用"
    exit 1
else
    echo "✓ 通过: eval()已移除"
fi

# 2. 检查类型注解
echo ""
echo "P1: 检查类型注解..."
if grep -q "from typing import" core/layer_coordinator.py; then
    echo "✓ 通过: 类型注解已添加"
else
    echo "✗ 失败: 缺少类型注解导入"
    exit 1
fi

# 3. 检查Pydantic使用
echo ""
echo "P1: 检查输入验证..."
if grep -q "from pydantic import" core/layer_coordinator.py; then
    echo "✓ 通过: Pydantic已添加"
else
    echo "✗ 失败: 缺少Pydantic导入"
    exit 1
fi

# 4. 检查线程安全
echo ""
echo "P1: 检查线程安全..."
if grep -q "_lock.*threading.RLock" core/layer_coordinator.py; then
    echo "✓ 通过: 线程锁已添加"
else
    echo "✗ 失败: 缺少线程锁"
    exit 1
fi

# 5. 检查依赖导入处理
echo ""
echo "P1: 检查依赖导入失败处理..."
if grep -q "COORDINATOR_AVAILABLE" layer_integration.py; then
    echo "✓ 通过: 依赖导入处理已添加"
else
    echo "✗ 失败: 缺少依赖导入处理"
    exit 1
fi

# 6. 检查pytest
echo ""
echo "P1: 检查pytest框架..."
if grep -q "import pytest" test_layer_integration.py; then
    echo "✓ 通过: pytest已导入"
else
    echo "✗ 失败: 缺少pytest导入"
    exit 1
fi

# 7. 检查文档
echo ""
echo "P2: 检查文档字符串..."
doc_count=$(grep -c "\"\"\"" core/layer_coordinator.py layer_integration.py | awk -F: '{sum+=$2} END {print sum}')
if [ "$doc_count" -gt 10 ]; then
    echo "✓ 通过: 文档字符串充足 ($doc_count 个)"
else
    echo "✗ 失败: 文档字符串不足"
    exit 1
fi

echo ""
echo "========================================"
echo "所有基础检查通过！"
echo "========================================"
echo ""
echo "下一步："
echo "1. 运行详细验证: python verify_fixes.py"
echo "2. 运行pytest测试: pytest test_layer_integration.py -v"
echo "3. 查看修复摘要: cat FIX_SUMMARY.md"