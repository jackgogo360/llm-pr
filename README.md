# llm-pr：大模型与 AI Agent 开源项目 PR / Issue 挖掘基地

本项目聚焦于在主流大模型基础设施、推理引擎、分布式系统、后训练/RL 框架、AI 编程助手与 Agent 开源项目中**发现真实可落地的 PR / Issue 机会并完成代码提交**。

## 收录清单与文件说明

- [projects.md](projects.md)：**179 个活跃高价值开源项目完整分析清单**（全部验证 **Star > 1,000** 且未归档），按巡检优先级分为 **高优（29 个）** 与 **中低优（150 个）**，并按 6 大技术领域分类，附带 Stars、语言、协议、Open Issues/PRs、`good first issue` / `help wanted` 统计及 PR 切入建议（`bytedance/byteps` 已归档仅作参考）。
- [projects.json](projects.json)：机器可读的结构化元数据文件（含 `priority_tier`: `high` / `medium_low` 字段），供自动化定时巡检、筛选标签与跟踪项目活跃度使用。
- [projects.csv](projects.csv)：表格导出文件（含 `priority_tier` 列），方便按优先级、语言、Star 数、活跃度或 PR 评级过滤筛选。
- [pr_tracker.md](pr_tracker.md) / [pr_tracker.json](pr_tracker.json)：**PR 跟踪档案**，记录已修复分支、Compare/PR 链接、问题背景、根因分析、测试结果与后续状态。
- `opportunities/`：分批 Issue 筛选报告（[batch_01_top30.md](opportunities/batch_01_top30.md)、[batch_02_31_60.md](opportunities/batch_02_31_60.md)、[batch_03_61_90.md](opportunities/batch_03_61_90.md)、[batch_04_91_129.md](opportunities/batch_04_91_129.md)、[batch_05_130_139.md](opportunities/batch_05_130_139.md)、[batch_06_140_149.md](opportunities/batch_06_140_149.md)、[batch_07_150_159.md](opportunities/batch_07_150_159.md)、[batch_08_160_177.md](opportunities/batch_08_160_177.md)）。

## 覆盖范围（179 个活跃项目：高优 29 个 + 中低优 150 个）

1. **推理引擎与分布式服务（65 个）**：包含 `DeepInfer`、`Mooncake`、`llm-d`、`AIBrix`、`SGLang (含 HiCache / mini-sglang)`、`vLLM` / `vllm-metal` / `production-stack`、`LMCache`、`Dynamo`、`NIXL`、`KTransformers`、`LMDeploy`、`llama.cpp`、`ik_llama.cpp`、`Ollama`、`TensorRT-LLM`、`MNN`、`exo`、`BitNet`、`Modular MAX`、`Candle`、`WebLLM`、`Triton Inference Server`、`LightLLM`、`赤兔 Chitu`、`RedKnot`、`Ray`、`KServe`、`GPUStack`、`Volcano`、`HAMi`、`KubeAI`、`DeepSpec`、`EAGLE`、`XGrammar`、`NVIDIA Model-Optimizer`、`bitsandbytes`、`GPTQModel` 等。
2. **GPU 算子与底层系统（18 个）**：包含 DeepSeek `FlashMLA` / `DeepEP` / `DeepGEMM` / `3FS`、Moonshot `FlashKDA` / `MoonEP`、字节 `Triton-distributed`、`FlashAttention`、`FlashInfer`、`Triton`、`TileLang`、`FlagGems`、`NVIDIA CUTLASS` / `TransformerEngine`、`Apple MLX`、`Liger-Kernel`、`SageAttention`、`safetensors` 等。
3. **训练 / RL 后训练与评测（21 个）**：包含 `PyTorch (含 torch.distributed/DDP)`、`Colossal-AI`、字节 `verl` / `verl-omni` / `VeOmni`、阿里 `ms-swift` / `evalscope`、蚂蚁 `AReaL`、智谱 `slime`、书生 `xtuner`、腾讯 `UniRL`、`DeepSpeed`、`Megatron-LM`、`OpenRLHF`、`LLaMA-Factory`、`Unsloth`、`TRL`、`lm-evaluation-harness`、`OpenCompass` 等。
4. **AI 编程 Agent 与 CLI（14 个）**：包含 `qwen-code`、`kimi-code`、`minimax-code`、`MiMo-Code`、`Step-Code`、腾讯 `LoopForge`、阿里 `open-code-review`、`OpenHands`、`Cline`、`Goose`、`Codex`、`Gemini CLI`、`OpenCode`、`Claude Code` 等。
5. **Agent 框架与平台（33 个）**：包含字节 `deer-flow` / `flowgram.ai` / `coze-loop` / `coze-studio`、阿里 `Qwen-Agent` / `AgentScope` / `page-agent` / `spring-ai-alibaba` / `skill-up`、腾讯 `BrowserSkill` / `teamai-cli`、Kimi `AgentENV`、智谱 `Open-AutoGLM`、面壁 `ChatDev`、`OpenClaw`、`Hermes Agent`、`LangChain`、`LangGraph`、`LlamaIndex`、`OpenAI Agents SDK`、`Google ADK`、`PydanticAI`、`Dify` 等。
6. **RAG / 记忆 / MCP 与网关可观测（28 个）**：包含火山 `OpenViking`、腾讯 `WeKnora`、阿里 `Higress` / `zvec`、面壁 `UltraRAG`、智源 `FlagEmbedding`、`MinerU`、`PaddleOCR`、`RAGFlow`、`FastGPT`、`LightRAG`、`Mem0`、`MCP SDK`、`LiteLLM`、`New API`、`Bifrost`、`Plano`、`AxonHub`、`Agent Router`、`GPT-Load`、`Langfuse`、`Cherry Studio` 等。

