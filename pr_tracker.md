# PR 跟踪档案（PR Tracker）

> 最后更新时间：`2026-12-18`｜维护脚本/数据：[pr_tracker.json](pr_tracker.json)

## 一、总览表

| ID | 上游仓库 | 关联 Issue | Fork 分支 | 一键发起 PR / Compare 链接 | 上游 PR 链接 | 当前状态 | Commit |
|---|---|---|---|---|---|---|---|
| PR-01 | [xorbitsai/inference](https://github.com/xorbitsai/inference) | [#6545](https://github.com/xorbitsai/inference/issues/6545) | [jackgogo360/inference (`fix/rerank-top-n-validation`)](https://github.com/jackgogo360/inference/tree/fix/rerank-top-n-validation) | [Compare & Create PR](https://github.com/xorbitsai/inference/compare/main...jackgogo360:inference:fix/rerank-top-n-validation?expand=1) | 待在网页点击创建 | `Pushed / 待提交上游 PR` | `1a1003f` |
| PR-02 | [InternLM/lmdeploy](https://github.com/InternLM/lmdeploy) | [#5349](https://github.com/InternLM/lmdeploy/issues/5349) | [jackgogo360/lmdeploy (`fix/anthropic-tool-choice-none`)](https://github.com/jackgogo360/lmdeploy/tree/fix/anthropic-tool-choice-none) | [Compare & Create PR](https://github.com/InternLM/lmdeploy/compare/main...jackgogo360:lmdeploy:fix/anthropic-tool-choice-none?expand=1) | 待在网页点击创建 | `Pushed / 待提交上游 PR` | `623b484` |

---

## 二、PR 详细信息与上下文

### PR-01：`xorbitsai/inference` — 修复 `/v1/rerank` 负数 `top_n` 校验缺失

- **上游仓库**：https://github.com/xorbitsai/inference
- **关联 Issue**：[#6545 - Rerank endpoint silently accepts negative top_n and returns wrong number of results](https://github.com/xorbitsai/inference/issues/6545)
- **Fork 仓库**：https://github.com/jackgogo360/inference
- **分支链接**：https://github.com/jackgogo360/inference/tree/fix/rerank-top-n-validation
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
- [ ] 在 GitHub 网页点击提交 PR 并回填 PR 编号与链接
- [ ] 关注 GitHub Actions CI（`pre-commit` 与 Linux 非 GPU 测试）是否全绿
- [ ] 响应 Reviewer 意见；合入后视情况清理 `jackgogo360/inference` Fork

---

### PR-02：`InternLM/lmdeploy` — Anthropic `/v1/messages` 支持 `tool_choice="none"` / `{"type": "none"}`

- **上游仓库**：https://github.com/InternLM/lmdeploy
- **关联 Issue**：[#5349 - Anthropic /v1/messages rejects tool_choice type none](https://github.com/InternLM/lmdeploy/issues/5349)
- **Fork 仓库**：https://github.com/jackgogo360/lmdeploy
- **分支链接**：https://github.com/jackgogo360/lmdeploy/tree/fix/anthropic-tool-choice-none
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
- [ ] 在 GitHub 网页点击提交 PR 并回填 PR 编号与链接
- [ ] 关注 CI（`lint.yml`、`unit_test.yml`）执行结果
- [ ] 响应 Reviewer 意见；合入后视情况清理 `jackgogo360/lmdeploy` Fork
