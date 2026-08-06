#!/bin/bash
# 加载Cognitive-OS知识层的6个技能包
# 根据架构设计文档和config/skill_sources.yaml配置

echo "=========================================="
echo "Cognitive-OS 技能包加载工具"
echo "=========================================="
echo ""

# 配置
CACHE_DIR="modules/skills/cache/github_cache"
mkdir -p "$CACHE_DIR"

# 技能源列表（根据config/skill_sources.yaml）
declare -A SKILLS=(
    ["superpowers"]="https://github.com/obra/superpowers"
    ["karpathy"]="https://github.com/multica-ai/andrej-karpathy-skills"
    ["mattpocock"]="https://github.com/mattpocock/skills"
    ["anthropics"]="https://github.com/anthropics/skills"
    ["gstack"]="https://github.com/garrytan/gstack"
    ["ecc"]="https://github.com/affaan-m/ecc"
)

echo "将加载以下技能包："
echo "1. Superpowers (obra) - 生产力提升"
echo "2. Karpathy Skills - AI/ML专家技能"
echo "3. Mattpocock Skills - TypeScript/Python工程实践"
echo "4. Anthropic Skills - Claude官方最佳实践"
echo "5. Gstack - 创业/投资/产品管理"
echo "6. ECC - 扩展认知能力"
echo ""

# 确认下载
read -p "是否继续加载？(y/n): " confirm
if [ "$confirm" != "y" ]; then
    echo "已取消"
    exit 0
fi

echo ""
echo "开始加载技能包..."
echo "=========================================="

# 克隆或更新每个技能包
success_count=0
fail_count=0

for skill_id in "${!SKILLS[@]}"; do
    repo_url="${SKILLS[$skill_id]}"
    target_dir="$CACHE_DIR/$skill_id"

    echo ""
    echo "加载: $skill_id"
    echo "来源: $repo_url"
    echo "---"

    if [ -d "$target_dir" ]; then
        # 已存在，更新
        echo "已存在，执行更新..."
        cd "$target_dir"
        git pull origin main 2>&1 | grep -E "(Already up to date|Updating|error)" || true
        cd - > /dev/null
        echo "✓ 已更新: $skill_id"
        ((success_count++))
    else
        # 克隆新仓库
        echo "克隆中..."
        if git clone --depth 1 "$repo_url" "$target_dir" 2>&1 | grep -q "Cloning"; then
            echo "✓ 已克隆: $skill_id"
            ((success_count++))
        else
            echo "✗ 克隆失败: $skill_id"
            ((fail_count++))
        fi
    fi
done

echo ""
echo "=========================================="
echo "加载完成！"
echo "=========================================="
echo ""
echo "统计："
echo "  成功: $success_count / ${#SKILLS[@]}"
echo "  失败: $fail_count / ${#SKILLS[@]}"
echo ""

if [ $fail_count -eq 0 ]; then
    echo "✓ 所有技能包加载成功！"
    echo ""
    echo "下一步："
    echo "1. 查看技能列表: ls modules/skills/cache/github_cache/"
    echo "2. 初始化技能索引: python scripts/init_multi_source_skills.py --update-all"
    echo "3. 搜索技能: python scripts/init_multi_source_skills.py --search '技能关键词'"
else
    echo "⚠ 部分技能包加载失败，请检查网络连接"
fi