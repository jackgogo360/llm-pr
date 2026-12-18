# PR 跟踪档案（PR Tracker）

> 最后更新时间：`2026-12-18`｜维护脚本/数据：[pr_tracker.json](pr_tracker.json)

## 一、总览表

| ID | 上游仓库 | 关联 Issue | Fork 分支 | 一键发起 PR / Compare 链接 | 上游 PR 链接 | 当前状态 | Commit |
|---|---|---|---|---|---|---|---|
| PR-01 | [xorbitsai/inference](https://github.com/xorbitsai/inference) | [#6545](https://github.com/xorbitsai/inference/issues/6545) | [jackgogo360/inference (`fix/rerank-top-n-validation`)](https://github.com/jackgogo360/inference/tree/fix/rerank-top-n-validation) | [Compare](https://github.com/xorbitsai/inference/compare/main...jackgogo360:inference:fix/rerank-top-n-validation?expand=1) | [#6563](https://github.com/xorbitsai/inference/pull/6563) | `Open` | `1a1003f` |
| PR-02 | [InternLM/lmdeploy](https://github.com/InternLM/lmdeploy) | [#5349](https://github.com/InternLM/lmdeploy/issues/5349) | [jackgogo360/lmdeploy (`fix/anthropic-tool-choice-none`)](https://github.com/jackgogo360/lmdeploy/tree/fix/anthropic-tool-choice-none) | [Compare](https://github.com/InternLM/lmdeploy/compare/main...jackgogo360:lmdeploy:fix/anthropic-tool-choice-none?expand=1) | [#5375](https://github.com/InternLM/lmdeploy/pull/5375) | `Open` | `623b484` |
| PR-03 | [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | [#4894](https://github.com/EleutherAI/lm-evaluation-harness/issues/4894) | [jackgogo360/lm-evaluation-harness (`fix/afrimgsm-group-metric`)](https://github.com/jackgogo360/lm-evaluation-harness/tree/fix/afrimgsm-group-metric) | [Compare](https://github.com/EleutherAI/lm-evaluation-harness/compare/main...jackgogo360:lm-evaluation-harness:fix/afrimgsm-group-metric?expand=1) | [#4895](https://github.com/EleutherAI/lm-evaluation-harness/pull/4895) | `Open` | `3f52a39` |
| PR-04 | [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code) | [#6570](https://github.com/MoonshotAI/kimi-code/issues/6570) | [jackgogo360/kimi-code (`fix/custom-registry-provider-display-name`)](https://github.com/jackgogo360/kimi-code/tree/fix/custom-registry-provider-display-name) | [Compare](https://github.com/MoonshotAI/kimi-code/compare/main...jackgogo360:kimi-code:fix/custom-registry-provider-display-name?expand=1) | [#6585](https://github.com/MoonshotAI/kimi-code/pull/6585) | `Open` | `2593269` |
| PR-05 | [MoonshotAI/MoonEP](https://github.com/MoonshotAI/MoonEP) | [#19](https://github.com/MoonshotAI/MoonEP/issues/19) | [jackgogo360/MoonEP (`fix/readme-weight-contract-and-routing-seed`)](https://github.com/jackgogo360/MoonEP/tree/fix/readme-weight-contract-and-routing-seed) | [Compare](https://github.com/MoonshotAI/MoonEP/compare/master...jackgogo360:MoonEP:fix/readme-weight-contract-and-routing-seed?expand=1) | [#45](https://github.com/MoonshotAI/MoonEP/pull/45) | `Open` | `d3f1fa6` |
| PR-06 | [modelscope/evalscope](https://github.com/modelscope/evalscope) | [#2514](https://github.com/modelscope/evalscope/issues/2514) | [jackgogo360/evalscope (`fix/perf-python311-warning-and-docs`)](https://github.com/jackgogo360/evalscope/tree/fix/perf-python311-warning-and-docs) | [Compare](https://github.com/modelscope/evalscope/compare/main...jackgogo360:evalscope:fix/perf-python311-warning-and-docs?expand=1) | [#2525](https://github.com/modelscope/evalscope/pull/2525) | `Open` | `a4de7c7` |
| PR-07 | [Tencent-Hunyuan/UniRL](https://github.com/Tencent-Hunyuan/UniRL) | [#709](https://github.com/Tencent-Hunyuan/UniRL/issues/709) | [jackgogo360/UniRL (`fix/reward-service-security-hardening`)](https://github.com/jackgogo360/UniRL/tree/fix/reward-service-security-hardening) | [Compare](https://github.com/Tencent-Hunyuan/UniRL/compare/main...jackgogo360:UniRL:fix/reward-service-security-hardening?expand=1) | [#723](https://github.com/Tencent-Hunyuan/UniRL/pull/723) | `Open` | `a87508e` |

---

## 二、PR 详细信息与上下文

### PR-01：`xorbitsai/inference` — 修复 `/v1/rerank` 负数 `top_n` 校验缺失

- **上游仓库**：https://github.com/xorbitsai/inference
- **关联 Issue**：[#6545 - Rerank endpoint silently accepts negative top_n and returns wrong number of results](https://github.com/xorbitsai/inference/issues/6545)
- **Fork 仓库**：https://github.com/jackgogo360/inference
- **分支链接**：https://github.com/jackgogo360/inference/tree/fix/rerank-top-n-validation
- **上游 PR 链接**：https://github.com/xorbitsai/inference/pull/6563
- **提交 PR 链接**：https://github.com/xorbitsai/inference/compare/main...jackgogo360:inference:fix/rerank-top-n-validation?expand=1
- **Commit SHA**：`1a1003f0b61b68232e6d8c8fa8ec4ffbbfd0cdde`

#### 问题背景与根因
- `POST /v1/rerank` 在收到 `top_n = -1` 或 `-2` 等负数时，没有在请求校验阶段拦截，而是返回 `HTTP 200` 并直接把 `top_n` 传入 Python 列表切片 `[:top_n]`（在 `xinference/model/rerank/sentence_transformers/core.py`、`vllm/core.py`、`llama_cpp/core.py` 中均是直接切片），导致从末尾截取而静默丢弃最低分文档。
- 根因：`xinference/api/schemas/requests.py` 第 58 行的 `RerankRequest.top_n` 定义为 `Optional[int] = None`，缺少非负约束。`xinference/api/restful_api.py` 第 5268 行调用 `RerankRequest.parse_obj(payload)`，加上 `ge=0` 后 Pydantic 校验会抛出 `ValueError` 并由接口统一返回 `HTTP 400`。

#### 修改内容
- `xinference/api/schemas/requests.py`：将 `RerankRequest.top_n` 修改为 `Optional[int] = Field(default=None, ge=0)`。
- `xinference/api/tests/test_non_llm_request_validation.py`：新增 `test_rerank_rejects_negative_top_n_before_model_dispatch`（验证 `-1, -2, -100` 返回 `400` 且不触发 `require_model`）与 `test_rerank_accepts_non_negative_top_n`（验证 `None, 0, 1` 正常透传）。

#### 验证结果
- `pytest xinference/api/tests/test_non_llm_request_validation.py -k "rerank" -q`：**45 passed**
- `pytest xinference/core/tests/test_restful_api.py -k "rerank" -q`：**1 passed**
- `ruff check` & `mypy`：**通过**

#### 建议 PR 标题与正文
- **Title**: `fix(rerank): reject negative top_n in RerankRequest schema`
- **Body**:
```markdown
## Summary

Fixes #6545.

`RerankRequest.top_n` previously had no lower-bound constraint (`Optional[int] = None`), allowing negative values such as `-1` to pass request validation and slice the reranked results list from the end instead of returning a `400` validation error.

## Changes

- **`xinference/api/schemas/requests.py`**: Constrain `RerankRequest.top_n` with `Field(default=None, ge=0)` so negative integers are rejected with HTTP `400` before model dispatch, while `None`, `0`, and positive integers continue to work as before.
- **`xinference/api/tests/test_non_llm_request_validation.py`**: Add parametrized validation tests covering negative `top_n` (`-1`, `-2`, `-100`) rejection before `require_model` and non-negative `top_n` (`None`, `0`, `1`) pass-through.

## Verification

- `pytest xinference/api/tests/test_non_llm_request_validation.py -k "rerank" -q` (45 passed)
- `pytest xinference/core/tests/test_restful_api.py -k "rerank" -q` (1 passed)
- `ruff check` & `mypy` on modified files passed
```

#### 后续跟踪事项
- [x] 已提交上游 PR：https://github.com/xorbitsai/inference/pull/6563
- [ ] 关注 GitHub Actions CI（`pre-commit` 与 Linux 非 GPU 测试）是否全绿
- [ ] 响应 Reviewer 意见；合入后视情况清理 `jackgogo360/inference` Fork

---

### PR-02：`InternLM/lmdeploy` — Anthropic `/v1/messages` 支持 `tool_choice="none"` / `{"type": "none"}`

- **上游仓库**：https://github.com/InternLM/lmdeploy
- **关联 Issue**：[#5349 - Anthropic /v1/messages rejects tool_choice type none](https://github.com/InternLM/lmdeploy/issues/5349)
- **Fork 仓库**：https://github.com/jackgogo360/lmdeploy
- **分支链接**：https://github.com/jackgogo360/lmdeploy/tree/fix/anthropic-tool-choice-none
- **上游 PR 链接**：https://github.com/InternLM/lmdeploy/pull/5375
- **提交 PR 链接**：https://github.com/InternLM/lmdeploy/compare/main...jackgogo360:lmdeploy:fix/anthropic-tool-choice-none?expand=1
- **Commit SHA**：`623b484d19f3cd5758d0c97d8c0bd8adf3acadf7`

#### 问题背景、根因与范围控制
- Anthropic `/v1/messages` 接口合法参数包含 `tool_choice={"type": "none"}`（以及字符串 `'none'`），表示本次请求禁用工具调用。
- 此前 `lmdeploy/serve/anthropic/protocol.py` 仅定义了 `Auto`/`Any`/`Tool` 三种参数模型，导致 `{"type": "none"}` 直接报 `422` 校验错误；同时 `adapter.py` 中 `normalize_tool_choice` 会把未知对象 fallback 成 `'auto'`，且 `validation.py` 在传入 `tools` 时即使 `tool_choice` 为 `none` 也强制校验 `--tool-call-parser`。
- 下游 `lmdeploy/serve/core/chat_runner.py` 与 `response_parser.py` 早已支持 `tool_choice == 'none'`（OpenAI `/v1/chat/completions` 与 `/v1/responses` 均已跳过 parser 校验）。
- **范围控制说明**：Issue `#5349` 中提到的另一个字段 `disable_parallel_tool_use` 已有开放中的 PR [#5130](https://github.com/InternLM/lmdeploy/pull/5130) 处理，本 PR 刻意聚焦在 `tool_choice='none'` / `{'type': 'none'}` 以避免冲突。

#### 修改内容
- `lmdeploy/serve/anthropic/protocol.py`：新增 `ToolChoiceNoneParam` 并加入 `ToolChoiceParam` 及 `MessagesRequest.tool_choice` 联合类型（支持 `'none'` 与 `{'type': 'none'}`）。
- `lmdeploy/serve/anthropic/adapter.py`：`normalize_tool_choice` 识别 `tool_choice.type == 'none'` 并返回 `'none'`。
- `lmdeploy/serve/anthropic/endpoints/validation.py`：新增 `_is_tool_choice_none`，当 `tool_choice` 为 `none` 时跳过 `--tool-call-parser` 限制。
- `tests/test_lmdeploy/serve/anthropic/test_endpoints.py`：新增 `test_messages_none_tool_choice_allows_without_tool_parser` 与 `test_normalize_tool_choice_supports_none`。

#### 验证结果
- `pytest tests/test_lmdeploy/serve/anthropic/ -q`：**228 passed**
- `ruff check`：**All checks passed**

#### 建议 PR 标题与正文
- **Title**: `fix(anthropic): support tool_choice='none' in /v1/messages`
- **Body**:
```markdown
## Motivation

Addresses the `tool_choice="none"` / `{"type": "none"}` gap reported in #5349 (keeping `disable_parallel_tool_use` out of scope here since #5130 already targets it).

Currently, the Anthropic `/v1/messages` layer only models `auto`, `any`, and `tool` for `tool_choice`, so `tool_choice={"type": "none"}` (or `"none"`) fails request validation with 422, `normalize_tool_choice` falls back to `'auto'`, and endpoint validation requires `--tool-call-parser` even when tool calls are disabled via `none`.

## Modification

- **`lmdeploy/serve/anthropic/protocol.py`**: Add `ToolChoiceNoneParam` (`type: Literal['none'] = 'none'`) to `ToolChoiceParam` and accept `'none'` in `MessagesRequest.tool_choice`.
- **`lmdeploy/serve/anthropic/adapter.py`**: Map `tool_choice.type == 'none'` to `'none'` in `normalize_tool_choice`.
- **`lmdeploy/serve/anthropic/endpoints/validation.py`**: Add `_is_tool_choice_none` and skip the `--tool-call-parser` requirement when `tool_choice` is `none` (matching OpenAI `/v1/chat/completions` and `/v1/responses`).
- **`tests/test_lmdeploy/serve/anthropic/test_endpoints.py`**: Add unit tests for `tool_choice='none'` and `{'type': 'none'}` validation (with and without `tools` and without a tool parser) and `normalize_tool_choice`.

## Checklist

1. Pre-commit / `ruff check` run on modified files — all checks passed.
2. Covered by unit tests (`pytest tests/test_lmdeploy/serve/anthropic/` — 228 passed).
```

#### 后续跟踪事项
- [x] 已提交上游 PR：https://github.com/InternLM/lmdeploy/pull/5375
- [ ] 关注 CI（`lint.yml`、`unit_test.yml`）执行结果
- [ ] 响应 Reviewer 意见；合入后视情况清理 `jackgogo360/lmdeploy` Fork

---

### PR-03：`EleutherAI/lm-evaluation-harness` — 修复 `afrimgsm` group 聚合指标名不匹配

- **上游仓库**：https://github.com/EleutherAI/lm-evaluation-harness
- **关联 Issue**：[#4894 - afrimgsm groups aggregate acc, but their tasks only report exact_match](https://github.com/EleutherAI/lm-evaluation-harness/issues/4894)
- **Fork 仓库**：https://github.com/jackgogo360/lm-evaluation-harness
- **分支链接**：https://github.com/jackgogo360/lm-evaluation-harness/tree/fix/afrimgsm-group-metric
- **上游 PR 链接**：https://github.com/EleutherAI/lm-evaluation-harness/pull/4895
- **Commit SHA**：`3f52a39cfe3e72cac6fb10302f33b29b3456b4b8`

#### 问题背景与改动
- `afrimgsm`、`afrimgsm_cot`、`afrimgsm_tt`、`afrimgsm_tt_cot` 4 个 group 配置均设置 `metric: acc`，但底层语言子任务只报告 `exact_match`，导致 group 聚合指标丢失。
- 将 4 个 group YAML 的聚合指标改为 `exact_match`，并在 `tests/test_group.py` 新增 `TestAfrimgsmGroupMetrics` 单元测试。

#### 验证结果
- `pytest tests/test_group.py -q`：**57 passed**
- `ruff check tests/test_group.py`：**All checks passed**

#### 后续跟踪事项
- [x] 已提交上游 PR：https://github.com/EleutherAI/lm-evaluation-harness/pull/4895
- [ ] 关注 CI 与 Reviewer 反馈

---

### PR-04：`MoonshotAI/kimi-code` — 修复自定义 registry `name` 未写入 `displayName`

- **上游仓库**：https://github.com/MoonshotAI/kimi-code
- **关联 Issue**：[#6570 - 自定义 registry：api.json 的 name 字段被强校验但从未写入配置，UI 回退显示 provider id](https://github.com/MoonshotAI/kimi-code/issues/6570)
- **Fork 仓库**：https://github.com/jackgogo360/kimi-code
- **分支链接**：https://github.com/jackgogo360/kimi-code/tree/fix/custom-registry-provider-display-name
- **上游 PR 链接**：https://github.com/MoonshotAI/kimi-code/pull/6585
- **Commit SHA**：`2593269fffbec101cfede6de9399e8dd42bd44b8`

#### 问题背景与改动
- `applyCustomRegistryProvider` 在写入 `config.toml` 的 `providers.<id>` 时未保存已校验的 `entry.name`。
- 在 `packages/account/src/custom-registry.ts` 中保留非空已有 `displayName`，否则将 `entry.name` 写入 `providerRecord['displayName']`，并同步更新 `custom-registry.test.ts` 与 `refreshProviderModels.test.ts`。

#### 验证结果
- `vitest run --root packages/account`：**24 test files passed (461 passed / 1 skipped)**
- `@moonshot-ai/kimi-code-account` `typecheck`：**通过**
- `oxlint`：**0 warnings, 0 errors**

#### 后续跟踪事项
- [x] 已提交上游 PR：https://github.com/MoonshotAI/kimi-code/pull/6585
- [ ] 关注 CI 与 Reviewer 反馈

---

### PR-05：`MoonshotAI/MoonEP` — 补充权重维度 128 对齐契约与修复测试共享随机种子

- **上游仓库**：https://github.com/MoonshotAI/MoonEP
- **关联 Issue**：[#19 - Docs vs code: README weight contract omits the H/H' multiple-of-128 rule; test generator docstring contradicts its own seeding](https://github.com/MoonshotAI/MoonEP/issues/19)
- **Fork 仓库**：https://github.com/jackgogo360/MoonEP
- **分支链接**：https://github.com/jackgogo360/MoonEP/tree/fix/readme-weight-contract-and-routing-seed
- **上游 PR 链接**：https://github.com/MoonshotAI/MoonEP/pull/45
- **Commit SHA**：`d3f1fa6c35993a387bc9046a197c90a6b42da292`

#### 问题背景与改动
- `README.md` 补充 `H` 与 `H'` 均须为 `128` 倍数的约束说明；修复 `tests/generate_topk_routing.py` 将 balanced round-robin 置换生成器从 `g_local` 改为 `g_shared`，并新增 `tests/test_generate_topk_routing.py` 测试。

#### 验证结果
- `pytest tests/test_generate_topk_routing.py -q`：**1 passed**

#### 后续跟踪事项
- [x] 已提交上游 PR：https://github.com/MoonshotAI/MoonEP/pull/45
- [ ] 关注 CI 与 Reviewer 反馈

---

### PR-06：`modelscope/evalscope` — Python < 3.12 高并发 TTFT 告警与文档推荐 3.12+

- **上游仓库**：https://github.com/modelscope/evalscope
- **关联 Issue**：[#2514 - [Bug] perf: TTFT is too high on Python 3.11 at high concurrency](https://github.com/modelscope/evalscope/issues/2514)
- **Fork 仓库**：https://github.com/jackgogo360/evalscope
- **分支链接**：https://github.com/jackgogo360/evalscope/tree/fix/perf-python311-warning-and-docs
- **上游 PR 链接**：https://github.com/modelscope/evalscope/pull/2525
- **Commit SHA**：`a4de7c7e14f39b512306f603cbba6d3418eba619`

#### 问题背景与改动
- 在 `evalscope/perf/main.py` 新增 `_warn_if_python_below_312_high_concurrency`（覆盖并发、open-loop 与 SLA 模式）并在 `run_perf_benchmark` 中触发告警；更新中英文 `installation.md` 与 `stress_test/quick_start.md` 推荐使用 Python 3.12+；新增 `tests/perf/test_python_version_warning.py`。

#### 验证结果
- `pytest tests/perf/test_python_version_warning.py tests/perf/test_arguments_validation.py tests/perf/test_http_client_trust_env.py tests/perf/test_percentile_metrics.py tests/perf/test_run_statistics.py -q`：**58 passed**
- `ruff check`：**All checks passed**

#### 后续跟踪事项
- [x] 已提交上游 PR：https://github.com/modelscope/evalscope/pull/2525
- [ ] 关注 CI 与 Reviewer 反馈

---

### PR-07：`Tencent-Hunyuan/UniRL` — `unirl-reward-service` 鉴权与路径安全加固

- **上游仓库**：https://github.com/Tencent-Hunyuan/UniRL
- **关联 Issue**：[#709 - [Security] reward_service: no authentication on any endpoint — open GPU compute, remote shutdown, path disclosure](https://github.com/Tencent-Hunyuan/UniRL/issues/709)
- **Fork 仓库**：https://github.com/jackgogo360/UniRL
- **分支链接**：https://github.com/jackgogo360/UniRL/tree/fix/reward-service-security-hardening
- **上游 PR 链接**：https://github.com/Tencent-Hunyuan/UniRL/pull/723
- **Commit SHA**：`a87508ee3b8e8c847970754b70d4c6286a9389b9`

#### 问题背景与改动
- `ServerCfg.host` 与 `load_config` 默认绑定收紧为 `127.0.0.1`，禁止无显式 Token 时绑定非回环地址；在 `server.py` 与 `direct_server.py` 所有路由强制校验 Bearer Token（`hmac.compare_digest`），并联动 `ManagedScorerProcessBackend`、`RemoteRewardBackend` 与 `RewardClient`；脱敏 HTTP 与 score 错误详情，并用白名单与统一错误收敛 `video_path` 探测面；新增 `unirl-reward-service/tests/test_security_hardening.py`。

#### 验证结果
- `pytest unirl-reward-service/tests/test_security_hardening.py -q`：**6 passed**
- `ruff check`（10 个改动/新增文件）：**All checks passed**

#### 后续跟踪事项
- [x] 已提交上游 PR：https://github.com/Tencent-Hunyuan/UniRL/pull/723
- [ ] 关注 CI 与 Reviewer 反馈
