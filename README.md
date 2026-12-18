# llm-pr：大模型与 AI Agent 开源项目 PR / Issue 挖掘基地

本项目聚焦于在主流大模型基础设施、推理引擎、分布式系统、后训练/RL 框架、AI 编程助手与 Agent 开源项目中**发现真实可落地的 PR / Issue 机会并完成代码提交**。

## 收录清单与文件说明

- [projects.md](projects.md)：**129 个高价值开源项目完整分析清单**（全部验证 **Star > 1,000** 且处于非归档状态），按 6 大技术领域分类，附带 Stars、语言、协议、Open Issues/PRs、`good first issue` / `help wanted` 统计及 PR 切入建议。
- [projects.json](projects.json)：机器可读的结构化元数据文件，供后续自动化脚本扫描 Issue、筛选标签、跟踪项目活跃度使用。
- [projects.csv](projects.csv)：表格导出文件，方便按语言、Star 数、活跃度或 PR 评级过滤筛选。
- [pr_tracker.md](pr_tracker.md) / [pr_tracker.json](pr_tracker.json)：**PR 跟踪档案**，记录已修复分支、Compare/PR 链接、问题背景、根因分析、测试结果与后续状态。
- [opportunities/batch_01_top30.md](opportunities/batch_01_top30.md)：Batch 01（前 30 个推理引擎与底层算子项目）的 Issue 扫描报告。

## 覆盖范围（129 个项目）

1. **推理引擎与分布式服务（27 个）**：包含 `DeepInfer`、`Mooncake`、`llm-d`、`AIBrix`、`SGLang (含 HiCache)`、`vLLM`、`LMCache`、`Dynamo`、`NIXL`、`KTransformers`、`LMDeploy`、`llama.cpp`、`Ollama`、`TensorRT-LLM`、`MNN` 等。
2. **GPU 算子与底层系统（12 个）**：包含 DeepSeek `FlashMLA` / `DeepEP` / `DeepGEMM` / `3FS`、Moonshot `FlashKDA` / `MoonEP`、字节 `Triton-distributed`、`FlashAttention`、`FlashInfer`、`Triton`、`TileLang`、`FlagGems` 等。
3. **训练 / RL 后训练与评测（19 个）**：包含字节 `verl` / `verl-omni` / `VeOmni`、阿里 `ms-swift` / `evalscope`、蚂蚁 `AReaL`、智谱 `slime`、书生 `xtuner`、腾讯 `UniRL`、`LLaMA-Factory`、`Unsloth`、`TRL`、`lm-evaluation-harness`、`OpenCompass` 等。
4. **AI 编程 Agent 与 CLI（14 个）**：包含 `qwen-code`、`kimi-code`、`minimax-code`、`MiMo-Code`、`Step-Code`、腾讯 `LoopForge`、阿里 `open-code-review`、`OpenHands`、`Cline`、`Goose`、`Codex`、`Gemini CLI`、`OpenCode`、`Claude Code` 等。
5. **Agent 框架与平台（33 个）**：包含字节 `deer-flow` / `flowgram.ai` / `coze-loop` / `coze-studio`、阿里 `Qwen-Agent` / `AgentScope` / `page-agent` / `spring-ai-alibaba` / `skill-up`、腾讯 `BrowserSkill` / `teamai-cli`、Kimi `AgentENV`、智谱 `Open-AutoGLM`、面壁 `ChatDev`、`OpenClaw`、`Hermes Agent`、`LangChain`、`LangGraph`、`LlamaIndex`、`OpenAI Agents SDK`、`Google ADK`、`PydanticAI`、`Dify` 等。
6. **RAG / 记忆 / MCP 与网关可观测（24 个）**：包含火山 `OpenViking`、腾讯 `WeKnora`、阿里 `Higress` / `zvec`、面壁 `UltraRAG`、智源 `FlagEmbedding`、`MinerU`、`PaddleOCR`、`RAGFlow`、`FastGPT`、`LightRAG`、`Mem0`、`MCP SDK`、`LiteLLM`、`New API`、`Bifrost`、`Langfuse`、`Cherry Studio` 等。

## 筛选标准与实操策略

- **硬性门槛**：全部项目均经 GitHub API 实时校验，`Stars > 1,000` 且未归档（已剔除如 `UI-TARS-desktop`、`autogen`、`text-generation-inference`、`Roo-Code` 等已归档仓库）。
- **PR 评级说明**：
  - **S 级（21 个）**：具备较多 `good first issue` / `help wanted` 标签（如 `vllm-omni`、`higress`、`vllm-ascend`、`sglang`、`aibrix`、`LMCache`、`llm-d`、`OpenHands`、`cherry-studio` 等），最适合快速切入拿 First PR。
  - **A 级（55 个）**：社区高度活跃、有完善 `CONTRIBUTING.md`、Open Issues/PRs 吞吐大，适合按模块/新模型/Bug 修复切入。
  - **B 级（40 个）**：有一定活跃度，适合围绕特定需求、文档或集成类 Issue 提交。
  - **C 级（13 个）**：偏底层核函数（如 `FlashMLA`、`DeepGEMM`）或已关闭 Issues（如 `DeepInfer`），适合深度学习源码后提性能优化 PR 或高质量问题报告。

## 下一步行动建议

1. **按技术栈锁定目标**：
   - **Go / K8s 云原生方向**：`vllm-project/aibrix`、`llm-d/llm-d`、`higress-group/higress`、`ollama/ollama`、`Tencent/WeKnora`、`maximhq/bifrost`
   - **Python 推理与系统方向**：`vllm-project/vllm`、`vllm-project/vllm-omni`、`sgl-project/sglang` (HiCache)、`LMCache/LMCache`、`kvcache-ai/Mooncake`、`verl-project/verl`、`bytedance/deer-flow`
   - **C++ / CUDA / Rust 高性能方向**：`kvcache-ai/Mooncake`、`ggml-org/llama.cpp`、`ai-dynamo/dynamo`、`flashinfer-ai/flashinfer`、`aaif-goose/goose`
   - **TypeScript 全栈 / Coding Agent 方向**：`QwenLM/qwen-code`、`MoonshotAI/kimi-code`、`google-gemini/gemini-cli`、`cline/cline`、`CherryHQ/cherry-studio`
2. **批量扫描精选项目中的可做 Issue**：基于 `projects.json` 筛选 S/A 级项目，拉取近期 `bug` / `good first issue` / `help wanted` / 无 Assignee 的 Issue 进行源码定位与复现。
