# 📡 OpenModel-Radar: 全球顶尖 AI 模型开源雷达与本地运行全景指南

> **实时追踪、精准配置、一键拉起**。收录全球顶尖 AI 实验室（阿里 Qwen、DeepSeek、Meta Llama、微软 Phi、谷歌 Gemma、Mistral、智谱 GLM 等）的最新开源模型、下载地址、显存门槛与开箱即用运行命令。

*最后更新时间: 2026-12-02 | 已收录主流最新旗舰模型: 15 款*

---

## 🧭 硬件配置速查梯队 (根据你的显卡对号入座)

| 显存档位 | 推荐 GPU 设备 | 可运行的最新旗舰开源模型 |
| :--- | :--- | :--- |
| **轻量级 (≤ 8GB)** | RTX 3060/4060 8G, 笔记本端侧 | _暂无收录_ |
| **主流级 (12GB ~ 16GB)** | RTX 3060 12G, RTX 4070, RTX 4060Ti 16G, Mac 16G | `DeepSeek-R1 (满血 671B / 蒸馏系列)`, `Llama 3.2 Vision (11B / 90B)`, `Phi-4 (14B Reasoning)`, `Gemma 2 (27B / 9B / 2B)`, `GLM-4-9B-Chat / GLM-4V` |
| **单卡旗舰 (24GB)** | RTX 3090 / RTX 4090 (24G), Mac 24G+ | `Qwen3.8-27B`, `Qwen3-Coder-30B`, `Gemma 4 26B-A4B` |
| **双卡/算力平台 (32GB ~ 48GB)** | Kaggle 双 T4 (32G), 双卡 4090, Mac 64G+ | `DeepSeek-V3.1`, `Llama 3.3 70B Instruct`, `Mistral Large 2 (123B) & Codestral (22B)` |
| **企业级多卡集群 (80GB+)** | 4×A100, 8×H100/H20, 多节点 | `DeepSeek-V4.1-Flash-1017`, `GLM-5.3-Flash (320B-A18B)`, `Kimi K3.1 Pro (2.8T-A104B)`, `gpt-oss-120b (117B-A5.1B)` |

---

## 📦 厂商开源最新模型雷达全景表

