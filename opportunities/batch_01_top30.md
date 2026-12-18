# Batch 01：前 30 个大模型开源项目 Issue/PR 机会扫描报告

> 扫描时间：`2026-12-18`｜范围：[projects.json](../projects.json) 第 1–30 名（推理引擎、分布式服务与底层算子）

> 过滤规则：已剔除存在 **Assignee** 或已有 **OPEN/MERGED PR 关联** 的 Issue，并对高优候选核验了评论区认领状态。

## 一、精选可直接动手的 Top 8 零竞争纯软件 PR 机会（无需多卡 GPU/K8s 集群）

以下 8 个候选均经过评论区核验：**0 认领 / 无竞争 PR、Bug 根因清晰、可在本地 CPU/Python/Go 环境完成修复与单元测试**：

| # | 项目 | Issue | 语言 | 评论数 | 问题概要与切入点 |
|---:|---|---|---|---:|---|
| 1 | [vllm-project/guidellm](https://github.com/vllm-project/guidellm) | [#1687](https://github.com/vllm-project/guidellm/issues/1687) | Python | 0 | 数据集读取失败后计数减一导致报错 `only -1 available`（[Issue #1687](https://github.com/vllm-project/guidellm/issues/1687)） |
| 2 | [vllm-project/guidellm](https://github.com/vllm-project/guidellm) | [#1592](https://github.com/vllm-project/guidellm/issues/1592) | Python | 1 | 用 `time.time()` 记录请求耗时导致时钟跳变污染延迟/ITL，维护者提示可用 `monotonic`（[Issue #1592](https://github.com/vllm-project/guidellm/issues/1592)） |
| 3 | [sgl-project/SpecForge](https://github.com/sgl-project/SpecForge) | [#1385](https://github.com/sgl-project/SpecForge/issues/1385) | Python | 0 | `specforge/benchmarks/tasks/answers.py` 中 `strip_reasoning()` 在无闭合 `</think>` 时误丢弃答案（[Issue #1385](https://github.com/sgl-project/SpecForge/issues/1385)） |
| 4 | [MoonshotAI/checkpoint-engine](https://github.com/MoonshotAI/checkpoint-engine) | [#124](https://github.com/MoonshotAI/checkpoint-engine/issues/124) | Python | 0 | `_register_checkpoint` 未做 canonical path 校验导致误删 `/dev/shm` 外部文件（[Issue #124](https://github.com/MoonshotAI/checkpoint-engine/issues/124)） |
| 5 | [MoonshotAI/checkpoint-engine](https://github.com/MoonshotAI/checkpoint-engine) | [#122](https://github.com/MoonshotAI/checkpoint-engine/issues/122) | Python | 0 | worker `post_hook` 抛异常时 `ParameterServer.update()` 永久挂起（[Issue #122](https://github.com/MoonshotAI/checkpoint-engine/issues/122)） |
| 6 | [mudler/LocalAI](https://github.com/mudler/LocalAI) | [#13967](https://github.com/mudler/LocalAI/issues/13967) | Go | 0 | 非流式接口在 `n>1` 时返回的每个 choice `index` 都是 `0`（[Issue #13967](https://github.com/mudler/LocalAI/issues/13967)） |
| 7 | [xorbitsai/inference](https://github.com/xorbitsai/inference) | [#6545](https://github.com/xorbitsai/inference/issues/6545) | Python | 0 | `/v1/rerank` 接口未校验负数 `top_n` 导致返回错误数量结果（[Issue #6545](https://github.com/xorbitsai/inference/issues/6545)） |
| 8 | [InternLM/lmdeploy](https://github.com/InternLM/lmdeploy) | [#5349](https://github.com/InternLM/lmdeploy/issues/5349) | Python | 0 | Anthropic `/v1/messages` 协议模型拒绝 `tool_choice={"type": "none"}`（[Issue #5349](https://github.com/InternLM/lmdeploy/issues/5349)） |

---

## 二、前 30 个项目逐一扫描明细

### 1. [vllm-project/vllm](https://github.com/vllm-project/vllm)（★99,048 | Python | vLLM）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `22` 个（展示前 5 个）：
  - [#23957](https://github.com/vllm-project/vllm/issues/23957) (`2026-12-15`, 评论 13, `help wanted, good first issue, feature request`): [Feature]: Support `Phi4Flash` model in V1
  - [#25750](https://github.com/vllm-project/vllm/issues/25750) (`2026-12-09`, 评论 32, `help wanted, good first issue, feature request`): [Feature]: Tracking Whisper feature requests
  - [#28498](https://github.com/vllm-project/vllm/issues/28498) (`2026-12-08`, 评论 25, `bug, help wanted, good first issue`): [Bug][RL]: Port Conflict
  - [#38175](https://github.com/vllm-project/vllm/issues/38175) (`2026-12-17`, 评论 72, `help wanted, RFC, multi-modality`): [RFC]: Support ViT Full CUDA Graph (Tracker)
  - [#39428](https://github.com/vllm-project/vllm/issues/39428) (`2026-12-10`, 评论 13, `help wanted, torch.compile, stale`): [torch.compile] E2E correctness testing for fusions

### 2. [vllm-project/aibrix](https://github.com/vllm-project/aibrix)（★5,262 | Go | vLLM / 字节参与）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `15` 个（展示前 5 个）：
  - [#3809](https://github.com/vllm-project/aibrix/issues/3809) (`2026-12-17`, 评论 3, `kind/bug, good first issue, help wanted`): [Bug] PodAutoscaler ignores the configured metrics path for Pod sources — **⚠️ 已有用户询问认领，且维护者要求 K8s E2E 集群测试报告**
  - [#3100](https://github.com/vllm-project/aibrix/issues/3100) (`2026-11-21`, 评论 5, `good first issue, help wanted, kind/misc`): [Call for Testing] Try ModelWarmup in AIBrix v0.8.0 or master branch
  - [#3690](https://github.com/vllm-project/aibrix/issues/3690) (`2026-12-08`, 评论 7, `help wanted, area/gateway, priority/important-longterm`): [Feature]: Canary rollout support: route canary-marked requests only to canary model pods
  - [#3689](https://github.com/vllm-project/aibrix/issues/3689) (`2026-12-01`, 评论 5, `kind/bug, help wanted, area/gateway`): [Feature]: Per-session request rate and inflight limits keyed on `x-aibrix-session-key`
  - [#3346](https://github.com/vllm-project/aibrix/issues/3346) (`2026-11-27`, 评论 5, `help wanted, area/gateway, area/testing`): Flaky TestModelReplicaRequestsInflightLimit/concurrent_requests_beyond_cap_are_rejected

### 3. [vllm-project/vllm-omni](https://github.com/vllm-project/vllm-omni)（★8,364 | Python | vLLM）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `19` 个（展示前 5 个）：
  - [#11923](https://github.com/vllm-project/vllm-omni/issues/11923) (`2026-12-14`, 评论 10, `help wanted, good first issue, diffusion`): [Feature]: Consolidate copied diffusers helpers and intra-family duplicates in diffusion pipelines
  - [#4193](https://github.com/vllm-project/vllm-omni/issues/4193) (`2026-12-03`, 评论 3, `help wanted, good first issue, new model`): [RFC]: Add JoyAI-Echo (LTX-2.3-derived multi-shot T2V+Audio)
  - [#2462](https://github.com/vllm-project/vllm-omni/issues/2462) (`2026-12-03`, 评论 7, `help wanted, good first issue, new model`): [New Model]: LongCat-AudioDiT (Meituan) — Waveform Latent Space Diffusion TTS
  - [#11924](https://github.com/vllm-project/vllm-omni/issues/11924) (`2026-12-16`, 评论 15, `help wanted, refactor, RFC`): [RFC]: Reduce test-suite duplication with shared fakes, parametrization and data-driven e2e cases
  - [#4985](https://github.com/vllm-project/vllm-omni/issues/4985) (`2026-12-15`, 评论 10, `help wanted`): Align and expand LTX support

### 4. [vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend)（★3,452 | Python | vLLM / 华为昇腾）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `24` 个（展示前 5 个）：
  - [#14144](https://github.com/vllm-project/vllm-ascend/issues/14144) (`2026-12-17`, 评论 8, `help wanted`): [Contribution] 任务 #3：[Docs/Correctness] 固化 layerwise 支持矩阵、配置校验与默认值契约
  - [#10673](https://github.com/vllm-project/vllm-ascend/issues/10673) (`2026-12-17`, 评论 9, `help wanted`): [Contribution] 任务 #26：【社区模型】适配internlm2_20b_chat
  - [#10653](https://github.com/vllm-project/vllm-ascend/issues/10653) (`2026-12-17`, 评论 7, `help wanted`): [Contribution] 任务 #6：MooncakeConnector handshake 端口动态分配
  - [#10675](https://github.com/vllm-project/vllm-ascend/issues/10675) (`2026-12-17`, 评论 6, `help wanted`): [Contribution] 任务 #28：【社区模型】适配MiniCPM-2B
  - [#10657](https://github.com/vllm-project/vllm-ascend/issues/10657) (`2026-12-16`, 评论 6, `help wanted`): [Contribution] 任务 #10：A3 25.5 HDK + CANN 9.0 fabric_mem 池化能力验证

### 5. [vllm-project/semantic-router](https://github.com/vllm-project/semantic-router)（★6,751 | Go | vLLM）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `4` 个（展示前 5 个）：
  - [#9277](https://github.com/vllm-project/semantic-router/issues/9277) (`2026-12-18`, 评论 0, `needs-acceptance, wg/mom-routing`): [Feature] Support weighted entrypoint traffic splitting with session stickiness and recipe-level RSI canary
  - [#9165](https://github.com/vllm-project/semantic-router/issues/9165) (`2026-12-18`, 评论 1, `needs-acceptance, wg/mom-routing`): [Research] Do decision-model questions predict where a larger model helps? Outcome evidence from two model pairs
  - [#9276](https://github.com/vllm-project/semantic-router/issues/9276) (`2026-12-18`, 评论 0, `needs-acceptance, wg/data-plane-networking`): [Perf] Avoid quadratic copying when loading previous_response_id chains
  - [#9259](https://github.com/vllm-project/semantic-router/issues/9259) (`2026-12-17`, 评论 4, `accepted, wg/mom-routing`): [Bug] A hosted tool executor replaces the previous model of a stateless Responses thread

### 6. [vllm-project/llm-compressor](https://github.com/vllm-project/llm-compressor)（★4,034 | Python | vLLM）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `9` 个（展示前 5 个）：
  - [#3698](https://github.com/vllm-project/llm-compressor/issues/3698) (`2026-12-18`, 评论 1, `enhancement, good first issue, good follow-up issue`): [Help Wanted] DDP calibration: balance token counts across rank shards
  - [#3697](https://github.com/vllm-project/llm-compressor/issues/3697) (`2026-12-17`, 评论 0, `enhancement`): Optionally record reproducible calibration dataset settings beside the compression recipe
  - [#3661](https://github.com/vllm-project/llm-compressor/issues/3661) (`2026-12-13`, 评论 0, `recent`): [AWQ] Hybrid-attention mappings also match the MTP layer: "Found a final incomplete set"
  - [#3660](https://github.com/vllm-project/llm-compressor/issues/3660) (`2026-12-13`, 评论 1, `recent`): [Bug]: recipe.yaml silently drops a modifier when two modifiers of the same type share a group — **⚠️ 已有评论者计划提交修复**
  - [#3652](https://github.com/vllm-project/llm-compressor/issues/3652) (`2026-12-10`, 评论 1, `RFC, keep-open`): [RFC] Calibration data investigation

### 7. [vllm-project/guidellm](https://github.com/vllm-project/guidellm)（★1,859 | Python | vLLM）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `10` 个（展示前 5 个）：
  - [#1687](https://github.com/vllm-project/guidellm/issues/1687) (`2026-12-17`, 评论 0, `recent`): [Bug]: Data loader reports `only -1 available` after a dataset read fails — **🔥 极佳｜0 评论无人认领，边界计数 Bug 清晰，纯 Python 单测可验证**
  - [#1592](https://github.com/vllm-project/guidellm/issues/1592) (`2026-12-17`, 评论 1, `recent`): [Bug]: Request timings use time.time(), so a wall-clock step adds seconds to latency and ITL — **🔥 极佳｜维护者 sjmonson 建议过 offset 方案，无人认领 PR，纯 Python 单测可验证**
  - [#1647](https://github.com/vllm-project/guidellm/issues/1647) (`2026-12-15`, 评论 2, `recent`): Mock server: return vLLM's per-request `metrics`, including speculative decoding
  - [#1678](https://github.com/vllm-project/guidellm/issues/1678) (`2026-12-14`, 评论 1, `recent`): Implement debug log rate limiting
  - [#1677](https://github.com/vllm-project/guidellm/issues/1677) (`2026-12-14`, 评论 0, `recent`): Improve GuideLLM logging

### 8. [sgl-project/sglang](https://github.com/sgl-project/sglang)（★39,956 | Python | SGLang）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `24` 个（展示前 5 个）：
  - [#8540](https://github.com/sgl-project/sglang/issues/8540) (`2026-12-15`, 评论 5, `good first issue, Multi-modal`): [Feature] Implement Image Number Limitation for Image Processors
  - [#2345](https://github.com/sgl-project/sglang/issues/2345) (`2026-12-15`, 评论 2, `good first issue, help wanted`): [Feature] Serving VLM VILA
  - [#1715](https://github.com/sgl-project/sglang/issues/1715) (`2026-12-06`, 评论 10, `good first issue, high priority`): [Feature] Cascade attention kernels 
  - [#18427](https://github.com/sgl-project/sglang/issues/18427) (`2026-12-04`, 评论 9, `documentation, good first issue`): [Feature] Carefully remove duplicated cotents in SGLang Docs and SGLang Cooklook
  - [#10585](https://github.com/sgl-project/sglang/issues/10585) (`2026-11-29`, 评论 11, `good first issue`): [Feature] Integrate KVPress in order to try more KV cache optimization heuristics easily

### 9. [sgl-project/sglang-omni](https://github.com/sgl-project/sglang-omni)（★2,239 | Python | SGLang）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `20` 个（展示前 5 个）：
  - [#2839](https://github.com/sgl-project/sglang-omni/issues/2839) (`2026-12-12`, 评论 23, `good first issue`): [Roadmap] Cookbook Refactor Roadmap
  - [#3644](https://github.com/sgl-project/sglang-omni/issues/3644) (`2026-11-13`, 评论 14, `enhancement, good first issue`): [Voxt] Voxt Feedback
  - [#1147](https://github.com/sgl-project/sglang-omni/issues/1147) (`2026-10-13`, 评论 4, `good first issue`): [Qwen3-Omni Perf] Encoder batch-wait sweep: tune hard-coded max_batch_wait_ms
  - [#1148](https://github.com/sgl-project/sglang-omni/issues/1148) (`2026-08-24`, 评论 3, `good first issue`): [Qwen3-Omni Perf] Code2Wav: wire configurable initial codec chunk size into the Qwen3-Omni vocoder scheduler
  - [#1146](https://github.com/sgl-project/sglang-omni/issues/1146) (`2026-08-01`, 评论 1, `good first issue`): [Qwen3-Omni Perf] Code2Wav: CUDA-graph shape hit-rate telemetry

### 10. [sgl-project/SpecForge](https://github.com/sgl-project/SpecForge)（★1,332 | Python | SGLang）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `11` 个（展示前 5 个）：
  - [#63](https://github.com/sgl-project/SpecForge/issues/63) (`2025-11-07`, 评论 6, `enhancement, help wanted`): Naive brainstorm: accept length simulator
  - [#1385](https://github.com/sgl-project/SpecForge/issues/1385) (`2026-12-17`, 评论 0, `recent`): [Bug] strip_reasoning discards the answer when a template pre-opens <think> and the reply has no closing tag — **🔥 极佳｜0 评论无人认领，文件路径与 Bug 明确（answers.py），纯 Python 可修可测**
  - [#1376](https://github.com/sgl-project/SpecForge/issues/1376) (`2026-12-16`, 评论 2, `recent`): [Bug] Pruned draft vocabularies drop native special and chat-template control tokens
  - [#225](https://github.com/sgl-project/SpecForge/issues/225) (`2026-12-13`, 评论 4, `recent`): [Bug] TP=16 or TP=32 Failed
  - [#380](https://github.com/sgl-project/SpecForge/issues/380) (`2026-12-13`, 评论 4, `recent`): [Bug] Question Regarding Memory Consumption

### 11. [llm-d/llm-d](https://github.com/llm-d/llm-d)（★5,493 | Python | llm-d (Red Hat/Google/IBM等)）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `23` 个（展示前 5 个）：
  - [#2951](https://github.com/llm-d/llm-d/issues/2951) (`2026-12-11`, 评论 3, `help wanted`): [SGLang] Tiered KV-cache offloading on TPU
  - [#2775](https://github.com/llm-d/llm-d/issues/2775) (`2026-12-11`, 评论 4, `enhancement, help wanted`): [Feature]: Support llm-d-inference-sim overlays in well-lit path guides (starting with optimized-baseline)
  - [#2923](https://github.com/llm-d/llm-d/issues/2923) (`2026-12-10`, 评论 3, `help wanted`): [SGLang] GLM-5.2 WideEP: host and shared-storage KV cache tiers on prefill, with benchmark results
  - [#2620](https://github.com/llm-d/llm-d/issues/2620) (`2026-12-09`, 评论 6, `help wanted`): [wide-ep] add GKE overlay to all wide-ep guides
  - [#1980](https://github.com/llm-d/llm-d/issues/1980) (`2026-12-06`, 评论 4, `help wanted`): [sglang]: Tiered prefix cache offloading to mooncake

### 12. [kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake)（★7,303 | C++ | Moonshot / Kimi）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `16` 个（展示前 5 个）：
  - [#4399](https://github.com/kvcache-ai/Mooncake/issues/4399) (`2026-10-16`, 评论 2, `bug, good first issue`): [Bug]: HA snapshot recovery does not update applied sequence metric — **⭐ 较好｜无人认领 PR，诊断已验证，需 C++ 环境编译与单测**
  - [#6219](https://github.com/kvcache-ai/Mooncake/issues/6219) (`2026-12-16`, 评论 24, `help wanted, Roadmap, Store`): [Track][Store] Decompose MasterService into self-contained components with a strict unidirectional DAG
  - [#6022](https://github.com/kvcache-ai/Mooncake/issues/6022) (`2026-12-17`, 评论 5, `RFC`): [RFC]: Optional Intel QAT compression for KV cache in Mooncake Store
  - [#6597](https://github.com/kvcache-ai/Mooncake/issues/6597) (`2026-12-17`, 评论 0, `nightly-failure`): Nightly build/test failure - 2026-12-17
  - [#4591](https://github.com/kvcache-ai/Mooncake/issues/4591) (`2026-12-17`, 评论 2, `RFC`): [RFC]: Shared NVMe KV Backend for Mooncake Store

### 13. [kvcache-ai/ktransformers](https://github.com/kvcache-ai/ktransformers)（★19,803 | Python | 清华 / KVCache.ai）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `17` 个（展示前 5 个）：
  - [#1608](https://github.com/kvcache-ai/ktransformers/issues/1608) (`2026-08-27`, 评论 20, `good first issue`): 🚨FAQs | 常见问题🚨
  - [#1759](https://github.com/kvcache-ai/ktransformers/issues/1759) (`2026-10-02`, 评论 2, `help wanted`): 请问我这个配置，能运行minimax-m2.1吗
  - [#2348](https://github.com/kvcache-ai/ktransformers/issues/2348) (`2026-12-17`, 评论 0, `recent`): [Bug](kt-kernel): BaseMoEWrapper drops KExpertsCPUBuffer pinned staging tensors while async CPUInfer tasks still read/write their raw pointers
  - [#2115](https://github.com/kvcache-ai/ktransformers/issues/2115) (`2026-12-17`, 评论 0, `recent`): ROCm Support for Dual AMD Radeon Pro V620 (GLM-5.2)
  - [#2341](https://github.com/kvcache-ai/ktransformers/issues/2341) (`2026-12-16`, 评论 1, `recent`): KTMoEWrapper MXFP4 is unavailable on aarch64 although LLAMA_MOE provides the kernel

### 14. [LMCache/LMCache](https://github.com/LMCache/LMCache)（★12,656 | Python | LMCache）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `18` 个（展示前 5 个）：
  - [#1175](https://github.com/LMCache/LMCache/issues/1175) (`2026-11-30`, 评论 16, `good first issue, help wanted`): KV-Cache Persistence Issue with SSD Offloading
  - [#3372](https://github.com/LMCache/LMCache/issues/3372) (`2026-11-16`, 评论 25, `documentation, good first issue, help wanted`): [Onboarding 2026] Good first issues — start contributing to LMCache in one PR
  - [#6218](https://github.com/LMCache/LMCache/issues/6218) (`2026-11-03`, 评论 3, `good first issue, good second issue`): [CI] Nothing catches a slowdown in the request transports
  - [#5402](https://github.com/LMCache/LMCache/issues/5402) (`2026-10-30`, 评论 3, `good first issue, help wanted, Testing`): [good-first-issue] tests: make flaky vllm_bench throughput comparisons reproducible — **⚠️ 已有多个 /claim 评论**
  - [#5751](https://github.com/LMCache/LMCache/issues/5751) (`2026-12-05`, 评论 1, `help wanted, onboarding-2026, good second issue`): [Onboarding 2026] Good second issues — next step after your first PR

### 15. [ai-dynamo/dynamo](https://github.com/ai-dynamo/dynamo)（★8,730 | Rust | NVIDIA）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `16` 个（展示前 5 个）：
  - [#13211](https://github.com/ai-dynamo/dynamo/issues/13211) (`2026-12-12`, 评论 2, `documentation, good first issue, docs`): docs: deduplicate compatibility feature support and interactions
  - [#13317](https://github.com/ai-dynamo/dynamo/issues/13317) (`2026-11-26`, 评论 2, `documentation, good first issue, deployment::k8s`): [BUG]: autoscaling deprecation warning points to docs/kubernetes/autoscaling.md, which does not exist — **⚠️ 已有用户回复打算处理**
  - [#13204](https://github.com/ai-dynamo/dynamo/issues/13204) (`2026-11-09`, 评论 0, `documentation, enhancement, good first issue`): [FEATURE]: Add versioned sections to the Kubernetes API reference
  - [#13497](https://github.com/ai-dynamo/dynamo/issues/13497) (`2026-10-02`, 评论 2, `documentation, good first issue, docs`): docs: surface repository examples and templates in the Recipes tab
  - [#13389](https://github.com/ai-dynamo/dynamo/issues/13389) (`2026-11-07`, 评论 2, `documentation, docs, observability`): docs: make Observability a top-level guide and consolidate its content

### 16. [ai-dynamo/nixl](https://github.com/ai-dynamo/nixl)（★1,419 | C++ | NVIDIA）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `6` 个（展示前 5 个）：
  - [#2911](https://github.com/ai-dynamo/nixl/issues/2911) (`2026-12-17`, 评论 1, `recent`): [UCX] TCP WRITE throughput scales with multiple receiving agents but remains limited with a single agent
  - [#2955](https://github.com/ai-dynamo/nixl/issues/2955) (`2026-12-17`, 评论 0, `recent`): getNotifs() blocks all transfer threads under NIXL_THREAD_SYNC_RW
  - [#2232](https://github.com/ai-dynamo/nixl/issues/2232) (`2026-12-17`, 评论 8, `recent`): [RFC] GPUNetIO backend improvements and roadmap
  - [#2948](https://github.com/ai-dynamo/nixl/issues/2948) (`2026-12-17`, 评论 0, `recent`): [nixlbench] check peer aliveness in the ASIO runtime
  - [#1269](https://github.com/ai-dynamo/nixl/issues/1269) (`2026-12-17`, 评论 2, `recent`): while running nixelbench with Gusli and Posix and using thread number bigger than 1 performance drop

### 17. [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer)（★28,127 | Python | DeepSeek）

- **状态**：官方仓库已关闭 GitHub Issues（仅开放 PR 通道，当前 Open PR 较多）。
- **近期 PR 参考方向**（无 Issue 时可参照社区常见修复维度自行审计源码提 PR）：
  - PR [#410](https://github.com/deepseek-ai/DeepInfer/pull/410) (`OPEN`): Reject NaN and inf temperature in SamplingParams
  - PR [#258](https://github.com/deepseek-ai/DeepInfer/pull/258) (`OPEN`): Cover repeated scalar paths and tensor aliases in metadata broadcasts
  - PR [#259](https://github.com/deepseek-ai/DeepInfer/pull/259) (`OPEN`): Release BlockManager locks after rejected operations
  - PR [#74](https://github.com/deepseek-ai/DeepInfer/pull/74) (`OPEN`): Reject non-finite sampling temperatures
  - PR [#408](https://github.com/deepseek-ai/DeepInfer/pull/408) (`OPEN`): fix(worker): skip variable-length verification when drafts are disabled

### 18. [InternLM/lmdeploy](https://github.com/InternLM/lmdeploy)（★8,177 | Python | 上海AI实验室 / 书生）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `15` 个（展示前 5 个）：
  - [#5353](https://github.com/InternLM/lmdeploy/issues/5353) (`2026-12-17`, 评论 0, `recent`): [Bug]: [InferHunt] `RequestManager.prepare_send` leaks `_send_count` on task cancellation and raises `AttributeError` on loop shutdown
  - [#5352](https://github.com/InternLM/lmdeploy/issues/5352) (`2026-12-17`, 评论 0, `recent`): [Bug]: [InferHunt] `build_generation_config` raises `TypeError` when `extra_kwargs` overlaps with `default_gen_config`
  - [#5349](https://github.com/InternLM/lmdeploy/issues/5349) (`2026-12-17`, 评论 0, `recent`): Anthropic /v1/messages rejects tool_choice type none — **🔥 极佳｜0 评论无人认领，Anthropic /v1/messages 缺 tool_choice none，protocol.py 可修**
  - [#5326](https://github.com/InternLM/lmdeploy/issues/5326) (`2026-12-14`, 评论 0, `recent`): [Bug] Signed int32 pointer-offset overflow in DCP attention state merge and correction Triton kernels (dcp.py)
  - [#5325](https://github.com/InternLM/lmdeploy/issues/5325) (`2026-12-14`, 评论 0, `recent`): [Bug] Signed int32 pointer-offset overflow in DeepSeek-V4 / GLM-5.3 Triton HC pre/post kernels (dsv4/hc_prepost.py)

### 19. [MiniMax-AI/MFlashKV](https://github.com/MiniMax-AI/MFlashKV)（★3,317 | C++ | MiniMax）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `11` 个（展示前 5 个）：
  - [#35](https://github.com/MiniMax-AI/MFlashKV/issues/35) (`2026-12-17`, 评论 0, `recent`): [Draft] Integrating MFlashKV with MoRI UMBP for Sparse KV Cache Offloading
  - [#20](https://github.com/MiniMax-AI/MFlashKV/issues/20) (`2026-12-17`, 评论 8, `recent`): [usage] Ascend 950DT：TRANSPORT=urma 首条 UDMA WRITE/READ 报 Local Operation Error（status=2/substatus=2），NOP 正常——CPU 侧目标内存应该怎么注册？
  - [#3](https://github.com/MiniMax-AI/MFlashKV/issues/3) (`2026-12-14`, 评论 8, `recent`): Add a DRAM-only backend for GPU-driven KV cache offloading without RDMA NICs
  - [#13](https://github.com/MiniMax-AI/MFlashKV/issues/13) (`2026-12-13`, 评论 2, `recent`): [usage/docs] 关于将 MFlashKV 接入推理引擎（如 vLLM / vLLM-Ascend）的指导
  - [#15](https://github.com/MiniMax-AI/MFlashKV/issues/15) (`2026-12-10`, 评论 4, `recent`): Two questions on the paper: drive endurance (DWPD) and the card count behind 53.8K tok/s

### 20. [MoonshotAI/checkpoint-engine](https://github.com/MoonshotAI/checkpoint-engine)（★1,030 | Python | Moonshot / Kimi）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `9` 个（展示前 5 个）：
  - [#124](https://github.com/MoonshotAI/checkpoint-engine/issues/124) (`2026-12-15`, 评论 0, `recent`): In-place pinning deletes files outside /dev/shm when the path is not canonical — **🔥 极佳｜0 评论无人认领，/dev/shm 路径规范化安全漏洞，纯 Python 可修可测**
  - [#122](https://github.com/MoonshotAI/checkpoint-engine/issues/122) (`2026-12-15`, 评论 0, `recent`): ParameterServer.update() hangs forever when the worker post_hook raises — **🔥 极佳｜0 评论无人认领，异常导致 ParameterServer 死锁，纯 Python 可修可测**
  - [#119](https://github.com/MoonshotAI/checkpoint-engine/issues/119) (`2026-12-07`, 评论 0, `recent`): Weight update fails with misaligned tensor views when in-place pinned files share a bucket
  - [#117](https://github.com/MoonshotAI/checkpoint-engine/issues/117) (`2026-11-30`, 评论 0, `recent`): Independent findings: checker verdicts lack candidate identity, and sequential guards expose partial writes
  - [#118](https://github.com/MoonshotAI/checkpoint-engine/issues/118) (`2026-11-30`, 评论 0, `recent`): Independent finding: worker-side weight-load rejection can still return updater rc=0 (related #116)

### 21. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（★139,615 | C++ | llama.cpp）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `30` 个（展示前 5 个）：
  - [#13523](https://github.com/ggml-org/llama.cpp/issues/13523) (`2026-12-15`, 评论 25, `help wanted, good first issue, roadmap`): tutorials : list for llama.cpp
  - [#14909](https://github.com/ggml-org/llama.cpp/issues/14909) (`2026-12-14`, 评论 68, `enhancement, good first issue`): Feature Request: Implement missing ops from backends
  - [#17611](https://github.com/ggml-org/llama.cpp/issues/17611) (`2026-12-06`, 评论 14, `good first issue, performance, low severity`): Eval bug: wrong default threads in llama-bench — **⚠️ 14 条评论多人争抢且对是否算 Bug 存在争议**
  - [#3957](https://github.com/ggml-org/llama.cpp/issues/3957) (`2026-12-01`, 评论 20, `enhancement, good first issue, breaking change`): GGUF endianness cannot be determined from GGUF itself
  - [#10685](https://github.com/ggml-org/llama.cpp/issues/10685) (`2026-11-18`, 评论 5, `enhancement, good first issue`): Feature Request: llama-server hot swapping cvectors via API like we can do with LoRA adapters now

### 22. [ollama/ollama](https://github.com/ollama/ollama)（★190,533 | Go | Ollama）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `16` 个（展示前 5 个）：
  - [#10333](https://github.com/ollama/ollama/issues/10333) (`2026-12-08`, 评论 26, `good first issue`): CLI: image path not recognized correctly
  - [#12954](https://github.com/ollama/ollama/issues/12954) (`2026-11-21`, 评论 9, `bug, good first issue, app`): app: sidebar animates opening on load instead of appearing open
  - [#20628](https://github.com/ollama/ollama/issues/20628) (`2026-12-18`, 评论 2, `bug`): Intermittent CUDA failure running nemotron-3-nano:4b on DGX Spark
  - [#20612](https://github.com/ollama/ollama/issues/20612) (`2026-12-18`, 评论 4, `recent`): [Bug]: OLLAMA_HOST with uppercase scheme gets the wrong default port — **⚠️ 已有 PR #17863 覆盖 scheme 部分**
  - [#20535](https://github.com/ollama/ollama/issues/20535) (`2026-12-17`, 评论 2, `bug`): Objective-C .m and .mm and C++ .cxx files rejected when uploading files

### 23. [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)（★15,291 | Python | NVIDIA）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `15` 个（展示前 5 个）：
  - [#22756](https://github.com/NVIDIA/TensorRT-LLM/issues/22756) (`2026-12-17`, 评论 0, `Inference runtime`): [Bug]: Stored Responses history changes when a descendant response is created
  - [#24214](https://github.com/NVIDIA/TensorRT-LLM/issues/24214) (`2026-12-17`, 评论 1, `Testing`): [Bug] MiniMax/Poolside/MuseSpark tool parsers do not resolve $ref in parameter schemas, string arguments get re-typed
  - [#24244](https://github.com/NVIDIA/TensorRT-LLM/issues/24244) (`2026-12-17`, 评论 0, `Inference runtime`): [Bug]: [InferHunt] `AnthropicBatchStore._recount` prematurely sets `results_url` and logs batch ended while batch is still `in_progress`
  - [#24243](https://github.com/NVIDIA/TensorRT-LLM/issues/24243) (`2026-12-17`, 评论 0, `Inference runtime`): [Bug]: [InferHunt] `ScheduledEncoderExecutor.enqueue_request` registers Ray `result_wait_queue` after enqueueing request, causing race that drops responses and leaks queue entries
  - [#24238](https://github.com/NVIDIA/TensorRT-LLM/issues/24238) (`2026-12-17`, 评论 0, `recent`): [Bug]: GuidedDecoder overwrites persistent pinned bitmask_host/token_mask_host across PP microbatches without synchronizing bitmask_event

### 24. [mlc-ai/mlc-llm](https://github.com/mlc-ai/mlc-llm)（★23,496 | Python | MLC AI）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `17` 个（展示前 5 个）：
  - [#2273](https://github.com/mlc-ai/mlc-llm/issues/2273) (`2024-08-02`, 评论 3, `new-models, help wanted`): Phi-3 mini 4k instruct with MICROSOFT's quantization
  - [#1042](https://github.com/mlc-ai/mlc-llm/issues/1042) (`2024-02-03`, 评论 4, `new-models, help wanted`): Model Request Tracking
  - [#3645](https://github.com/mlc-ai/mlc-llm/issues/3645) (`2026-12-17`, 评论 0, `recent`): [Bug] Literal {function_string} in user messages is deleted or hijacks tool string placement
  - [#3639](https://github.com/mlc-ai/mlc-llm/issues/3639) (`2026-12-13`, 评论 1, `bug`): [Bug]
  - [#3637](https://github.com/mlc-ai/mlc-llm/issues/3637) (`2026-12-13`, 评论 0, `recent`): [Bug] [InferHunt] Completion router silently drops JSON schema constraints during request serialization

### 25. [xorbitsai/inference](https://github.com/xorbitsai/inference)（★9,728 | Python | Xorbits）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `14` 个（展示前 5 个）：
  - [#6555](https://github.com/xorbitsai/inference/issues/6555) (`2026-12-17`, 评论 0, `recent`): Optional[str] tool arguments such as "404" are decoded as JSON by the XML-style tool parsers
  - [#6297](https://github.com/xorbitsai/inference/issues/6297) (`2026-12-17`, 评论 1, `bug, gpu, stale`): [Bug] GB10 / DGX Spark: 'Fail to get GPU info: Not Supported' every 15s — PR #4990's v2→v1 fallback cannot work when NVML exposes neither v1 nor v2
  - [#6545](https://github.com/xorbitsai/inference/issues/6545) (`2026-12-17`, 评论 0, `gpu`): Rerank endpoint silently accepts negative top_n and returns wrong number of results — **🔥 极佳｜0 评论无人认领，/v1/rerank top_n 负值校验缺失，无需 GPU 即可单测**
  - [#6539](https://github.com/xorbitsai/inference/issues/6539) (`2026-12-17`, 评论 0, `feature, gpu`): Other users can't see my saved launch configs in Config Cache (SSO/OIDC) / 其他用户看不到我在「配置缓存」中保存的启动配置（SSO/OIDC）
  - [#6249](https://github.com/xorbitsai/inference/issues/6249) (`2026-12-16`, 评论 1, `stale`): Removing one LTX-2.5 variant leaves its exclusive weights on disk when both are cached

### 26. [mudler/LocalAI](https://github.com/mudler/LocalAI)（★50,933 | Go | LocalAI）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `15` 个（展示前 5 个）：
  - [#13536](https://github.com/mudler/LocalAI/issues/13536) (`2026-12-17`, 评论 1, `enhancement`): FastFlowLM
  - [#13970](https://github.com/mudler/LocalAI/issues/13970) (`2026-12-17`, 评论 0, `enhancement`): Voice profiles: let the administrator set the limits for each user
  - [#13967](https://github.com/mudler/LocalAI/issues/13967) (`2026-12-17`, 评论 0, `recent`): Non-streaming responses with n>1 return every choice with index 0 — **🔥 极佳｜0 评论无人认领，Go 语言 n>1 返回 index 全为 0，逻辑明确易测**
  - [#13961](https://github.com/mudler/LocalAI/issues/13961) (`2026-12-17`, 评论 0, `enhancement`): Make the prompt text input resizable for chats and agents
  - [#13958](https://github.com/mudler/LocalAI/issues/13958) (`2026-12-17`, 评论 0, `recent`): Anthropic endpoint silently drops image blocks with url source

### 27. [alibaba/MNN](https://github.com/alibaba/MNN)（★16,803 | C++ | 阿里巴巴）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `12` 个（展示前 5 个）：
  - [#5338](https://github.com/alibaba/MNN/issues/5338) (`2026-12-17`, 评论 0, `recent`): [CUDA] `ARGMAX_SECOND_STEP` indexes `baseInputIndex[j]` without `* inside` stride, returning wrong indices when `dim > 1024` and `inside > 1`
  - [#5308](https://github.com/alibaba/MNN/issues/5308) (`2026-12-12`, 评论 0, `recent`): Fuse sandwich post-norms (residual + Norm(branch)) into the binary LayerNorm
  - [#5307](https://github.com/alibaba/MNN/issues/5307) (`2026-12-12`, 评论 0, `recent`): LFM3 decode re-runs a full graph resize every token because the mix attention mask grows
  - [#5281](https://github.com/alibaba/MNN/issues/5281) (`2026-12-09`, 评论 1, `recent`): [bug][Converter:ONNX] Slice with negative steps corrupts the heap for 4-D inputs
  - [#5285](https://github.com/alibaba/MNN/issues/5285) (`2026-12-07`, 评论 0, `recent`): [bug][Converter:ONNX] RoiAlign before opset 16 uses half_pixel sampling instead of the legacy output_half_pixel coordinates

### 28. [deepseek-ai/FlashMLA](https://github.com/deepseek-ai/FlashMLA)（★13,369 | C++ | DeepSeek）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `15` 个（展示前 5 个）：
  - [#264](https://github.com/deepseek-ai/FlashMLA/issues/264) (`2026-12-13`, 评论 0, `recent`): [Perf] Split-KV decode metadata generation serializes uniform requests
  - [#260](https://github.com/deepseek-ai/FlashMLA/issues/260) (`2026-12-05`, 评论 0, `recent`): build: asc_dcci_entire_ub() is only defined for __NPU_ARCH__ 2201, device link fails on 3510 with CANN 9.2.x/9.3.0w
  - [#257](https://github.com/deepseek-ai/FlashMLA/issues/257) (`2026-12-02`, 评论 0, `recent`): [Ascend 950] 请教问题：选择SIMT/SIMD来实现算子的原则是什么？二者在昇腾上的性能差异如何？
  - [#239](https://github.com/deepseek-ai/FlashMLA/issues/239) (`2026-11-26`, 评论 1, `recent`): Split-KV combine loses normalization at large LSE offsets
  - [#169](https://github.com/deepseek-ai/FlashMLA/issues/169) (`2026-11-04`, 评论 3, `recent`): dual gemm

### 29. [deepseek-ai/DeepEP](https://github.com/deepseek-ai/DeepEP)（★10,522 | Cuda | DeepSeek）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `15` 个（展示前 5 个）：
  - [#576](https://github.com/deepseek-ai/DeepEP/issues/576) (`2026-12-17`, 评论 6, `recent`): [Performance] SM100 underperforms SM90 in DeepEP Low-Latency Mode
  - [#608](https://github.com/deepseek-ai/DeepEP/issues/608) (`2026-12-17`, 评论 1, `recent`): Hybrid_EP Abnormal performance on CX8(2-node dispatch ~40GB/s) reveals hardcoded DEF_IB_TC; request env-based configurability (align with NVSHMEM)
  - [#830](https://github.com/deepseek-ai/DeepEP/issues/830) (`2026-12-17`, 评论 0, `recent`): 【bug】Engram wait can return before fetched data is visible (memory_order_relaxed in engram_fetch_wait.cuh)
  - [#866](https://github.com/deepseek-ai/DeepEP/issues/866) (`2026-12-15`, 评论 0, `recent`): The limit runs out quickly.
  - [#861](https://github.com/deepseek-ai/DeepEP/issues/861) (`2026-12-14`, 评论 0, `recent`): [Bug] 1-GPU-per-node (NVLink bandwidth == 0) crashes in get_theoretical_num_sms, BucketBuffer.__init__, and hybrid notify-warp assert

### 30. [deepseek-ai/DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)（★9,285 | Cuda | DeepSeek）

- **筛选出无 Assignee 且无关联 PR 的候选 Issue**：共 `15` 个（展示前 5 个）：
  - [#570](https://github.com/deepseek-ai/DeepGEMM/issues/570) (`2026-12-13`, 评论 0, `recent`): [Performance] Serial expert lookup dominates sparse SM90 masked grouped GEMMs
  - [#566](https://github.com/deepseek-ai/DeepGEMM/issues/566) (`2026-12-11`, 评论 0, `recent`): Feature request: opt-in preloading of cached JIT kernels for short distributed runs
  - [#563](https://github.com/deepseek-ai/DeepGEMM/issues/563) (`2026-12-10`, 评论 0, `recent`): [Bug] einsum("bmk,bnk->mn") omits output d shape validation, silently writing OOB on undersized d
  - [#562](https://github.com/deepseek-ai/DeepGEMM/issues/562) (`2026-12-10`, 评论 0, `recent`): [Bug] FP8CastWithClamp leaves clamped_count stale on empty-problem early_return
  - [#558](https://github.com/deepseek-ai/DeepGEMM/issues/558) (`2026-12-09`, 评论 0, `recent`): Data race in `sm90_paged_mqa_logits.cu`
