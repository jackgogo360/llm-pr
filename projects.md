# 大模型与 Agent 开源项目 PR 机会清单（共 180 个，Star > 1000）

> 数据采集时间：`2026-12-22`（通过 GitHub GraphQL API 实时核验，全部活跃收录项目均满足 **Star > 1,000** 且未归档；已按巡检策略划分为 **高优 30 个** 与 **中低优 150 个**，结构化数据见 [projects.json](projects.json) / [projects.csv](projects.csv)）

## 一、统计概览

- **收录活跃项目总数**：`180` 个（高优：`30` 个｜中低优：`150` 个；最低 Star：`1,020`，最高 Star：`396,376`）
- **涵盖方向**：
  - **推理引擎与分布式服务**：65 个
  - **GPU 算子与底层系统**：19 个
  - **训练/RL后训练与评测**：21 个
  - **AI 编程 Agent 与 CLI**：14 个
  - **Agent 框架与平台**：33 个
  - **RAG/记忆/MCP与网关**：28 个
- **主要语言分布**：`Python` (100)、`TypeScript` (25)、`Go` (20)、`C++` (15)、`Rust` (10)、`Cuda` (5)、`MLIR` (1)、`Java` (1)、`Svelte` (1)、`Mojo` (1)、`C` (1)
- **PR 切入难度分级**：
  - **A (活跃/流程规范)**：87 个
  - **B (中等/需挑Issue)**：47 个
  - **C (Issues关闭/源码PR)**：1 个
  - **C (较安静/门槛较高)**：15 个
  - **S (极易切入/标签丰富)**：30 个

### 1.1 仓库巡检优先级分级（高优 30 个 vs 中低优 150 个）