### 🚀 Qwen3.8-27B (Alibaba (阿里通义))
- **发布时间**: `2026-08-14` | **定位**: `Reasoning & Agent Flagship` | **状态**: `Latest Open Release`
- **架构参数**: Dense · 参数量: `27B` · 上下文: `128K (原生) / 可扩展至 1M`
- **核心亮点**: 长链多步推理 (Thinking Mode), 多模态原生视觉理解, Agent 长程任务规划
- **硬件门槛**: 最小显存 `16GB` (量化版) / 推荐 `24GB`
- **适配 GPU**: RTX 4090 24G, 双卡 RTX 3060/4060 (16G+), Mac M2/M3/M4 (32GB+ 统一内存), Kaggle 双 T4 (32GB)
- **下载地址**: [Hugging Face](https://huggingface.co/Qwen/Qwen3.8-27B) · [ModelScope 魔搭](https://modelscope.cn/models/qwen/Qwen3.8-27B) · [GGUF 量化库](https://huggingface.co/unsloth/Qwen3.8-27B-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run qwen3.8:27b`
  - **vLLM**: `vllm serve Qwen/Qwen3.8-27B --tensor-parallel-size 1 --gpu-memory-utilization 0.95`

---

### 🚀 Qwen3-Coder-30B (Alibaba (阿里通义))
- **发布时间**: `2025-07-22` | **定位**: `Coding & Agent` | **状态**: `Active Stable`
- **架构参数**: Sparse MoE · 参数量: `30B 总参数 / 3.3B 激活` · 上下文: `128K`
- **核心亮点**: 代码智能体 (Agentic Coding), 跨文件代码重构, 高吞吐 MoE 架构
- **硬件门槛**: 最小显存 `18GB` (量化版) / 推荐 `24GB`
- **适配 GPU**: RTX 3090/4090 24G, Kaggle 2×T4 (32G), Mac M系列 (24GB+)
- **下载地址**: [Hugging Face](https://huggingface.co/Qwen/Qwen3-Coder-30B) · [ModelScope 魔搭](https://modelscope.cn/models/qwen/Qwen3-Coder-30B) · [GGUF 量化库](https://huggingface.co/unsloth/Qwen3-Coder-30B-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run qwen3-coder:30b`
  - **vLLM**: `vllm serve Qwen/Qwen3-Coder-30B --gpu-memory-utilization 0.9`

---

### 🚀 DeepSeek-R1 (满血 671B / 蒸馏系列) (DeepSeek (深度求索))
- **发布时间**: `2025-01-22` | **定位**: `Reasoning & Math` | **状态**: `Global Phenomenon`
- **架构参数**: MoE (满血) / Dense (蒸馏端侧版 1.5B/7B/8B/14B/32B/70B) · 参数量: `671B (37B 激活) 或 蒸馏版 7B~70B` · 上下文: `128K`
- **核心亮点**: 强化学习冷启动慢思考, 自反思自验证 Chain-of-Thought, 开源权重与完整训练报告
- **硬件门槛**: 最小显存 `6GB` (量化版) / 推荐 `24GB`
- **适配 GPU**: 7B版: RTX 3060/4060 (8G+), 14B/32B版: RTX 4090 (24G), 70B版: 双卡 4090 或 Mac 64G+, 满血671B: 8×H100 或 量化多机
- **下载地址**: [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-R1) · [ModelScope 魔搭](https://modelscope.cn/models/deepseek-ai/DeepSeek-R1) · [GGUF 量化库](https://huggingface.co/unsloth/DeepSeek-R1-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run deepseek-r1:14b`
  - **vLLM**: `vllm serve deepseek-ai/DeepSeek-R1-Distill-Qwen-32B --tensor-parallel-size 1`

---

### 🚀 DeepSeek-V3.1 (DeepSeek (深度求索))
- **发布时间**: `2025-05-18` | **定位**: `General & Agent` | **状态**: `Active Flagship`
- **架构参数**: Sparse MoE (MLA 多头潜在注意力 + DeepSeekMoE) · 参数量: `671B (37B 激活)` · 上下文: `128K`
- **核心亮点**: 双模态思考模式切换 (Thinking/Non-Thinking), 强工具调用 (Tool Calling), 高性价比推理
- **硬件门槛**: 最小显存 `24GB` (量化版) / 推荐 `80GB`
- **适配 GPU**: 企业/私有化: 4×H20 / 4×A100 (80G), 个人推荐使用官方 API 或轻量蒸馏版
- **下载地址**: [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V3) · [ModelScope 魔搭](https://modelscope.cn/models/deepseek-ai/DeepSeek-V3) · [GGUF 量化库](https://huggingface.co/unsloth/DeepSeek-V3-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run deepseek-v3`
  - **vLLM**: `vllm serve deepseek-ai/DeepSeek-V3 --tensor-parallel-size 8`

---

### 🚀 Llama 3.3 70B Instruct (Meta (开源旗舰))
- **发布时间**: `2024-12-06` | **定位**: `General Foundation` | **状态**: `Industry Standard`
- **架构参数**: Dense · 参数量: `70B` · 上下文: `128K`
- **核心亮点**: 能力比肩 Llama 3.1 405B 的极致效率版, 多语言知识与高精度指令遵循, 社区生态最庞大
- **硬件门槛**: 最小显存 `38GB` (量化版) / 推荐 `48GB`
- **适配 GPU**: 双卡 RTX 3090/4090 (24G×2), Mac M2/M3/M4 Max/Studio (64GB+), 单卡 A6000 48G
- **下载地址**: [Hugging Face](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) · [ModelScope 魔搭](https://modelscope.cn/models/LLM-Research/Llama-3.3-70B-Instruct) · [GGUF 量化库](https://huggingface.co/bartowski/Llama-3.3-70B-Instruct-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run llama3.3:70b`
  - **vLLM**: `vllm serve meta-llama/Llama-3.3-70B-Instruct --tensor-parallel-size 2`

---

### 🚀 Llama 3.2 Vision (11B / 90B) (Meta (开源旗舰))
- **发布时间**: `2024-09-25` | **定位**: `Multimodal Vision` | **状态**: `Active Multimodal`
- **架构参数**: Dense Multimodal · 参数量: `11B / 90B` · 上下文: `128K`
- **核心亮点**: 高分辨率图像与图表理解, 端侧与消费级可跑的多模态视觉, 开箱即用 OCR 与文档解析
- **硬件门槛**: 最小显存 `8GB` (量化版) / 推荐 `16GB`
- **适配 GPU**: 11B版: RTX 3060 12G / RTX 4070 / Mac 16G+, 90B版: 4×4090 或 A100
- **下载地址**: [Hugging Face](https://huggingface.co/meta-llama/Llama-3.2-11B-Vision-Instruct) · [ModelScope 魔搭](https://modelscope.cn/models/LLM-Research/Llama-3.2-11B-Vision-Instruct) · [GGUF 量化库](https://huggingface.co/unsloth/Llama-3.2-11B-Vision-Instruct-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run llama3.2-vision:11b`
  - **vLLM**: `vllm serve meta-llama/Llama-3.2-11B-Vision-Instruct`

---

### 🚀 Phi-4 (14B Reasoning) (Microsoft (微软))
- **发布时间**: `2024-12-12` | **定位**: `Small Language Model (SLM) & Reasoning` | **状态**: `Active Top SLM`
- **架构参数**: Dense · 参数量: `14B` · 上下文: `16K / 32K`
- **核心亮点**: 小参数越级表现（数学与逻辑推理极强）, 高质量合成数据与教科书数据训练, 极佳的单卡端侧部署效率
- **硬件门槛**: 最小显存 `9GB` (量化版) / 推荐 `16GB`
- **适配 GPU**: RTX 3060 12G, RTX 4060Ti 16G, RTX 4080/4090, Mac M系列 (16GB+)
- **下载地址**: [Hugging Face](https://huggingface.co/microsoft/phi-4) · [ModelScope 魔搭](https://modelscope.cn/models/LLM-Research/phi-4) · [GGUF 量化库](https://huggingface.co/unsloth/phi-4-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run phi4:14b`
  - **vLLM**: `vllm serve microsoft/phi-4 --trust-remote-code`

---

### 🚀 Gemma 2 (27B / 9B / 2B) (Google (谷歌))
- **发布时间**: `2024-06-27` | **定位**: `General Foundation` | **状态**: `Active Stable`
- **架构参数**: Dense (Sliding Window Attention + Logit Soft-Capping) · 参数量: `27B / 9B / 2B` · 上下文: `8K`
- **核心亮点**: 同参数级别极佳的学术评测分数, 知识密度高，蒸馏效果卓越, 2B/9B 版极易在笔记本与移动端部署
- **硬件门槛**: 最小显存 `6GB` (量化版) / 推荐 `20GB`
- **适配 GPU**: 9B: RTX 3060 12G, 27B: RTX 4090 24G 或 双 T4 (32G), Mac M系列 (24GB+)
- **下载地址**: [Hugging Face](https://huggingface.co/google/gemma-2-27b-it) · [ModelScope 魔搭](https://modelscope.cn/models/LLM-Research/gemma-2-27b-it) · [GGUF 量化库](https://huggingface.co/bartowski/gemma-2-27b-it-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run gemma2:27b`
  - **vLLM**: `vllm serve google/gemma-2-27b-it`

---

### 🚀 Mistral Large 2 (123B) & Codestral (22B) (Mistral AI)
- **发布时间**: `2024-07-24` | **定位**: `Coding & Enterprise` | **状态**: `Active Frontier`
- **架构参数**: Dense · 参数量: `123B (Large 2) / 22B (Codestral)` · 上下文: `128K (Large 2) / 256K (Codestral)`
- **核心亮点**: 80+ 编程语言原生支持, 卓越的代码生成、FIM (Fill-in-the-Middle) 与推理, 极佳的多语言翻译
- **硬件门槛**: 最小显存 `14GB` (量化版) / 推荐 `64GB`
- **适配 GPU**: Codestral: RTX 4070Ti/4080/4090, Large 2: 2×A6000 48G 或 Mac Studio 128G+
- **下载地址**: [Hugging Face](https://huggingface.co/mistralai/Mistral-Large-Instruct-2407) · [ModelScope 魔搭](https://modelscope.cn/models/LLM-Research/Mistral-Large-Instruct-2407) · [GGUF 量化库](https://huggingface.co/bartowski/Codestral-22B-v0.1-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run codestral:22b`
  - **vLLM**: `vllm serve mistralai/Codestral-22B-v0.1`

---

### 🚀 GLM-4-9B-Chat / GLM-4V (Zhipu AI (智谱清言))
- **发布时间**: `2024-06-05` | **定位**: `Bilingual & Function Calling` | **状态**: `Active Community Choice`
- **架构参数**: Dense · 参数量: `9B` · 上下文: `128K (Chat) / 1M (GLM-4-9B-Chat-1M)`
- **核心亮点**: 极佳的中文语义理解, 原生多模态视觉 (GLM-4V-9B), 支持多轮函数调用 (Function Call) 与网页浏览
- **硬件门槛**: 最小显存 `6GB` (量化版) / 推荐 `12GB`
- **适配 GPU**: RTX 3060 12G, RTX 4060 8G, Mac M系列 (16G+), 端侧工控机
- **下载地址**: [Hugging Face](https://huggingface.co/THUDM/glm-4-9b-chat) · [ModelScope 魔搭](https://modelscope.cn/models/ZhipuAI/glm-4-9b-chat) · [GGUF 量化库](https://huggingface.co/THUDM/glm-4-9b-chat-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run glm4:9b`
  - **vLLM**: `vllm serve THUDM/glm-4-9b-chat --trust-remote-code`

---

### 🚀 DeepSeek-V4.1-Flash-1017 (DeepSeek (深度求索))
- **发布时间**: `2026-10-17` | **定位**: `Reasoning & Agent` | **状态**: `Latest Open Release`
- **架构参数**: Sparse MoE (multimodal + Engram memory) · 参数量: `552B (8B~16B 激活)` · 上下文: `1M`
- **核心亮点**: 原生图文输入, 强化推理/代码/Agent, 更短输出, MIT 权重
- **硬件门槛**: 最小显存 `64GB` (量化版) / 推荐 `192GB`
- **适配 GPU**: 4×H100/H20 (80G), Mac Studio 512G+ (量化)
- **下载地址**: [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [ModelScope 魔搭](https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [GGUF 量化库]()
- **快速拉起命令**:
  - **Ollama**: `(未发布官方 Ollama tag)`
  - **vLLM**: `vllm serve deepseek-ai/DeepSeek-V4.1-Flash-1017 --tensor-parallel-size 4`

---

### 🚀 GLM-5.3-Flash (320B-A18B) (Z.ai (智谱))
- **发布时间**: `2026-08-01` | **定位**: `Multimodal & Coding` | **状态**: `Active Flagship`
- **架构参数**: Sparse + Linear Attention MoE · 参数量: `320B / 18B 激活` · 上下文: `1M`
- **核心亮点**: GLM-5 系列首个原生多模态, MIT 许可, 稀疏+线性注意力降本, 编码旗舰衍生
- **硬件门槛**: 最小显存 `80GB` (量化版) / 推荐 `128GB`
- **适配 GPU**: Mac Studio 128G+ (量化), 多卡 A100/H20
- **下载地址**: [Hugging Face](https://huggingface.co/zai-org/GLM-5.3-Flash) · [ModelScope 魔搭](https://modelscope.cn/models/ZhipuAI/GLM-5.3-Flash) · [GGUF 量化库]()
- **快速拉起命令**:
  - **Ollama**: `(cloud tag only)`
  - **vLLM**: `vllm serve zai-org/GLM-5.3-Flash --tensor-parallel-size 4`

---

### 🚀 Kimi K3.1 Pro (2.8T-A104B) (Moonshot AI (月之暗面))
- **发布时间**: `2026-11-04` | **定位**: `Agent Flagship` | **状态**: `Latest Open Release`
- **架构参数**: Sparse MoE (MXFP4 QAT) · 参数量: `2.8T / 104B 激活` · 上下文: `1M`
- **核心亮点**: 多模态 (图像输入), 超长程 Agent, MXFP4 量化感知训练, 约 1.4TB 权重
- **硬件门槛**: 最小显存 `640GB` (量化版) / 推荐 `1280GB`
- **适配 GPU**: 多节点 H100/H200 集群
- **下载地址**: [Hugging Face](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · [ModelScope 魔搭]() · [GGUF 量化库]()
- **快速拉起命令**:
  - **Ollama**: `(需多节点，未提供 Ollama tag)`
  - **vLLM**: `vllm serve moonshotai/Kimi-K3.1-Pro --tensor-parallel-size 16`

---

### 🚀 Gemma 4 26B-A4B (Google (谷歌 DeepMind))
- **发布时间**: `2026-03-01` | **定位**: `General & Multimodal` | **状态**: `Active Stable`
- **架构参数**: Sparse MoE · 参数量: `26B / 3.8B 激活` · 上下文: `256K`
- **核心亮点**: 文本+图像输入, Apache 2.0, 端侧友好, 另有 E2B/E4B/12B/31B 尺寸
- **硬件门槛**: 最小显存 `16GB` (量化版) / 推荐 `24GB`
- **适配 GPU**: RTX 4060Ti 16G, RTX 4090 24G, Mac M系列 24G+
- **下载地址**: [Hugging Face](https://huggingface.co/google/gemma-4-26b-it) · [ModelScope 魔搭](https://modelscope.cn/models/google/gemma-4-26b-it) · [GGUF 量化库](https://huggingface.co/unsloth/gemma-4-26b-GGUF)
- **快速拉起命令**:
  - **Ollama**: `ollama run gemma4:26b`
  - **vLLM**: `vllm serve google/gemma-4-26b-it`

---

### 🚀 gpt-oss-120b (117B-A5.1B) (OpenAI)
- **发布时间**: `2025-08-05` | **定位**: `Reasoning & Coding` | **状态**: `Active Stable`
- **架构参数**: Sparse MoE (MXFP4) · 参数量: `117B / 5.1B 激活` · 上下文: `128K`
- **核心亮点**: Apache 2.0, 单卡 80GB 可跑, 工具调用, 20b 版 16GB 可跑
- **硬件门槛**: 最小显存 `64GB` (量化版) / 推荐 `80GB`
- **适配 GPU**: H100/MI300X 80G, RTX 4090 24G (20b 版), Mac 32G+ (20b 版)
- **下载地址**: [Hugging Face](https://huggingface.co/openai/gpt-oss-120b) · [ModelScope 魔搭](https://modelscope.cn/models/openai/gpt-oss-120b) · [GGUF 量化库]()
- **快速拉起命令**:
  - **Ollama**: `ollama run gpt-oss:120b`
  - **vLLM**: `vllm serve openai/gpt-oss-120b`

---
