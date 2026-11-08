#!/usr/bin/env python3
"""
OpenModel-Radar Tracker
Automates tracking and monitoring latest open-source AI models from top AI labs.
Fetches updates from HuggingFace API, detects new models, and updates local database.
"""

import argparse
import datetime
import json
import urllib.request
import urllib.error
import sys
from pathlib import Path
from typing import List, Dict, Any

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "models.json"
README_FILE = BASE_DIR / "README.md"

WATCHED_ORGS = [
    {"company": "Alibaba", "id": "qwen", "hf_author": "Qwen"},
    {"company": "DeepSeek", "id": "deepseek", "hf_author": "deepseek-ai"},
    {"company": "Meta", "id": "meta", "hf_author": "meta-llama"},
    {"company": "Microsoft", "id": "microsoft", "hf_author": "microsoft"},
    {"company": "Google", "id": "google", "hf_author": "google"},
    {"company": "Mistral AI", "id": "mistral", "hf_author": "mistralai"},
    {"company": "Zhipu AI", "id": "zhipu", "hf_author": "THUDM"},
]


def load_models() -> List[Dict[str, Any]]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_models(models: List[Dict[str, Any]]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(models, f, ensure_ascii=False, indent=2)


def check_hf_recent_models(author: str, limit: int = 5) -> List[Dict[str, Any]]:
    """Fetch recent models from HuggingFace API for an organization"""
    url = f"https://huggingface.co/api/models?author={author}&sort=lastModified&direction=-1&limit={limit}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "OpenModel-Radar-Bot/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data
    except Exception as e:
        print(f"⚠️ 抓取 {author} 出现网络提示: {e}", file=sys.stderr)
        return []


def cmd_check(args: argparse.Namespace) -> None:
    print("🔍 正在扫描各大 AI 公司最新开源仓库动态...")
    local_models = load_models()
    known_hf_ids = {m["downloads"]["huggingface"].replace("https://huggingface.co/", "") for m in local_models if "downloads" in m and "huggingface" in m["downloads"]}

    found_new = []
    for org in WATCHED_ORGS:
        print(f"👉 检查 [{org['company']}] (HF: {org['hf_author']})...")
        recent = check_hf_recent_models(org["hf_author"], limit=3)
        for item in recent:
            m_id = item.get("id", "")
            last_modified = item.get("lastModified", "")[:10]
            if m_id and m_id not in known_hf_ids:
                found_new.append({
                    "company": org["company"],
                    "hf_id": m_id,
                    "last_modified": last_modified,
                    "url": f"https://huggingface.co/{m_id}"
                })

    if found_new:
        print(f"\n🎉 发现 {len(found_new)} 个新发布的模型或量化分支！")
        for item in found_new:
            print(f"  - [{item['company']}] {item['hf_id']} (更新时间: {item['last_modified']}) -> {item['url']}")
    else:
        print("\n✅ 当前本地模型雷达库已覆盖各大厂商主流最新模型！")


def generate_markdown_catalog() -> str:
    models = load_models()
    now_str = datetime.date.today().isoformat()

    lines = [
        "# 📡 OpenModel-Radar: 全球顶尖 AI 模型开源雷达与本地运行全景指南",
        "",
        "> **实时追踪、精准配置、一键拉起**。收录全球顶尖 AI 实验室（阿里 Qwen、DeepSeek、Meta Llama、微软 Phi、谷歌 Gemma、Mistral、智谱 GLM 等）的最新开源模型、下载地址、显存门槛与开箱即用运行命令。",
        "",
        f"*最后更新时间: {now_str} | 已收录主流最新旗舰模型: {len(models)} 款*",
        "",
        "---",
        "",
        "## 🧭 硬件配置速查梯队 (根据你的显卡对号入座)",
        "",
        "| 显存档位 | 推荐 GPU 设备 | 可丝滑运行的最新旗舰开源模型 |",
        "| :--- | :--- | :--- |",
        "| **轻量级 (≤ 8GB)** | RTX 3060/4060 8G, 笔记本端侧 | `GLM-4-9B (INT4)`, `Gemma-2-9B (Q4)`, `Phi-4-mini` |",
        "| **主流级 (12GB ~ 16GB)** | RTX 3060 12G, RTX 4070 12G, RTX 4060Ti 16G, Mac 16G | `Phi-4 (14B Q4)`, `Llama-3.2-Vision (11B)`, `Codestral (22B Q4)`, `DeepSeek-R1 (14B)` |",
        "| **单卡旗舰 (24GB)** | RTX 3090 / RTX 4090 (24G), Mac 24G+ | **`Qwen3.8 (27B Q4)`**, **`Qwen3-Coder (30B Q4)`**, `DeepSeek-R1 (32B)`, `Gemma-2 (27B)` |",
        "| **双卡/算力平台 (32GB ~ 48GB)** | Kaggle 免费双 T4 (32G), 双卡 4090 (48G), Mac 64G+ | **`Qwen3.8-27B (FP8)`**, `Llama-3.3-70B (Q4_K_M)`, `DeepSeek-R1-Distill-70B` |",
        "| **企业级多卡集群 (80GB+)** | 4×A100, 8×H100/H20, Mac Studio 128G+ | `DeepSeek-R1 (满血 671B)`, `DeepSeek-V3.1 (671B)`, `Llama-3.1-405B` |",
        "",
        "---",
        "",
        "## 📦 厂商开源最新模型雷达全景表",
        "",
    ]

    for m in models:
        hw = m["hardware_requirements"]
        dl = m["downloads"]
        qr = m["quick_run"]
        arch = m["architecture"]

        lines.extend([
            f"### 🚀 {m['model_name']} ({m['company']})",
            f"- **发布时间**: `{m['release_date']}` | **定位**: `{m['category']}` | **状态**: `{m['status']}`",
            f"- **架构参数**: {arch['type']} · 参数量: `{arch['parameters']}` · 上下文: `{arch['context_window']}`",
            f"- **核心亮点**: {', '.join(arch['features'])}",
            f"- **硬件门槛**: 最小显存 `{hw['min_vram_gb']}GB` (量化版) / 推荐 `{hw['recommended_vram_gb']}GB`",
            f"- **适配 GPU**: {', '.join(hw['target_gpu'])}",
            f"- **下载地址**: [Hugging Face]({dl['huggingface']}) · [ModelScope 魔搭]({dl['modelscope']}) · [GGUF 量化库]({dl['gguf_repo']})",
            "- **快速拉起命令**:",
            f"  - **Ollama**: `{qr['ollama']}`",
            f"  - **vLLM**: `{qr['vllm']}`",
            "",
            "---",
            ""
        ])

    return "\n".join(lines)


def cmd_build(args: argparse.Namespace) -> None:
    content = generate_markdown_catalog()
    README_FILE.write_text(content, encoding="utf-8")
    print(f"✅ 已成功编译并更新全景模型雷达文档: {README_FILE}")


def main():
    parser = argparse.ArgumentParser(description="OpenModel-Radar Tracker CLI")
    subparsers = parser.add_subparsers(dest="subcommand", required=True)

    p_check = subparsers.add_parser("check", help="检查各大厂商是否有最新模型发布")
    p_check.set_defaults(func=cmd_check)

    p_build = subparsers.add_parser("build", help="根据 models.json 重新生成 README 文档")
    p_build.set_defaults(func=cmd_build)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