## 筛选标准与实操策略

- **硬性门槛**：全部项目均经 GitHub API 实时校验，`Stars > 1,000` 且未归档（已剔除如 `UI-TARS-desktop`、`autogen`、`text-generation-inference`、`tensorzero`、`Roo-Code` 等已归档或关闭 Issues 的非匹配仓库）。
- **PR 评级说明**：
  - **S 级（29 个）**：具备较多 `good first issue` / `help wanted` 标签（如 `vllm-omni`、`higress`、`modular`、`volcano`、`vllm-ascend`、`sglang`、`aibrix`、`LMCache`、`llm-d`、`kserve`、`plano`、`ramalama`、`OpenHands`、`cherry-studio` 等），最适合快速切入拿 First PR。
  - **A 级（85 个）**：社区高度活跃、有完善 `CONTRIBUTING.md`、Open Issues/PRs 吞吐大，适合按模块/新模型/Bug 修复切入。
  - **B 级（47 个）**：有一定活跃度，适合围绕特定需求、文档或集成类 Issue 提交。
  - **C 级（16 个）**：偏底层核函数（如 `FlashMLA`、`DeepGEMM`）或已关闭 Issues（如 `DeepInfer`），适合深度学习源码后提性能优化 PR 或高质量问题报告。

## 下一步行动建议

1. **按技术栈锁定目标**：
   - **Go / K8s 云原生与推理网关方向**：`vllm-project/aibrix`、`llm-d/llm-d`、`kserve/kserve`、`volcano-sh/volcano`、`Project-HAMi/HAMi`、`kubeai-project/kubeai`、`higress-group/higress`、`ollama/ollama`、`looplj/axonhub`、`theagentrouter/agent-router`
   - **Python 推理与系统方向**：`vllm-project/vllm`、`vllm-project/production-stack`、`sgl-project/sglang` (HiCache)、`LMCache/LMCache`、`exo-explore/exo`、`gpustack/gpustack`、`ModelTC/LightLLM`、`thu-pacman/chitu`、`NVIDIA/Model-Optimizer`
   - **C++ / CUDA / Rust / Mojo 高性能推理方向**：`kvcache-ai/Mooncake`、`ggml-org/llama.cpp`、`ai-dynamo/dynamo`、`modular/modular`、`huggingface/candle`、`huggingface/text-embeddings-inference`、`mlc-ai/xgrammar`、`NVIDIA/cutlass`、`flashinfer-ai/flashinfer`、`ml-explore/mlx`
   - **TypeScript 全栈 / Coding Agent 方向**：`mlc-ai/web-llm`、`QwenLM/qwen-code`、`MoonshotAI/kimi-code`、`google-gemini/gemini-cli`、`cline/cline`、`CherryHQ/cherry-studio`
2. **批量扫描精选项目中的可做 Issue**：基于 `projects.json` 筛选 S/A 级项目，拉取近期 `bug` / `good first issue` / `help wanted` / 无 Assignee 的 Issue 进行源码定位与复现。

## 跟踪分支同步与 REST API 兜底脚本

- **本仓库同步规范**：更新 `pr_tracker.json` / `pr_tracker.md` 时，统一使用非主分支 `chore/pr-tracker-sync` 推送并经 Pull Request（`--merge` 保留分支）合入 `main`，避免在受限环境中直接 `git push` 到 `main` 触发 `HTTP 403`。
- **[scripts/github_api_pr.py](scripts/github_api_pr.py)**：基于 `GITHUB_PR_TOKEN` 调用 GitHub REST API 的轻量兜底工具，支持：
  - `ensure-fork`：检查或创建 `jackgogo360` 账号下的 Fork（支持 `--all-branches`）；
  - `push-commit`：同步 Fork 默认分支后，通过 Git Data API 将本地签名提交同步到远端特性分支；
  - `open-pr` / `merge-pr`：在 GraphQL 或 `git push` 受限场景下通过 REST API 创建、复用或合并 PR。

