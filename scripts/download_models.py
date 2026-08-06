"""
Cognitive-OS v2.0 模型下载脚本
下载架构设计确定的核心模型
"""

import os
from pathlib import Path
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# 配置
MODELS_DIR = Path("models")
MODELS_DIR.mkdir(exist_ok=True)

# 要下载的模型（根据架构设计）
MODELS = {
    "computation_layer": {
        "model_id": "Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4",
        "description": "计算层主模型 - Qwen2.5 7B INT4量化版本",
        "size": "~4GB"
    }
}

def download_model(model_key: str, model_info: dict):
    """下载单个模型"""
    print(f"\n{'='*60}")
    print(f"下载模型: {model_info['description']}")
    print(f"模型ID: {model_info['model_id']}")
    print(f"预计大小: {model_info['size']}")
    print(f"{'='*60}\n")

    model_id = model_info['model_id']
    save_path = MODELS_DIR / model_key

    try:
        # 下载tokenizer
        print("下载 Tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained(model_id)
        tokenizer.save_pretrained(save_path)
        print(f"✓ Tokenizer 下载完成")

        # 下载模型
        print("\n下载模型权重...")
        print("这可能需要几分钟，请耐心等待...")
        model = AutoModelForCausalLM.from_pretrained(
            model_id,
            torch_dtype=torch.float16,
            device_map="auto",
            trust_remote_code=True
        )
        model.save_pretrained(save_path)
        print(f"✓ 模型下载完成")

        # 验证
        print("\n验证模型...")
        model_loaded = AutoModelForCausalLM.from_pretrained(
            save_path,
            device_map="auto",
            trust_remote_code=True
        )
        print(f"✓ 模型验证成功")

        # 内存清理
        del model
        del model_loaded
        torch.cuda.empty_cache()

        return True

    except Exception as e:
        print(f"✗ 下载失败: {e}")
        return False

def main():
    """主函数"""
    print("="*60)
    print("Cognitive-OS v2.0 模型下载工具")
    print("="*60)
    print("\n本脚本将下载架构设计确定的核心模型：")
    print("- 计算层：Qwen2.5-7B-Instruct-GPTQ-Int4 (~4GB)")
    print("\n注意：")
    print("- 需要稳定的网络连接")
    print("- 确保有足够的磁盘空间（至少5GB）")
    print("- 模型将保存在 ./models/ 目录")

    # 检查GPU
    print("\n检查GPU...")
    if torch.cuda.is_available():
        gpu_name = torch.cuda.get_device_name(0)
        gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
        print(f"✓ GPU可用: {gpu_name} ({gpu_memory:.1f} GB)")
    else:
        print("⚠ GPU不可用，将下载到CPU（加载会很慢）")

    # 确认下载
    print("\n" + "="*60)
    response = input("是否继续下载？(y/n): ").strip().lower()
    if response != 'y':
        print("已取消下载")
        return

    # 下载模型
    success_count = 0
    for model_key, model_info in MODELS.items():
        if download_model(model_key, model_info):
            success_count += 1

    # 总结
    print("\n" + "="*60)
    print("下载完成！")
    print("="*60)
    print(f"成功下载: {success_count}/{len(MODELS)} 个模型")
    print(f"模型保存位置: {MODELS_DIR.absolute()}")

    if success_count == len(MODELS):
        print("\n✓ 所有模型下载成功！")
        print("\n下一步：")
        print("1. 测试模型加载: python -c \"from transformers import AutoModelForCausalLM; model = AutoModelForCausalLM.from_pretrained('models/computation_layer')\"")
        print("2. 运行系统: python conos_cli.py")
    else:
        print("\n⚠ 部分模型下载失败，请检查网络连接后重试")

if __name__ == "__main__":
    main()