- **第一类：高优仓库（`priority_tier = "high"`，共 30 个活跃仓库）**
  - **推理与服务**：[vllm-project/vllm](https://github.com/vllm-project/vllm)、[sgl-project/sglang](https://github.com/sgl-project/sglang)、[NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)、[vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend)、[ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)、[InternLM/lmdeploy](https://github.com/InternLM/lmdeploy)、[vllm-project/vllm-omni](https://github.com/vllm-project/vllm-omni)、[kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake)、[ai-dynamo/dynamo](https://github.com/ai-dynamo/dynamo) (Nvidia Dynamo)、[ray-project/ray](https://github.com/ray-project/ray) (Ray Serve)、[kvcache-ai/ktransformers](https://github.com/kvcache-ai/ktransformers)、[LMCache/LMCache](https://github.com/LMCache/LMCache)、[vllm-project/aibrix](https://github.com/vllm-project/aibrix)、[deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer)（注：Issues 已关闭，巡检时侧重最新源码提交缺陷排查）
  - **算子与编译器**：[tile-ai/tilelang](https://github.com/tile-ai/tilelang)、[triton-lang/triton](https://github.com/triton-lang/triton)、[deepseek-ai/DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)、[flashinfer-ai/flashinfer](https://github.com/flashinfer-ai/flashinfer)、[deepseek-ai/DeepEP](https://github.com/deepseek-ai/DeepEP)、[deepseek-ai/FlashMLA](https://github.com/deepseek-ai/FlashMLA)、[Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention)、[NVIDIA/cutlass](https://github.com/NVIDIA/cutlass)、[flagos-ai/FlagGems](https://github.com/flagos-ai/FlagGems)、[safetensors/safetensors](https://github.com/safetensors/safetensors)
  - **分布式训练与 RL**：[pytorch/pytorch](https://github.com/pytorch/pytorch)（涵盖 PyTorch 与 `torch.distributed/DDP`）、[verl-project/verl](https://github.com/verl-project/verl)、[deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed)、[NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM)、[hpcaitech/ColossalAI](https://github.com/hpcaitech/ColossalAI)、[OpenRLHF/OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)
- **第二类：中低优仓库（`priority_tier = "medium_low"`，共 150 个）**：除上述 30 个高优仓库之外的其余全部收录仓库。

## 二、用户重点关注 & 优先推荐切入榜（S 级高机会项目）

以下项目具备 **明确的 `good first issue` / `help wanted` 标签** 或 **属于重点指定的大模型推理/基础设施方向**，建议优先扫描 Issue：

| # | 项目 | 所属方向/组织 | Stars | 语言 | Open Issues | Open PRs | GFI / HW | 最近更新 | 切入建议 |
|---:|---|---|---:|---|---:|---:|---:|---|---|
| 1 | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) | DeepSeek | 28,127 | Python | 已关闭 | 306 | 0 / 0 | 2026-12-16 | ★用户点名｜DeepSeek 大规模高性能推理框架（注：官方已关闭 Issues，适合提 PR/研究源码） |
| 2 | [kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake) | Moonshot / Kimi | 7,303 | C++ | 505 | 880 | 1 / 2 | 2026-12-17 | ★用户点名｜Kimi 底层 PD 分离与以 KV Cache 为中心的推理平台（Transfer Engine / Store） |
| 3 | [llm-d/llm-d](https://github.com/llm-d/llm-d) | llm-d (Red Hat/Google/IBM等) | 5,493 | Python | 122 | 118 | 0 / 11 | 2026-12-18 | ★用户点名｜K8s 分布式现代加速器推理编排框架，HW(11)，云原生方向热门 |
| 4 | [vllm-project/aibrix](https://github.com/vllm-project/aibrix) | vLLM / 字节参与 | 5,262 | Go | 386 | 71 | 6 / 17 | 2026-12-18 | ★用户点名｜K8s GenAI 推理控制面（路由/扩缩容/KV 管理），Go 为主，GFI/HW 多 |
| 5 | [sgl-project/sglang](https://github.com/sgl-project/sglang) | SGLang | 39,956 | Python | 1199 | 7888 | 46 / 14 | 2026-12-18 | ★含 HiCache｜高性能推理引擎（内置分层 KV Cache 系统 HiCache），GFI(46)/HW(14) |
| 6 | [LMCache/LMCache](https://github.com/LMCache/LMCache) | LMCache | 12,656 | Python | 328 | 814 | 5 / 16 | 2026-12-18 | ★KV Cache 核心层｜跨请求 KV 缓存共享与多级卸载，与 vLLM/SGLang 集成 PR 多 |
| 7 | [vllm-project/vllm-omni](https://github.com/vllm-project/vllm-omni) | vLLM | 8,364 | Python | 907 | 1435 | 67 / 138 | 2026-12-18 | vLLM 全模态推理框架，GFI(67)/HW(138) 极其丰富，新手友好度极高 |
| 8 | [vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend) | vLLM / 华为昇腾 | 3,452 | Python | 2268 | 3437 | 0 / 73 | 2026-12-18 | vLLM 华为昇腾 NPU 插件，HW(73) 丰富，硬件适配与算子集成 PR 多 |
| 9 | [vllm-project/vllm](https://github.com/vllm-project/vllm) | vLLM | 99,048 | Python | 3389 | 9523 | 14 / 22 | 2026-12-18 | ★旗舰推理引擎｜新模型适配、量化、硬件后端与 Bug 修复 PR 极多 |
| 10 | [modular/modular](https://github.com/modular/modular) | Modular | 30,308 | Mojo | 1054 | 213 | 28 / 35 | 2026-12-18 | Modular MAX / Mojo 高性能 AI 推理引擎与底层内核 |
| 11 | [exo-explore/exo](https://github.com/exo-explore/exo) | EXO Labs | 48,893 | Python | 218 | 278 | 3 / 1 | 2026-11-06 | 多设备分布式本地大模型推理引擎，近期外部PR极活跃 |
| 12 | [huggingface/candle](https://github.com/huggingface/candle) | Hugging Face | 21,580 | Rust | 561 | 569 | 0 / 5 | 2026-12-17 | Hugging Face 极简 Rust 机器学习与 LLM 推理框架 |
| 13 | [kserve/kserve](https://github.com/kserve/kserve) | CNCF / KServe | 6,340 | Go | 141 | 261 | 7 / 5 | 2026-12-18 | Kubernetes 标准化分布式 AI 推理服务平台（Go/Python） |
| 14 | [volcano-sh/volcano](https://github.com/volcano-sh/volcano) | CNCF / Volcano | 6,174 | Go | 604 | 492 | 15 / 28 | 2026-12-21 | CNCF 云原生高性能 AI 批处理与推理队列调度系统（Go） |
| 15 | [katanemo/plano](https://github.com/katanemo/plano) | Katanemo | 7,151 | Rust | 113 | 51 | 3 / 9 | 2026-12-13 | AI 原生智能路由与代理数据面（Rust） |
| 16 | [containers/ramalama](https://github.com/containers/ramalama) | Containers / Red Hat | 3,143 | Python | 78 | 47 | 7 / 0 | 2026-12-21 | 容器化本地 AI 模型推理与服务工具 |
| 17 | [vllm-project/production-stack](https://github.com/vllm-project/production-stack) | vLLM | 2,765 | Python | 133 | 210 | 3 / 3 | 2026-11-07 | vLLM 官方 K8s 原生集群部署与路由参考架构 |
| 18 | [higress-group/higress](https://github.com/higress-group/higress) | 阿里巴巴 Higress | 9,989 | Go | 1172 | 374 | 31 / 91 | 2026-12-10 | ★PR宝库｜阿里开源云原生 AI 网关与 MCP 代理（Go），GFI(31)/HW(91) |
| 19 | [verl-project/verl-omni](https://github.com/verl-project/verl-omni) | 字节跳动 / verl | 1,804 | Python | 111 | 81 | 5 / 21 | 2026-12-18 | 多模态/Diffusion RL 训练框架，GFI(5)/HW(21) 贡献机会多 |
| 20 | [verl-project/verl](https://github.com/verl-project/verl) | 字节跳动 / verl | 24,619 | Python | 720 | 1040 | 2 / 4 | 2026-12-17 | 字节跳动发起的 HybridFlow LLM RL 后训练核心框架（GRPO/PPO） |
| 21 | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 字节跳动 | 86,585 | Python | 628 | 440 | 0 / 9 | 2026-12-18 | 字节开源长程 SuperAgent Harness（研究/编码/创作），HW(9)，热度极高 |
| 22 | [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) | 阿里巴巴 | 37,693 | Python | 438 | 477 | 0 / 16 | 2026-12-17 | 阿里通义实验室多智能体开发框架，HW(16)，PR 机会较多 |
| 23 | [ai-dynamo/dynamo](https://github.com/ai-dynamo/dynamo) | NVIDIA | 8,730 | Rust | 1047 | 1126 | 8 / 1 | 2026-12-18 | 数据中心级分布式推理服务框架（Rust/Python），GFI(8) |
| 24 | [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | EleutherAI | 14,693 | Python | 705 | 833 | 15 / 14 | 2026-12-16 | 大模型评测标准库，GFI(15)/HW(14)，新增评测任务与 Backend 易合入 |
| 25 | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | OpenHands | 95,784 | TypeScript | 741 | 712 | 20 / 0 | 2026-12-18 | 头部开源软件工程自治 Agent，GFI(20)，贡献指引完善 |
| 26 | [CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio) | Cherry Studio | 54,517 | TypeScript | 2392 | 1629 | 0 / 44 | 2026-12-18 | 国内极高人气跨平台桌面端 AI 客户端，HW(44) |
| 27 | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | llama.cpp | 139,615 | C++ | 848 | 2349 | 14 / 25 | 2026-12-18 | 端侧与 C/C++ LLM 推理基石，GFI(14)/HW(25)，新模型/量化/Server PR 极活跃 |
| 28 | [langgenius/dify](https://github.com/langgenius/dify) | Dify | 163,249 | Python | 715 | 919 | 11 / 0 | 2026-12-18 | 领先开源 LLMOps / 可视化 Agent 与 Workflow 平台，GFI(11) |
| 29 | [maximhq/bifrost](https://github.com/maximhq/bifrost) | Maxim | 10,510 | Go | 735 | 1092 | 14 / 0 | 2026-12-18 | 超低延迟 Go 语言开源 AI 网关，GFI(14) |
| 30 | [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | Portkey | 13,522 | TypeScript | 148 | 246 | 7 / 0 | 2026-11-20 | TypeScript 高性能多模型 AI 网关，GFI(7) |
| 31 | [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | Google | 110,043 | TypeScript | 529 | 342 | 1 / 9 | 2026-12-18 | Google 官方开源终端 AI Agent（TypeScript），HW(9)，极为活跃 |
| 32 | [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) | MCP | 13,935 | TypeScript | 336 | 449 | 4 / 7 | 2026-12-17 | Model Context Protocol 官方 TypeScript SDK，GFI(4)/HW(7) |

---

## 三、全量项目分类明细（按 6 大技术领域）

> 说明：`GFI` = `good first issue` 数量，`HW` = `help wanted` 数量，`CONTRIB` = 根目录或 `.github/` 是否存在 `CONTRIBUTING.md`。

### 3.1 推理引擎与分布式服务（65 个）

| # | 项目 | 组织/阵营 | Stars | 语言 | 协议 | Open Issues | Open PRs | GFI / HW | CONTRIB | 最近推送 | PR 评级 | 简介与切入方向 |
|---:|---|---|---:|---|---|---:|---:|---:|:---:|---|---|---|
| 1 | [ollama/ollama](https://github.com/ollama/ollama) | Ollama | 190,533 | Go | MIT | 2803 | 2426 | 3 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | Go 主导本地大模型运行平台，OpenAI 兼容层/CLI/模型支持 Issue 多 |
| 2 | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | llama.cpp | 139,615 | C++ | MIT | 848 | 2349 | 14 / 25 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | 端侧与 C/C++ LLM 推理基石，GFI(14)/HW(25)，新模型/量化/Server PR 极活跃 |
| 3 | [vllm-project/vllm](https://github.com/vllm-project/vllm) | vLLM | 99,048 | Python | Apache-2.0 | 3389 | 9523 | 14 / 22 | ❌ | 2026-12-18 | S (极易切入/标签丰富) | ★旗舰推理引擎｜新模型适配、量化、硬件后端与 Bug 修复 PR 极多 |
| 4 | [mudler/LocalAI](https://github.com/mudler/LocalAI) | LocalAI | 50,933 | Go | MIT | 106 | 117 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 开源本地全能 AI 推理替代方案（Go/C++） |
| 5 | [exo-explore/exo](https://github.com/exo-explore/exo) | EXO Labs | 48,893 | Python | Apache-2.0 | 218 | 278 | 3 / 1 | ✅ | 2026-11-06 | S (极易切入/标签丰富) | 多设备分布式本地大模型推理引擎，近期外部PR极活跃 |
| 6 | [ray-project/ray](https://github.com/ray-project/ray) | Anyscale / Ray | 44,571 | Python | Apache-2.0 | 2921 | 996 | 0 / 0 | ✅ | 2026-12-21 | A (活跃/流程规范) | 分布式计算与 Ray Serve / RayLLM 大规模推理服务底座 |
| 7 | [microsoft/BitNet](https://github.com/microsoft/BitNet) | Microsoft | 42,913 | C++ | MIT | 222 | 163 | 0 / 0 | ❌ | 2026-07-27 | A (活跃/流程规范) | 微软官方 1-bit 大模型高效推理框架（C++/Python） |
| 8 | [sgl-project/sglang](https://github.com/sgl-project/sglang) | SGLang | 39,956 | Python | Apache-2.0 | 1199 | 7888 | 46 / 14 | ❌ | 2026-12-18 | S (极易切入/标签丰富) | ★含 HiCache｜高性能推理引擎（内置分层 KV Cache 系统 HiCache），GFI(46)/HW(14) |
| 9 | [modular/modular](https://github.com/modular/modular) | Modular | 30,308 | Mojo | NOASSERTION | 1054 | 213 | 28 / 35 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | Modular MAX / Mojo 高性能 AI 推理引擎与底层内核 |
| 10 | [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) | DeepSeek | 28,127 | Python | Apache-2.0 | 关闭 | 306 | 0 / 0 | ✅ | 2026-12-16 | C (Issues关闭/源码PR) | ★用户点名｜DeepSeek 大规模高性能推理框架（注：官方已关闭 Issues，适合提 PR/研究源码） |
| 11 | [jundot/omlx](https://github.com/jundot/omlx) | oMLX | 26,047 | Python | Apache-2.0 | 351 | 348 | 0 / 0 | ❌ | 2026-12-21 | A (活跃/流程规范) | Apple Silicon 连续批处理与 SSD KV 缓存推理服务器 |
| 12 | [antirez/ds4](https://github.com/antirez/ds4) | antirez | 25,091 | C | MIT | 346 | 616 | 0 / 1 | ✅ | 2026-12-19 | A (活跃/流程规范) | DeepSeek 4 Flash/PRO 本地推理引擎（C语言，支持 Metal/CUDA/ROCm） |
| 13 | [mlc-ai/mlc-llm](https://github.com/mlc-ai/mlc-llm) | MLC AI | 23,496 | Python | Apache-2.0 | 315 | 78 | 0 / 2 | ❌ | 2026-12-12 | B (中等/需挑Issue) | 基于 TVM 的跨平台 LLM 编译与部署引擎 |
| 14 | [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | Magnitude | 23,452 | Rust | Apache-2.0 | 107 | 36 | 0 / 0 | ✅ | 2026-12-21 | A (活跃/流程规范) | GPU/RAM/SSD 分层混合本地大模型推理引擎（Rust） |
| 15 | [huggingface/candle](https://github.com/huggingface/candle) | Hugging Face | 21,580 | Rust | Apache-2.0 | 561 | 569 | 0 / 5 | ❌ | 2026-12-17 | S (极易切入/标签丰富) | Hugging Face 极简 Rust 机器学习与 LLM 推理框架 |
| 16 | [kvcache-ai/ktransformers](https://github.com/kvcache-ai/ktransformers) | 清华 / KVCache.ai | 19,803 | Python | Apache-2.0 | 480 | 93 | 1 / 1 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 异构 CPU/GPU 大模型推理与微调优化框架，模型兼容与文档 PR 多 |
| 17 | [mlc-ai/web-llm](https://github.com/mlc-ai/web-llm) | MLC AI | 19,499 | TypeScript | Apache-2.0 | 142 | 34 | 0 / 0 | ✅ | 2026-12-12 | A (活跃/流程规范) | 浏览器内 WebGPU 高性能 LLM 推理引擎（TypeScript） |
| 18 | [alibaba/MNN](https://github.com/alibaba/MNN) | 阿里巴巴 | 16,803 | C++ | Apache-2.0 | 55 | 120 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 阿里端侧高性能推理引擎（含 MNN-LLM 端侧大模型推理） |
| 19 | [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) | NVIDIA | 15,291 | Python | NOASSERTION | 823 | 1408 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | NVIDIA 官方高性能推理引擎，企业级 Bug 修复与插件适配需求大 |
| 20 | [LMCache/LMCache](https://github.com/LMCache/LMCache) | LMCache | 12,656 | Python | Apache-2.0 | 328 | 814 | 5 / 16 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | ★KV Cache 核心层｜跨请求 KV 缓存共享与多级卸载，与 vLLM/SGLang 集成 PR 多 |
| 21 | [bentoml/OpenLLM](https://github.com/bentoml/OpenLLM) | BentoML | 12,635 | Python | Apache-2.0 | 8 | 19 | 0 / 0 | ❌ | 2026-12-14 | C (较安静/门槛较高) | 开源大模型 OpenAI 兼容推理服务与一键部署平台 |
| 22 | [triton-inference-server/server](https://github.com/triton-inference-server/server) | NVIDIA | 11,220 | Python | BSD-3-Clause | 762 | 120 | 1 / 3 | ✅ | 2026-12-19 | A (活跃/流程规范) | NVIDIA Triton Inference Server 生产级多框架推理服务 |
| 23 | [huggingface/accelerate](https://github.com/huggingface/accelerate) | Hugging Face | 9,989 | Python | Apache-2.0 | 17 | 46 | 0 / 0 | ✅ | 2026-12-17 | B (中等/需挑Issue) | PyTorch 多卡模型分片加载与分布式推理基础库 |
| 24 | [xorbitsai/inference](https://github.com/xorbitsai/inference) | Xorbits | 9,728 | Python | Apache-2.0 | 16 | 39 | 0 / 0 | ❌ | 2026-12-17 | C (较安静/门槛较高) | Xinference 分布式多模型推理服务，新模型接入/API 修复 PR 友好 |
| 25 | [ai-dynamo/dynamo](https://github.com/ai-dynamo/dynamo) | NVIDIA | 8,730 | Rust | NOASSERTION | 1047 | 1126 | 8 / 1 | ✅ | 2026-12-18 | A (活跃/流程规范) | 数据中心级分布式推理服务框架（Rust/Python），GFI(8) |
| 26 | [bitsandbytes-foundation/bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) | BitsAndBytes | 8,578 | Python | MIT | 59 | 89 | 0 / 0 | ✅ | 2026-12-14 | A (活跃/流程规范) | PyTorch 8-bit / 4-bit 量化与低显存推理核心库 |
| 27 | [vllm-project/vllm-omni](https://github.com/vllm-project/vllm-omni) | vLLM | 8,364 | Python | Apache-2.0 | 907 | 1435 | 67 / 138 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | vLLM 全模态推理框架，GFI(67)/HW(138) 极其丰富，新手友好度极高 |
| 28 | [InternLM/lmdeploy](https://github.com/InternLM/lmdeploy) | 上海AI实验室 / 书生 | 8,177 | Python | Apache-2.0 | 586 | 195 | 0 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | LLM/VLM 量化与推理部署工具链（TurboMind/PyTorch 引擎） |
| 29 | [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm) | Apple / MLX | 8,032 | Python | MIT | 201 | 174 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | MLX 官方大语言模型推理、量化与服务工具库 |
| 30 | [deepseek-ai/DeepSpec](https://github.com/deepseek-ai/DeepSpec) | DeepSeek | 7,377 | Python | MIT | 37 | 33 | 0 / 0 | ❌ | 2026-07-09 | B (中等/需挑Issue) | DeepSeek 开源投机解码（Speculative Decoding）训练与推理评测全栈 |
| 31 | [kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake) | Moonshot / Kimi | 7,303 | C++ | Apache-2.0 | 505 | 880 | 1 / 2 | ✅ | 2026-12-17 | A (活跃/流程规范) | ★用户点名｜Kimi 底层 PD 分离与以 KV Cache 为中心的推理平台（Transfer Engine / Store） |
| 32 | [microsoft/LLMLingua](https://github.com/microsoft/LLMLingua) | Microsoft | 7,113 | Python | MIT | 107 | 26 | 0 / 0 | ❌ | 2026-11-30 | A (活跃/流程规范) | 微软 Prompt 压缩加速大模型推理库 |
| 33 | [google/gemma.cpp](https://github.com/google/gemma.cpp) | Google | 7,110 | C++ | Apache-2.0 | 33 | 31 | 1 / 0 | ❌ | 2026-12-18 | B (中等/需挑Issue) | Google 轻量级独立 C++ Gemma 推理引擎 |
| 34 | [vllm-project/semantic-router](https://github.com/vllm-project/semantic-router) | vLLM | 6,751 | Go | Apache-2.0 | 480 | 315 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 面向大模型与算力的可编程语义路由层（Go） |
| 35 | [lemonade-sdk/lemonade](https://github.com/lemonade-sdk/lemonade) | Lemonade / AMD | 6,496 | C++ | Apache-2.0 | 521 | 190 | 0 / 0 | ✅ | 2026-12-21 | A (活跃/流程规范) | 本地 NPU/GPU LLM 优化推理运行时与服务（C++/Python） |
| 36 | [kserve/kserve](https://github.com/kserve/kserve) | CNCF / KServe | 6,340 | Go | Apache-2.0 | 141 | 261 | 7 / 5 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | Kubernetes 标准化分布式 AI 推理服务平台（Go/Python） |
| 37 | [gpustack/gpustack](https://github.com/gpustack/gpustack) | GPUStack | 6,261 | Python | Apache-2.0 | 793 | 58 | 0 / 0 | ❌ | 2026-12-20 | A (活跃/流程规范) | 基于 vLLM / SGLang 的开源 GPU 推理集群管理平台 |
| 38 | [volcano-sh/volcano](https://github.com/volcano-sh/volcano) | CNCF / Volcano | 6,174 | Go | Apache-2.0 | 604 | 492 | 15 / 28 | ✅ | 2026-12-21 | S (极易切入/标签丰富) | CNCF 云原生高性能 AI 批处理与推理队列调度系统（Go） |
| 39 | [NVIDIA/Model-Optimizer](https://github.com/NVIDIA/Model-Optimizer) | NVIDIA | 5,845 | Python | Apache-2.0 | 153 | 525 | 0 / 0 | ✅ | 2026-12-21 | A (活跃/流程规范) | NVIDIA TensorRT/vLLM 量化（FP8/INT4）、剪枝与投机采样优化库 |
| 40 | [sgl-project/mini-sglang](https://github.com/sgl-project/mini-sglang) | SGLang | 5,801 | Python | MIT | 25 | 80 | 0 / 0 | ❌ | 2026-05-17 | B (中等/需挑Issue) | SGLang 精简清晰版推理引擎实现（适合读源码/改调度） |
| 41 | [Project-HAMi/HAMi](https://github.com/Project-HAMi/HAMi) | CNCF / HAMi | 5,512 | Go | Apache-2.0 | 30 | 10 | 0 / 0 | ✅ | 2026-12-20 | A (活跃/流程规范) | K8s 异构 GPU 虚拟化与显存算力切分中间件（推理复用核心） |
| 42 | [llm-d/llm-d](https://github.com/llm-d/llm-d) | llm-d (Red Hat/Google/IBM等) | 5,493 | Python | Apache-2.0 | 122 | 118 | 0 / 11 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | ★用户点名｜K8s 分布式现代加速器推理编排框架，HW(11)，云原生方向热门 |
| 43 | [vllm-project/aibrix](https://github.com/vllm-project/aibrix) | vLLM / 字节参与 | 5,262 | Go | Apache-2.0 | 386 | 71 | 6 / 17 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | ★用户点名｜K8s GenAI 推理控制面（路由/扩缩容/KV 管理），Go 为主，GFI/HW 多 |
| 44 | [huggingface/text-embeddings-inference](https://github.com/huggingface/text-embeddings-inference) | Hugging Face | 5,177 | Rust | Apache-2.0 | 160 | 69 | 0 / 0 | ✅ | 2026-12-08 | A (活跃/流程规范) | TEI 高并发 Rust Embedding/Reranker 推理服务引擎 |
| 45 | [OpenNMT/CTranslate2](https://github.com/OpenNMT/CTranslate2) | OpenNMT | 4,799 | C++ | MIT | 232 | 52 | 0 / 3 | ✅ | 2026-12-20 | A (活跃/流程规范) | C++ Transformer 快速量化与推理引擎 |
| 46 | [ModelTC/LightLLM](https://github.com/ModelTC/LightLLM) | 商汤 / ModelTC | 4,387 | Python | Apache-2.0 | 118 | 129 | 0 / 0 | ✅ | 2026-12-21 | A (活跃/流程规范) | 轻量级 Python 高性能 LLM 推理与服务框架 |
| 47 | [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor) | vLLM | 4,034 | Python | Apache-2.0 | 71 | 147 | 5 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | vLLM 生产级模型压缩与量化工具链 |
| 48 | [ikawrakow/ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp) | ikawrakow | 3,624 | C++ | MIT | 74 | 80 | 0 / 0 | ✅ | 2026-12-20 | A (活跃/流程规范) | 专注 SOTA 量化与 CPU/GPU 性能榨取的 llama.cpp 分支 |
| 49 | [huggingface/optimum](https://github.com/huggingface/optimum) | Hugging Face | 3,549 | Python | Apache-2.0 | 259 | 54 | 1 / 2 | ✅ | 2026-12-14 | A (活跃/流程规范) | Transformers ONNX Runtime 等跨硬件推理加速工具 |
| 50 | [vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend) | vLLM / 华为昇腾 | 3,452 | Python | Apache-2.0 | 2268 | 3437 | 0 / 73 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | vLLM 华为昇腾 NPU 插件，HW(73) 丰富，硬件适配与算子集成 PR 多 |
| 51 | [MiniMax-AI/MFlashKV](https://github.com/MiniMax-AI/MFlashKV) | MiniMax | 3,317 | C++ | MIT | 11 | 11 | 0 / 0 | ❌ | 2026-12-15 | C (较安静/门槛较高) | MiniMax 开源高效 KV Cache 推理优化项目（C++） |
| 52 | [containers/ramalama](https://github.com/containers/ramalama) | Containers / Red Hat | 3,143 | Python | MIT | 78 | 47 | 7 / 0 | ✅ | 2026-12-21 | S (极易切入/标签丰富) | 容器化本地 AI 模型推理与服务工具 |
| 53 | [thu-pacman/chitu](https://github.com/thu-pacman/chitu) | 清华 PACMAN | 3,029 | Python | Apache-2.0 | 63 | 6 | 0 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 清华大学 PACMAN 实验室“赤兔”高性能分布式大模型推理引擎 |
| 54 | [rednote-machine-learning/RedKnot](https://github.com/rednote-machine-learning/RedKnot) | 小红书 | 2,868 | Python | Apache-2.0 | 7 | 1 | 0 / 0 | ✅ | 2026-12-11 | C (较安静/门槛较高) | 小红书开源长上下文 Head-Aware KV 复用与 SegPagedAttention 推理引擎 |
| 55 | [vllm-project/production-stack](https://github.com/vllm-project/production-stack) | vLLM | 2,765 | Python | Apache-2.0 | 133 | 210 | 3 / 3 | ✅ | 2026-11-07 | S (极易切入/标签丰富) | vLLM 官方 K8s 原生集群部署与路由参考架构 |
| 56 | [SafeAILab/EAGLE](https://github.com/SafeAILab/EAGLE) | SafeAILab | 2,599 | Python | NOASSERTION | 89 | 15 | 0 / 0 | ❌ | 2026-02-20 | A (活跃/流程规范) | EAGLE 系列投机解码（Speculative Decoding）推理加速框架 |
| 57 | [sgl-project/sglang-omni](https://github.com/sgl-project/sglang-omni) | SGLang | 2,239 | Python | Apache-2.0 | 465 | 981 | 5 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | SGLang 全模态交互推理运行时 |
| 58 | [vllm-project/vllm-metal](https://github.com/vllm-project/vllm-metal) | vLLM | 2,104 | Python | Apache-2.0 | 34 | 54 | 0 / 0 | ✅ | 2026-12-20 | A (活跃/流程规范) | vLLM Apple Silicon Metal 推理加速后端 |
| 59 | [mlc-ai/xgrammar](https://github.com/mlc-ai/xgrammar) | MLC AI | 2,063 | Python | Apache-2.0 | 96 | 189 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | vLLM / SGLang 集成的高速结构化输出解码引擎（C++/Python） |
| 60 | [vllm-project/guidellm](https://github.com/vllm-project/guidellm) | vLLM | 1,859 | Python | Apache-2.0 | 59 | 52 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | LLM 推理压测与性能评估工具，适合提指标/CLI/导出类 PR |
| 61 | [ai-dynamo/nixl](https://github.com/ai-dynamo/nixl) | NVIDIA | 1,419 | C++ | NOASSERTION | 86 | 200 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | NVIDIA 推理高速传输库（NIXL），支撑 PD 分离 KV 传输 |
| 62 | [sgl-project/SpecForge](https://github.com/sgl-project/SpecForge) | SGLang | 1,332 | Python | MIT | 82 | 177 | 0 / 3 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 投机解码模型训练与 SGLang 无缝集成框架 |
| 63 | [ModelCloud/GPTQModel](https://github.com/ModelCloud/GPTQModel) | ModelCloud | 1,318 | Python | NOASSERTION | 51 | 7 | 0 / 0 | ❌ | 2026-12-21 | B (中等/需挑Issue) | 大模型 GPTQ 量化压缩与多后端推理库 |
| 64 | [kubeai-project/kubeai](https://github.com/kubeai-project/kubeai) | KubeAI | 1,298 | Go | Apache-2.0 | 83 | 37 | 2 / 0 | ❌ | 2026-12-15 | A (活跃/流程规范) | Kubernetes 原生自动扩缩容 LLM 推理编排系统（Go） |
| 65 | [MoonshotAI/checkpoint-engine](https://github.com/MoonshotAI/checkpoint-engine) | Moonshot / Kimi | 1,030 | Python | MIT | 9 | 14 | 0 / 0 | ❌ | 2026-10-22 | C (较安静/门槛较高) | RL/推理引擎权重热更新中间件 |

### 3.2 GPU 算子与底层系统（19 个）

| # | 项目 | 组织/阵营 | Stars | 语言 | 协议 | Open Issues | Open PRs | GFI / HW | CONTRIB | 最近推送 | PR 评级 | 简介与切入方向 |
|---:|---|---|---:|---|---|---:|---:|---:|:---:|---|---|---|
| 1 | [ml-explore/mlx](https://github.com/ml-explore/mlx) | Apple / MLX | 29,565 | C++ | MIT | 74 | 34 | 0 / 0 | ✅ | 2026-12-20 | A (活跃/流程规范) | Apple Silicon 高效张量与本地推理底层框架（C++/Metal） |
| 2 | [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) | Dao-AILab | 25,443 | Python | BSD-3-Clause | 1074 | 433 | 0 / 0 | ❌ | 2026-12-18 | B (中等/需挑Issue) | FlashAttention 系列 CUDA/Triton 高效注意力内核 |
| 3 | [triton-lang/triton](https://github.com/triton-lang/triton) | OpenAI / Triton | 20,772 | MLIR | MIT | 1019 | 510 | 0 / 16 | ✅ | 2026-12-17 | S (极易切入/标签丰富) | GPU Kernel 编译器与语言基础设施，HW(16) |
| 4 | [deepseek-ai/FlashMLA](https://github.com/deepseek-ai/FlashMLA) | DeepSeek | 13,369 | C++ | MIT | 76 | 69 | 0 / 0 | ❌ | 2026-12-02 | B (中等/需挑Issue) | DeepSeek 高效 MLA 注意力 CUDA 算子库 |
| 5 | [NVIDIA/cutlass](https://github.com/NVIDIA/cutlass) | NVIDIA | 10,851 | C++ | NOASSERTION | 524 | 447 | 2 / 4 | ❌ | 2026-12-18 | A (活跃/流程规范) | NVIDIA 高性能 CUDA / CuTe 矩阵与 Attention 算子模板库 |
| 6 | [deepseek-ai/3FS](https://github.com/deepseek-ai/3FS) | DeepSeek | 10,564 | C++ | MIT | 131 | 71 | 0 / 0 | ❌ | 2026-11-28 | B (中等/需挑Issue) | DeepSeek 面向 AI 训练推理的高性能分布式文件系统 |
| 7 | [deepseek-ai/DeepEP](https://github.com/deepseek-ai/DeepEP) | DeepSeek | 10,522 | Cuda | MIT | 189 | 152 | 0 / 0 | ❌ | 2026-12-14 | B (中等/需挑Issue) | DeepSeek 高效 MoE 专家并行（EP）通信库 |
| 8 | [deepseek-ai/DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) | DeepSeek | 9,285 | Cuda | MIT | 96 | 127 | 0 / 0 | ❌ | 2026-11-26 | B (中等/需挑Issue) | DeepSeek 高效 FP8/BF16 GEMM 矩阵乘核函数库 |
| 9 | [tile-ai/tilelang](https://github.com/tile-ai/tilelang) | TileLang | 9,137 | Python | NOASSERTION | 1370 | 376 | 2 / 1 | ✅ | 2026-12-15 | A (活跃/流程规范) | 面向高性能 AI 算子开发的领域专用语言（DSL） |
| 10 | [flashinfer-ai/flashinfer](https://github.com/flashinfer-ai/flashinfer) | FlashInfer | 7,126 | Cuda | Apache-2.0 | 617 | 1296 | 6 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | vLLM/SGLang 上游核心推理算子库，GFI(6) |
| 11 | [linkedin/Liger-Kernel](https://github.com/linkedin/Liger-Kernel) | LinkedIn | 6,740 | Python | BSD-2-Clause | 195 | 240 | 1 / 2 | ❌ | 2026-12-16 | A (活跃/流程规范) | 高性能 Triton 大模型内核算子库 |
| 12 | [safetensors/safetensors](https://github.com/safetensors/safetensors) | Hugging Face | 4,089 | Rust | Apache-2.0 | 63 | 102 | 0 / 0 | ✅ | 2026-12-19 | A (活跃/流程规范) | ★高优新增｜安全零拷贝高速模型权重存储与加载格式（Rust/Python） |
| 13 | [thu-ml/SageAttention](https://github.com/thu-ml/SageAttention) | 清华 THU-ML | 4,048 | Cuda | Apache-2.0 | 183 | 38 | 0 / 0 | ❌ | 2026-12-04 | A (活跃/流程规范) | 清华量化 Attention 高速推理算子库（CUDA） |
| 14 | [NVIDIA/TransformerEngine](https://github.com/NVIDIA/TransformerEngine) | NVIDIA | 3,641 | Python | Apache-2.0 | 107 | 261 | 0 / 0 | ❌ | 2026-12-19 | A (活跃/流程规范) | NVIDIA FP8 / FP4 Transformer 加速算子库 |
| 15 | [ByteDance-Seed/Triton-distributed](https://github.com/ByteDance-Seed/Triton-distributed) | 字节跳动 Seed | 1,607 | Python | MIT | 15 | 11 | 0 / 0 | ✅ | 2026-11-23 | C (较安静/门槛较高) | 字节跳动分布式 Triton 编译器与计算-通信融合算子 |
| 16 | [MoonshotAI/FlashKDA](https://github.com/MoonshotAI/FlashKDA) | Moonshot / Kimi | 1,305 | Cuda | MIT | 17 | 14 | 0 / 0 | ❌ | 2026-11-16 | C (较安静/门槛较高) | Kimi Delta Attention 高性能 CUDA 算子库 |
| 17 | [MoonshotAI/MoonEP](https://github.com/MoonshotAI/MoonEP) | Moonshot / Kimi | 1,229 | Python | MIT | 13 | 5 | 0 / 0 | ❌ | 2026-10-12 | C (较安静/门槛较高) | 动态冗余专家负载均衡的专家并行通信库 |
| 18 | [flagos-ai/FlagGems](https://github.com/flagos-ai/FlagGems) | 智源研究院 / FlagOS | 1,200 | Python | Apache-2.0 | 722 | 1267 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 基于 Triton 的通用大模型算子库（适配多芯片后端） |
| 19 | [pytorch/helion](https://github.com/pytorch/helion) | Meta / PyTorch | 1,020 | Python | BSD-3-Clause | 109 | 305 | 0 / 0 | ✅ | 2026-12-23 | A (活跃/流程规范) | PyTorch 生态面向 ML Kernel 的 Python DSL（编译至 Triton；须签 Meta CLA） |

### 3.3 训练/RL后训练与评测（21 个）

| # | 项目 | 组织/阵营 | Stars | 语言 | 协议 | Open Issues | Open PRs | GFI / HW | CONTRIB | 最近推送 | PR 评级 | 简介与切入方向 |
|---:|---|---|---:|---|---|---:|---:|---:|:---:|---|---|---|
| 1 | [huggingface/transformers](https://github.com/huggingface/transformers) | Hugging Face | 169,981 | Python | Apache-2.0 | 344 | 865 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 大模型基础库，文档/Bug/新模型 PR 极规范 |
| 2 | [unslothai/unsloth](https://github.com/unslothai/unsloth) | Unsloth | 84,502 | Python | Apache-2.0 | 438 | 473 | 0 / 1 | ❌ | 2026-12-18 | B (中等/需挑Issue) | 极速低显存微调与 RL 框架，新模型适配与环境兼容 Issue 多 |
| 3 | [hiyouga/LlamaFactory](https://github.com/hiyouga/LlamaFactory) | LLaMA-Factory | 76,602 | Python | Apache-2.0 | 1041 | 303 | 3 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 最热门开源统一微调框架（100+ 模型），新模型/WebUI/文档 PR 丰富 |
| 4 | [deepspeedai/DeepSpeed](https://github.com/deepspeedai/DeepSpeed) | DeepSpeed | 43,450 | Python | Apache-2.0 | 1251 | 386 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | ZeRO 分布式训练与优化系统库 |
| 5 | [verl-project/verl](https://github.com/verl-project/verl) | 字节跳动 / verl | 24,619 | Python | Apache-2.0 | 720 | 1040 | 2 / 4 | ✅ | 2026-12-17 | A (活跃/流程规范) | 字节跳动发起的 HybridFlow LLM RL 后训练核心框架（GRPO/PPO） |
| 6 | [huggingface/trl](https://github.com/huggingface/trl) | Hugging Face | 20,037 | Python | Apache-2.0 | 155 | 143 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | Transformer Reinforcement Learning（SFT/DPO/GRPO/PPO） |
| 7 | [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM) | NVIDIA | 18,803 | Python | NOASSERTION | 595 | 1935 | 3 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 大规模分布式 Transformer 训练核心框架 |
| 8 | [modelscope/ms-swift](https://github.com/modelscope/ms-swift) | 阿里巴巴 ModelScope | 16,334 | Python | Apache-2.0 | 439 | 205 | 5 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 魔搭全链路大模型/多模态微调与 GRPO/DPO 对齐框架，PR 很活跃 |
| 9 | [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | EleutherAI | 14,693 | Python | MIT | 705 | 833 | 15 / 14 | ❌ | 2026-12-16 | S (极易切入/标签丰富) | 大模型评测标准库，GFI(15)/HW(14)，新增评测任务与 Backend 易合入 |
| 10 | [axolotl-ai-cloud/axolotl](https://github.com/axolotl-ai-cloud/axolotl) | Axolotl | 12,800 | Python | Apache-2.0 | 108 | 148 | 2 / 1 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 配置驱动的大模型微调与后训练工具，适合提 Trainer/Config 类 PR |
| 11 | [OpenRLHF/OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) | OpenRLHF | 10,227 | Python | Apache-2.0 | 329 | 174 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 基于 Ray + vLLM 的高性能大规模 RLHF 训练框架 |
| 12 | [THUDM/slime](https://github.com/THUDM/slime) | 智谱 / 清华 THUDM | 8,947 | Python | Apache-2.0 | 262 | 401 | 0 / 0 | ✅ | 2026-12-04 | A (活跃/流程规范) | 面向大规模 RL Scaling 的 LLM 训练框架（深度对接 SGLang） |
| 13 | [open-compass/opencompass](https://github.com/open-compass/opencompass) | 上海AI实验室 | 7,699 | Python | Apache-2.0 | 250 | 150 | 1 / 0 | ❌ | 2026-12-16 | B (中等/需挑Issue) | 大模型综合评测平台，新增评测集/模型适配 PR 友好 |
| 14 | [areal-project/AReaL](https://github.com/areal-project/AReaL) | 蚂蚁集团 InclusionAI | 5,975 | Python | Apache-2.0 | 44 | 208 | 0 / 1 | ✅ | 2026-12-18 | B (中等/需挑Issue) | 异步强化学习（Async RL）大规模推理训练系统 |
| 15 | [InternLM/xtuner](https://github.com/InternLM/xtuner) | 上海AI实验室 / 书生 | 5,224 | Python | Apache-2.0 | 249 | 220 | 4 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 面向超大 MoE 模型的高效分布式微调与训练引擎 |
| 16 | [modelscope/evalscope](https://github.com/modelscope/evalscope) | 阿里巴巴 ModelScope | 3,824 | Python | Apache-2.0 | 23 | 49 | 0 / 0 | ✅ | 2026-12-17 | B (中等/需挑Issue) | 大模型/VLM/推理性能一体化评测框架，新增 Benchmark/脚本 PR 友好 |
| 17 | [ByteDance-Seed/VeOmni](https://github.com/ByteDance-Seed/VeOmni) | 字节跳动 Seed | 2,349 | Python | Apache-2.0 | 110 | 187 | 0 / 1 | ✅ | 2026-12-17 | A (活跃/流程规范) | 以模型为中心的任意模态分布式训练框架 |
| 18 | [verl-project/verl-omni](https://github.com/verl-project/verl-omni) | 字节跳动 / verl | 1,804 | Python | Apache-2.0 | 111 | 81 | 5 / 21 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | 多模态/Diffusion RL 训练框架，GFI(5)/HW(21) 贡献机会多 |
| 19 | [Tencent-Hunyuan/UniRL](https://github.com/Tencent-Hunyuan/UniRL) | 腾讯混元 | 1,070 | Python | NOASSERTION | 53 | 58 | 0 / 2 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 统一多模态模型强化学习（RL）训练框架 |
| 20 | [pytorch/pytorch](https://github.com/pytorch/pytorch) | Meta / PyTorch | 106,239 | Python | NOASSERTION | 15167 | 4390 | 39 / 0 | ✅ | 2026-12-22 | S (极易切入/标签丰富) | ★高优基石（含 torch.distributed/DDP）｜分布式通信/DDP/FSDP 与算子 Bug 修复机会极多，GFI(39) |
| 21 | [hpcaitech/ColossalAI](https://github.com/hpcaitech/ColossalAI) | HPC-AI Tech | 41,420 | Python | Apache-2.0 | 293 | 97 | 0 / 0 | ✅ | 2026-12-21 | A (活跃/流程规范) | ★高优新增｜大模型分布式训练与推理并行基础设施（DP/PP/TP/Booster） |

### 3.4 AI 编程 Agent 与 CLI（14 个）

| # | 项目 | 组织/阵营 | Stars | 语言 | 协议 | Open Issues | Open PRs | GFI / HW | CONTRIB | 最近推送 | PR 评级 | 简介与切入方向 |
|---:|---|---|---:|---|---|---:|---:|---:|:---:|---|---|---|
| 1 | [anomalyco/opencode](https://github.com/anomalyco/opencode) | OpenCode | 233,926 | Rust | MIT | 3215 | 1467 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 极受欢迎的开源终端编程 Agent（TypeScript） |
| 2 | [anthropics/claude-code](https://github.com/anthropics/claude-code) | Anthropic | 159,533 | TypeScript | - | 11908 | 619 | 0 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | Anthropic 官方代理式编程终端工具与插件生态 |
| 3 | [openai/codex](https://github.com/openai/codex) | OpenAI | 138,954 | Rust | Apache-2.0 | 31307 | 157 | 0 / 0 | ❌ | 2026-12-18 | B (中等/需挑Issue) | OpenAI 官方开源终端编程 Agent（Rust） |
| 4 | [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | Google | 110,043 | TypeScript | Apache-2.0 | 529 | 342 | 1 / 9 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | Google 官方开源终端 AI Agent（TypeScript），HW(9)，极为活跃 |
| 5 | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | OpenHands | 95,784 | TypeScript | MIT | 741 | 712 | 20 / 0 | ❌ | 2026-12-18 | S (极易切入/标签丰富) | 头部开源软件工程自治 Agent，GFI(20)，贡献指引完善 |
| 6 | [cline/cline](https://github.com/cline/cline) | Cline | 72,246 | TypeScript | Apache-2.0 | 943 | 969 | 1 / 3 | ✅ | 2026-12-16 | A (活跃/流程规范) | VS Code 最热门开源自主编程 Agent 插件（TypeScript） |
| 7 | [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | 阿里巴巴 | 59,586 | Go | Apache-2.0 | 91 | 213 | 4 / 5 | ✅ | 2026-12-17 | A (活跃/流程规范) | 阿里混合架构 AI 代码审查系统（Go），GFI(4)/HW(5) |
| 8 | [aaif-goose/goose](https://github.com/aaif-goose/goose) | AAIF / Block | 57,827 | Rust | Apache-2.0 | 441 | 164 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 可扩展开源本地 AI 编程与自动化 Agent（Rust） |
| 9 | [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code) | 阿里巴巴 Qwen | 31,446 | TypeScript | Apache-2.0 | 1977 | 721 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 阿里通义千问开源终端 AI 编程 Agent（TypeScript），Issue/PR 活跃 |
| 10 | [XiaomiMiMo/MiMo-Code](https://github.com/XiaomiMiMo/MiMo-Code) | 小米 MiMo | 13,813 | TypeScript | MIT | 875 | 340 | 0 / 0 | ✅ | 2026-12-16 | A (活跃/流程规范) | 小米 MiMo 开源模型与 Agent 协同编程工具 |
| 11 | [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code) | Moonshot / Kimi | 8,457 | TypeScript | MIT | 1429 | 634 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | Kimi 官方开源编程 Agent CLI（TypeScript），社区活跃 |
| 12 | [Tencent/LoopForge](https://github.com/Tencent/LoopForge) | 腾讯 | 6,867 | Go | NOASSERTION | 276 | 399 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 自托管多编程 Agent 交付编排平台（Go，编排 Codex/Claude Code 等） |
| 13 | [MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code) | MiniMax | 3,766 | TypeScript | MIT | 237 | 14 | 0 / 0 | ✅ | 2026-12-12 | A (活跃/流程规范) | MiniMax 开源 AI 编程 Agent（TypeScript） |
| 14 | [stepfun-ai/Step-Code](https://github.com/stepfun-ai/Step-Code) | 阶跃星辰 StepFun | 1,051 | TypeScript | MIT | 58 | 10 | 0 / 0 | ✅ | 2026-12-07 | A (活跃/流程规范) | 阶跃星辰开源 AI 编程助手（TypeScript） |

### 3.5 Agent 框架与平台（33 个）

| # | 项目 | 组织/阵营 | Stars | 语言 | 协议 | Open Issues | Open PRs | GFI / HW | CONTRIB | 最近推送 | PR 评级 | 简介与切入方向 |
|---:|---|---|---:|---|---|---:|---:|---:|:---:|---|---|---|
| 1 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | OpenClaw | 396,376 | TypeScript | MIT | 6196 | 4305 | 1 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 现象级开源个人 AI Agent 助手平台（39万+ Star），生态/插件/Bug 修复 PR 极多 |
| 2 | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | Nous Research | 273,949 | Python | NOASSERTION | 21784 | 35583 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 自主成长型开源 AI Agent 系统（27万+ Star） |
| 3 | [langgenius/dify](https://github.com/langgenius/dify) | Dify | 163,249 | Python | NOASSERTION | 715 | 919 | 11 / 0 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | 领先开源 LLMOps / 可视化 Agent 与 Workflow 平台，GFI(11) |
| 4 | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | LangChain | 150,921 | Python | MIT | 700 | 147 | 0 / 10 | ❌ | 2026-12-17 | S (极易切入/标签丰富) | 庞大 LLM/Agent 编排生态，HW(10)，集成与 Bug 修复 PR 多 |
| 5 | [browser-use/browser-use](https://github.com/browser-use/browser-use) | Browser Use | 123,782 | Python | MIT | 170 | 420 | 0 / 0 | ❌ | 2026-12-16 | B (中等/需挑Issue) | 热门 AI 浏览器自动化与网页交互框架 |
| 6 | [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 字节跳动 | 86,585 | Python | MIT | 628 | 440 | 0 / 9 | ✅ | 2026-12-18 | A (活跃/流程规范) | 字节开源长程 SuperAgent Harness（研究/编码/创作），HW(9)，热度极高 |
| 7 | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | CrewAI | 62,000 | Python | MIT | 434 | 907 | 3 / 6 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 热门角色扮演式多智能体协作框架，GFI(3)/HW(6) |
| 8 | [FoundationAgents/OpenManus](https://github.com/FoundationAgents/OpenManus) | FoundationAgents | 59,110 | Python | MIT | 209 | 238 | 0 / 0 | ❌ | 2026-11-02 | B (中等/需挑Issue) | 开源通用型自主执行 Agent（Manus 开源复现） |
| 9 | [run-llama/llama_index](https://github.com/run-llama/llama_index) | LlamaIndex | 53,285 | Python | MIT | 519 | 1254 | 16 / 0 | ✅ | 2026-12-17 | S (极易切入/标签丰富) | 数据与 Agent Workflow 核心框架，GFI(16)，连接器 PR 友好 |
| 10 | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | LangChain | 46,465 | Python | MIT | 411 | 134 | 0 / 8 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 有状态、可控多智能体图编排核心框架，HW(8) |
| 11 | [agno-agi/agno](https://github.com/agno-agi/agno) | Agno | 43,540 | Python | Apache-2.0 | 1143 | 986 | 4 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 高性能多智能体系统与工具调用框架（原 Phidata） |
| 12 | [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) | 阿里巴巴 | 37,693 | Python | Apache-2.0 | 438 | 477 | 0 / 16 | ✅ | 2026-12-17 | S (极易切入/标签丰富) | 阿里通义实验室多智能体开发框架，HW(16)，PR 机会较多 |
| 13 | [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev) | 面壁智能 OpenBMB | 34,986 | Python | Apache-2.0 | 64 | 70 | 1 / 0 | ❌ | 2026-11-06 | B (中等/需挑Issue) | 经典多智能体协作软件开发框架（ChatDev 2.0） |
| 14 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | OpenAI | 31,333 | Python | MIT | 11 | 16 | 0 / 0 | ✅ | 2026-12-17 | C (较安静/门槛较高) | OpenAI 官方轻量级多智能体工作流 SDK |
| 15 | [huggingface/smolagents](https://github.com/huggingface/smolagents) | Hugging Face | 30,873 | Python | Apache-2.0 | 524 | 190 | 0 / 1 | ✅ | 2026-12-17 | A (活跃/流程规范) | 极简 Code-first 轻量 Python Agent 库 |
| 16 | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | Mastra | 30,256 | TypeScript | NOASSERTION | 560 | 407 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | TypeScript 全栈 AI Agent 与工作流框架 |
| 17 | [alibaba/page-agent](https://github.com/alibaba/page-agent) | 阿里巴巴 | 29,801 | TypeScript | MIT | 52 | 60 | 0 / 0 | ✅ | 2026-12-14 | A (活跃/流程规范) | 页面内自然语言 JavaScript GUI Agent（TypeScript） |
| 18 | [zai-org/Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM) | 智谱 Z.ai | 26,804 | Python | Apache-2.0 | 200 | 83 | 1 / 0 | ❌ | 2026-03-06 | C (较安静/门槛较高) | 开源手机 GUI Agent 模型与执行框架 |
| 19 | [langbot-app/LangBot](https://github.com/langbot-app/LangBot) | LangBot | 25,598 | Python | Apache-2.0 | 62 | 35 | 1 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 开源即时通讯机器人与 Agent 集成平台，国内开发者友好 |
| 20 | [google/adk-python](https://github.com/google/adk-python) | Google | 22,700 | Python | Apache-2.0 | 347 | 345 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | Google 官方开源 Agent Development Kit（Python） |
| 21 | [coze-dev/coze-studio](https://github.com/coze-dev/coze-studio) | 字节跳动 Coze | 21,857 | TypeScript | Apache-2.0 | 502 | 82 | 0 / 1 | ✅ | 2026-07-29 | C (较安静/门槛较高) | Coze 开源一站式可视化 AI Agent 开发与部署平台 |
| 22 | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | Pydantic | 21,755 | Python | MIT | 2309 | 583 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 类型安全、生产级 Python Agent 框架，代码规范、PR 体验极好 |
| 23 | [QwenLM/Qwen-Agent](https://github.com/QwenLM/Qwen-Agent) | 阿里巴巴 Qwen | 17,342 | Python | Apache-2.0 | 487 | 250 | 0 / 0 | ❌ | 2026-03-04 | C (较安静/门槛较高) | 通义千问官方 Agent 框架（Function Calling / MCP / Code Interpreter） |
| 24 | [alibaba/spring-ai-alibaba](https://github.com/alibaba/spring-ai-alibaba) | 阿里巴巴 | 11,266 | Java | Apache-2.0 | 68 | 131 | 1 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 面向 Java 开发者的 Spring AI Alibaba Agent 框架 |
| 25 | [Tencent/BrowserSkill](https://github.com/Tencent/BrowserSkill) | 腾讯 | 11,141 | TypeScript | MIT | 59 | 65 | 0 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 让 AI Agent 直接操作已登录浏览器的 CLI 与扩展（TypeScript） |
| 26 | [bytedance/flowgram.ai](https://github.com/bytedance/flowgram.ai) | 字节跳动 | 8,653 | TypeScript | MIT | 74 | 75 | 0 / 5 | ✅ | 2026-12-15 | A (活跃/流程规范) | 字节可扩展 AI 工作流画布与节点框架（TypeScript） |
| 27 | [Tencent/teamai-cli](https://github.com/Tencent/teamai-cli) | 腾讯 | 6,080 | TypeScript | NOASSERTION | 97 | 164 | 0 / 6 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 腾讯开源团队 AI 原生协作 CLI 工具 |
| 28 | [coze-dev/coze-loop](https://github.com/coze-dev/coze-loop) | 字节跳动 Coze | 5,826 | Go | Apache-2.0 | 46 | 59 | 0 / 0 | ✅ | 2026-11-17 | B (中等/需挑Issue) | Coze 开源 Agent 全生命周期调试、评测与观测平台（Go） |
| 29 | [OpenBMB/PilotDeck](https://github.com/OpenBMB/PilotDeck) | 面壁智能 OpenBMB | 5,027 | TypeScript | AGPL-3.0 | 61 | 128 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 任务导向 AI Agent 生产力平台（TypeScript） |
| 30 | [modelscope/ms-agent](https://github.com/modelscope/ms-agent) | 阿里巴巴 ModelScope | 4,446 | Python | Apache-2.0 | 23 | 81 | 0 / 0 | ✅ | 2026-12-17 | B (中等/需挑Issue) | 魔搭轻量级复杂任务 Agent 执行框架 |
| 31 | [kvcache-ai/AgentENV](https://github.com/kvcache-ai/AgentENV) | KVCache.ai / Moonshot | 3,845 | Rust | MIT | 63 | 70 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 大规模运行 Agent 沙箱环境的分布式平台（Rust） |
| 32 | [alibaba/skill-up](https://github.com/alibaba/skill-up) | 阿里巴巴 | 1,575 | Go | Apache-2.0 | 26 | 22 | 0 / 0 | ✅ | 2026-12-18 | B (中等/需挑Issue) | Agent Skills 评测与证据驱动自动演进框架（Go） |
| 33 | [inclusionAI/AWorld](https://github.com/inclusionAI/AWorld) | 蚂蚁集团 InclusionAI | 1,251 | Python | MIT | 49 | 46 | 0 / 0 | ❌ | 2026-12-09 | B (中等/需挑Issue) | 科研与通用 Agent 环境与自我演化框架 |

### 3.6 RAG/记忆/MCP与网关（28 个）

| # | 项目 | 组织/阵营 | Stars | 语言 | 协议 | Open Issues | Open PRs | GFI / HW | CONTRIB | 最近推送 | PR 评级 | 简介与切入方向 |
|---:|---|---|---:|---|---|---:|---:|---:|:---:|---|---|---|
| 1 | [open-webui/open-webui](https://github.com/open-webui/open-webui) | Open WebUI | 161,376 | Svelte | NOASSERTION | 168 | 3 | 0 / 1 | ❌ | 2026-12-18 | B (中等/需挑Issue) | 最受欢迎的自托管 AI 对话与知识库前端平台 |
| 2 | [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | InfiniFlow | 95,647 | Go | Apache-2.0 | 867 | 432 | 0 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 基于深度文档理解的开源企业级 RAG 引擎 |
| 3 | [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 百度飞桨 | 94,622 | Python | Apache-2.0 | 196 | 136 | 0 / 0 | ❌ | 2026-12-03 | B (中等/需挑Issue) | 业界著名开源 OCR 与文档结构化解析工具 |
| 4 | [lobehub/lobehub](https://github.com/lobehub/lobehub) | LobeHub | 86,738 | TypeScript | NOASSERTION | 479 | 950 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | 开源现代 AI Agent 工作区与多模型对话前端 |
| 5 | [opendatalab/MinerU](https://github.com/opendatalab/MinerU) | 上海AI实验室 OpenDataLab | 85,349 | Python | NOASSERTION | 15 | 0 | 0 / 0 | ❌ | 2026-12-18 | C (较安静/门槛较高) | 高精度 PDF/文档转 Markdown/JSON 解析工具 |
| 6 | [mem0ai/mem0](https://github.com/mem0ai/mem0) | Mem0 | 70,646 | Python | Apache-2.0 | 658 | 557 | 0 / 0 | ✅ | 2026-12-16 | A (活跃/流程规范) | 面向 AI Agent 的通用长期记忆层（Memory Layer） |
| 7 | [BerriAI/litellm](https://github.com/BerriAI/litellm) | LiteLLM | 65,238 | Python | NOASSERTION | 1213 | 5152 | 0 / 0 | ❌ | 2026-12-18 | B (中等/需挑Issue) | 统一调用 100+ LLM 的代理网关与 SDK，新模型/Provider 适配 PR 极多 |
| 8 | [CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio) | Cherry Studio | 54,517 | TypeScript | AGPL-3.0 | 2392 | 1629 | 0 / 44 | ✅ | 2026-12-18 | S (极易切入/标签丰富) | 国内极高人气跨平台桌面端 AI 客户端，HW(44) |
| 9 | [QuantumNous/new-api](https://github.com/QuantumNous/new-api) | New API | 53,686 | Go | AGPL-3.0 | 661 | 601 | 0 / 1 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 国内最流行开源大模型 API 聚合分发与计费网关（Go） |
| 10 | [volcengine/OpenViking](https://github.com/volcengine/OpenViking) | 字节跳动火山引擎 | 43,804 | Python | AGPL-3.0 | 596 | 1358 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | AI Agent 自进化上下文数据库（统一 Memory、RAG 与 Skills） |
| 11 | [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) | 港大 HKUDS | 41,219 | Python | MIT | 201 | 50 | 0 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 轻量级图谱增强 RAG 框架（Graph + Vector） |
| 12 | [Tencent/WeKnora](https://github.com/Tencent/WeKnora) | 腾讯 | 39,641 | Go | NOASSERTION | 670 | 974 | 0 / 1 | ✅ | 2026-12-17 | A (活跃/流程规范) | 腾讯开源大模型知识库与智能文档 RAG/Agent 平台（Go） |
| 13 | [langfuse/langfuse](https://github.com/langfuse/langfuse) | Langfuse | 38,766 | TypeScript | NOASSERTION | 394 | 988 | 0 / 0 | ✅ | 2026-12-17 | A (活跃/流程规范) | 头部开源 LLM 可观测性、Tracing、Prompt 管理与评测平台 |
| 14 | [labring/FastGPT](https://github.com/labring/FastGPT) | FastGPT | 30,218 | TypeScript | NOASSERTION | 75 | 29 | 0 / 0 | ❌ | 2026-12-17 | B (中等/需挑Issue) | 开源知识库问答与可视化 Agent Workflow 平台 |
| 15 | [vercel/ai](https://github.com/vercel/ai) | Vercel | 28,621 | TypeScript | NOASSERTION | 620 | 1352 | 0 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | Vercel AI SDK（TypeScript 生成式 UI 与多模型抽象层） |
| 16 | [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk) | MCP | 25,189 | Python | MIT | 136 | 62 | 3 / 0 | ✅ | 2026-12-18 | A (活跃/流程规范) | Model Context Protocol 官方 Python SDK |
| 17 | [alibaba/zvec](https://github.com/alibaba/zvec) | 阿里巴巴 | 16,357 | C++ | Apache-2.0 | 41 | 69 | 0 / 3 | ✅ | 2026-12-17 | B (中等/需挑Issue) | 阿里开源轻量级高性能进程内向量数据库（C++） |
| 18 | [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk) | MCP | 13,935 | TypeScript | NOASSERTION | 336 | 449 | 4 / 7 | ✅ | 2026-12-17 | S (极易切入/标签丰富) | Model Context Protocol 官方 TypeScript SDK，GFI(4)/HW(7) |
| 19 | [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | Portkey | 13,522 | TypeScript | MIT | 148 | 246 | 7 / 0 | ❌ | 2026-11-20 | B (中等/需挑Issue) | TypeScript 高性能多模型 AI 网关，GFI(7) |
| 20 | [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) | Arize AI | 12,707 | Python | NOASSERTION | 1128 | 175 | 0 / 1 | ✅ | 2026-12-17 | A (活跃/流程规范) | AI 应用 Tracing、观测与评估开源工具 |
| 21 | [FlagOpen/FlagEmbedding](https://github.com/FlagOpen/FlagEmbedding) | 智源研究院 BAAI | 12,424 | Python | MIT | 895 | 77 | 0 / 0 | ❌ | 2026-10-27 | B (中等/需挑Issue) | BGE 开源检索嵌入与重排（Reranker）核心库 |
| 22 | [maximhq/bifrost](https://github.com/maximhq/bifrost) | Maxim | 10,510 | Go | Apache-2.0 | 735 | 1092 | 14 / 0 | ❌ | 2026-12-18 | S (极易切入/标签丰富) | 超低延迟 Go 语言开源 AI 网关，GFI(14) |
| 23 | [higress-group/higress](https://github.com/higress-group/higress) | 阿里巴巴 Higress | 9,989 | Go | Apache-2.0 | 1172 | 374 | 31 / 91 | ❌ | 2026-12-10 | S (极易切入/标签丰富) | ★PR宝库｜阿里开源云原生 AI 网关与 MCP 代理（Go），GFI(31)/HW(91) |
| 24 | [tbphp/gpt-load](https://github.com/tbphp/gpt-load) | tbphp | 7,273 | Go | MIT | 8 | 5 | 0 / 1 | ✅ | 2026-12-21 | C (较安静/门槛较高) | Go 高并发多渠道 AI 推理代理网关 |
| 25 | [katanemo/plano](https://github.com/katanemo/plano) | Katanemo | 7,151 | Rust | Apache-2.0 | 113 | 51 | 3 / 9 | ✅ | 2026-12-13 | S (极易切入/标签丰富) | AI 原生智能路由与代理数据面（Rust） |
| 26 | [OpenBMB/UltraRAG](https://github.com/OpenBMB/UltraRAG) | 面壁智能 OpenBMB | 5,775 | Python | Apache-2.0 | 11 | 25 | 0 / 0 | ❌ | 2026-12-16 | C (较安静/门槛较高) | 基于 MCP 的低代码复杂 RAG 流水线框架 |
| 27 | [looplj/axonhub](https://github.com/looplj/axonhub) | AxonHub | 5,561 | Go | Apache-2.0 | 58 | 58 | 0 / 0 | ❌ | 2026-12-20 | B (中等/需挑Issue) | Go 开源多模型统一推理网关、故障转移与负载均衡 |
| 28 | [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) | Envoy / Agent Router | 2,543 | Go | Apache-2.0 | 235 | 346 | 0 / 0 | ✅ | 2026-12-20 | A (活跃/流程规范) | Envoy AI 推理网关（原 envoyproxy/ai-gateway） |
