#!/bin/bash
# Cognitive-OS v2.0 环境设置脚本
# 用于快速搭建开发环境

echo "=========================================="
echo "Cognitive-OS v2.0 环境设置"
echo "=========================================="
echo ""

# 检查Python版本
echo "检查Python版本..."
PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
echo "当前Python版本: $PYTHON_VERSION"

# 创建虚拟环境
echo ""
echo "创建虚拟环境..."
if [ ! -d ".venv" ]; then
    python -m venv .venv
    echo "✓ 虚拟环境创建成功"
else
    echo "✓ 虚拟环境已存在"
fi

# 激活虚拟环境
echo ""
echo "激活虚拟环境..."
source .venv/Scripts/activate 2>/dev/null || source .venv/bin/activate
echo "✓ 虚拟环境已激活"

# 升级pip
echo ""
echo "升级pip..."
pip install --upgrade pip
echo "✓ pip已升级"

# 安装依赖
echo ""
echo "安装核心依赖..."
echo "这可能需要几分钟，请耐心等待..."
pip install -r requirements.txt
echo "✓ 核心依赖安装完成"

# 安装开发依赖
echo ""
echo "安装开发依赖..."
pip install -r requirements-dev.txt
echo "✓ 开发依赖安装完成"

# 验证安装
echo ""
echo "验证关键包安装..."
python -c "import transformers; print(f'✓ transformers {transformers.__version__}')" || echo "✗ transformers 安装失败"
python -c "import torch; print(f'✓ torch {torch.__version__}')" || echo "✗ torch 安装失败"
python -c "import faiss; print(f'✓ faiss')" || echo "✗ faiss 安装失败"
python -c "import networkx; print(f'✓ networkx {networkx.__version__}')" || echo "✗ networkx 安装失败"
python -c "import langchain; print(f'✓ langchain {langchain.__version__}')" || echo "✗ langchain 安装失败"
python -c "import llama_index; print(f'✓ llama_index')" || echo "✗ llama_index 安装失败"

echo ""
echo "=========================================="
echo "环境设置完成！"
echo "=========================================="
echo ""
echo "下一步："
echo "1. 激活虚拟环境: source .venv/Scripts/activate (Windows) 或 source .venv/bin/activate (Linux/Mac)"
echo "2. 下载模型: python scripts/download_models.py"
echo "3. 运行测试: pytest tests/"
echo ""