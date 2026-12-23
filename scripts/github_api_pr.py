#!/usr/bin/env python3
"""Fallback GitHub REST API helper for forks, branch commits, PRs, and merges."""

from __future__ import annotations

import argparse
import base64
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any


def _token() -> str:
    token = os.environ.get("GITHUB_PR_TOKEN")
    if not token:
        raise SystemExit("GITHUB_PR_TOKEN is not set in the environment")
    return token


def api(method: str, path: str, body: dict[str, Any] | None = None) -> tuple[int, Any]:
    url = f"https://api.github.com{path}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {_token()}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "llm-pr-github-api",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, (json.loads(raw) if raw else None)
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} {method} {path}: {raw[:800]}") from exc


def _git(repo_dir: str, *args: str, text: bool = True) -> Any:
    res = subprocess.run(
        ["git", "-C", repo_dir, *args],
        capture_output=True,
        text=text,
        check=False,
    )
    if res.returncode != 0:
        err = res.stderr if text else res.stderr.decode("utf-8", errors="replace")
        raise RuntimeError(f"git {' '.join(args)} failed: {err.strip()}")
    return res.stdout


def ensure_fork(upstream: str, fork_owner: str, default_branch_only: bool = True, wait_s: int = 30) -> str:
    _, repo_name = upstream.split("/", 1)
    fork_full = f"{fork_owner}/{repo_name}"
    if fork_full.lower() == upstream.lower():
        return fork_full

    try:
        _, existing = api("GET", f"/repos/{fork_full}")
        parent = (existing.get("parent") or {}).get("full_name", "")
        if existing.get("fork") and parent.lower() == upstream.lower():
            return existing["full_name"]
        raise RuntimeError(
            f"Repository {fork_full} already exists but is not a fork of {upstream} (parent={parent!r})"
        )
    except RuntimeError as exc:
        if "HTTP 404" not in str(exc):
            raise

    payload: dict[str, Any] = {}
    if default_branch_only:
        payload["default_branch_only"] = True
    _, created = api("POST", f"/repos/{upstream}/forks", payload)
    fork_full = created["full_name"]

    deadline = time.monotonic() + wait_s
    while time.monotonic() < deadline:
        try:
            _, info = api("GET", f"/repos/{fork_full}")
            default_branch = info.get("default_branch")
            if default_branch:
                api("GET", f"/repos/{fork_full}/git/ref/heads/{urllib.parse.quote(default_branch, safe='')}")
                return fork_full
        except RuntimeError:
            time.sleep(2)
    return fork_full


def _sync_fork_base(target_repo: str, upstream: str, base_branch: str) -> str:
    q_base = urllib.parse.quote(base_branch, safe="")
    if target_repo.lower() != upstream.lower():
        try:
            api("POST", f"/repos/{target_repo}/merge-upstream", {"branch": base_branch})
        except RuntimeError as exc:
            # 409/422 can occur if fork already matches or diverged; verify ref below.
            if "HTTP 409" not in str(exc) and "HTTP 422" not in str(exc):
                raise
    _, ref = api("GET", f"/repos/{target_repo}/git/ref/heads/{q_base}")
    return ref["object"]["sha"]


def _collect_git_changes(repo_dir: str, base_ref: str, commit_ref: str) -> list[dict[str, Any]]:
    raw_status = _git(repo_dir, "diff", "--name-status", "-z", f"{base_ref}..{commit_ref}", text=False)
    tokens = [tok.decode("utf-8") for tok in raw_status.split(b"\x00") if tok]

    raw_modes = _git(repo_dir, "ls-tree", "-r", "-z", commit_ref, text=False)
    modes: dict[str, str] = {}
    for entry in raw_modes.split(b"\x00"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        mode = meta.split(b" ", 2)[0].decode("utf-8")
        modes[path.decode("utf-8")] = mode

    changes: list[dict[str, Any]] = []
    i = 0
    while i < len(tokens):
        status = tokens[i]
        i += 1
        code = status[0]
        if code in ("R", "C"):
            old_path = tokens[i]
            new_path = tokens[i + 1]
            i += 2
            if code == "R":
                changes.append({"op": "D", "path": old_path})
            changes.append({"op": "M", "path": new_path, "mode": modes.get(new_path, "100644")})
        else:
            path = tokens[i]
            i += 1
            if code == "D":
                changes.append({"op": "D", "path": path})
            else:
                changes.append({"op": "M", "path": path, "mode": modes.get(path, "100644")})
    return changes


def push_commit_via_api(
    repo_dir: str,
    upstream: str,
    base_branch: str,
    head_branch: str,
    fork_owner: str = "jackgogo360",
    local_base_ref: str | None = None,
    commit_ref: str = "HEAD",
    force: bool = False,
) -> str:
    target_repo = ensure_fork(upstream, fork_owner)
    remote_base_sha = _sync_fork_base(target_repo, upstream, base_branch)

    if local_base_ref is None:
        for candidate in (f"upstream/{base_branch}", f"origin/{base_branch}"):
            res = subprocess.run(
                ["git", "-C", repo_dir, "merge-base", candidate, commit_ref],
                capture_output=True,
                text=True,
                check=False,
            )
            if res.returncode == 0 and res.stdout.strip():
                local_base_ref = res.stdout.strip()
                break
        if local_base_ref is None:
            res = subprocess.run(
                ["git", "-C", repo_dir, "rev-parse", "--verify", "--quiet", f"{commit_ref}~1"],
                capture_output=True,
                text=True,
                check=False,
            )
            if res.returncode == 0 and res.stdout.strip():
                local_base_ref = res.stdout.strip()
        if local_base_ref is None:
            raise RuntimeError("Could not determine local base ref; pass --local-base-ref explicitly")

    changes = _collect_git_changes(repo_dir, local_base_ref, commit_ref)
    if not changes:
        raise RuntimeError(f"No file changes found between {local_base_ref} and {commit_ref}")

    author_name = _git(repo_dir, "log", "-1", "--format=%an", commit_ref).strip()
    author_email = _git(repo_dir, "log", "-1", "--format=%ae", commit_ref).strip()
    commit_msg = _git(repo_dir, "log", "-1", "--format=%B", commit_ref).rstrip("\n")

    # Determine parent commit on remote target branch if updating an existing branch.
    parent_sha = remote_base_sha
    q_head = urllib.parse.quote(head_branch, safe="")
    branch_exists = False
    try:
        _, existing_ref = api("GET", f"/repos/{target_repo}/git/ref/heads/{q_head}")
        branch_exists = True
        if not force:
            parent_sha = existing_ref["object"]["sha"]
    except RuntimeError as exc:
        if "HTTP 404" not in str(exc):
            raise

    _, base_commit = api("GET", f"/repos/{target_repo}/git/commits/{parent_sha}")
    base_tree_sha = base_commit["tree"]["sha"]

    tree_entries: list[dict[str, Any]] = []
    for ch in changes:
        if ch["op"] == "D":
            tree_entries.append({"path": ch["path"], "mode": "100644", "type": "blob", "sha": None})
            continue
        raw_bytes = _git(repo_dir, "show", f"{commit_ref}:{ch['path']}", text=False)
        b64 = base64.b64encode(raw_bytes).decode("ascii")
        _, blob = api("POST", f"/repos/{target_repo}/git/blobs", {"content": b64, "encoding": "base64"})
        tree_entries.append(
            {
                "path": ch["path"],
                "mode": ch["mode"],
                "type": "blob",
                "sha": blob["sha"],
            }
        )

    _, new_tree = api("POST", f"/repos/{target_repo}/git/trees", {"base_tree": base_tree_sha, "tree": tree_entries})
    ident = {"name": author_name, "email": author_email}
    _, new_commit = api(
        "POST",
        f"/repos/{target_repo}/git/commits",
        {
            "message": commit_msg,
            "tree": new_tree["sha"],
            "parents": [parent_sha],
            "author": ident,
            "committer": ident,
        },
    )
    commit_sha = new_commit["sha"]

    if branch_exists:
        api("PATCH", f"/repos/{target_repo}/git/refs/heads/{q_head}", {"sha": commit_sha, "force": force})
    else:
        api("POST", f"/repos/{target_repo}/git/refs", {"ref": f"refs/heads/{head_branch}", "sha": commit_sha})

    return commit_sha


def open_pr(
    upstream: str,
    base_branch: str,
    head_branch: str,
    title: str,
    body: str,
    fork_owner: str = "jackgogo360",
    draft: bool = False,
) -> dict[str, Any]:
    head_spec = f"{fork_owner}:{head_branch}"
    q = urllib.parse.urlencode({"state": "open", "head": head_spec, "base": base_branch})
    _, existing = api("GET", f"/repos/{upstream}/pulls?{q}")
    if existing:
        return existing[0]
    _, pr = api(
        "POST",
        f"/repos/{upstream}/pulls",
        {
            "title": title,
            "body": body,
            "head": head_spec,
            "base": base_branch,
            "draft": draft,
        },
    )
    return pr


def merge_pr(repo: str, pr_number: int, method: str = "merge") -> dict[str, Any]:
    _, res = api("PUT", f"/repos/{repo}/pulls/{pr_number}/merge", {"merge_method": method})
    return res


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_fork = sub.add_parser("ensure-fork", help="Ensure a fork exists under fork_owner")
    p_fork.add_argument("--upstream", required=True)
    p_fork.add_argument("--fork-owner", default="jackgogo360")
    p_fork.add_argument("--all-branches", action="store_true")

    p_push = sub.add_parser("push-commit", help="Sync fork base and push local commit via Git Data API")
    p_push.add_argument("--repo-dir", required=True)
    p_push.add_argument("--upstream", required=True)
    p_push.add_argument("--base", required=True)
    p_push.add_argument("--head", required=True)
    p_push.add_argument("--fork-owner", default="jackgogo360")
    p_push.add_argument("--local-base-ref", default=None)
    p_push.add_argument("--commit-ref", default="HEAD")
    p_push.add_argument("--force", action="store_true")

    p_pr = sub.add_parser("open-pr", help="Create or reuse an open PR via REST API")
    p_pr.add_argument("--upstream", required=True)
    p_pr.add_argument("--base", required=True)
    p_pr.add_argument("--head", required=True)
    p_pr.add_argument("--fork-owner", default="jackgogo360")
    p_pr.add_argument("--title", required=True)
    p_pr.add_argument("--body-file", required=True)
    p_pr.add_argument("--draft", action="store_true")

    p_merge = sub.add_parser("merge-pr", help="Merge an open PR via REST API")
    p_merge.add_argument("--repo", required=True)
    p_merge.add_argument("--pr", type=int, required=True)
    p_merge.add_argument("--method", choices=["merge", "squash", "rebase"], default="merge")

    args = parser.parse_args()
    if args.cmd == "ensure-fork":
        fork_full = ensure_fork(args.upstream, args.fork_owner, default_branch_only=not args.all_branches)
        print(json.dumps({"fork": fork_full}))
    elif args.cmd == "push-commit":
        sha = push_commit_via_api(
            repo_dir=args.repo_dir,
            upstream=args.upstream,
            base_branch=args.base,
            head_branch=args.head,
            fork_owner=args.fork_owner,
            local_base_ref=args.local_base_ref,
            commit_ref=args.commit_ref,
            force=args.force,
        )
        print(json.dumps({"commit_sha": sha}))
    elif args.cmd == "open-pr":
        with open(args.body_file, "r", encoding="utf-8") as fh:
            body = fh.read()
        pr = open_pr(
            upstream=args.upstream,
            base_branch=args.base,
            head_branch=args.head,
            title=args.title,
            body=body,
            fork_owner=args.fork_owner,
            draft=args.draft,
        )
        print(json.dumps({"pr_number": pr["number"], "pr_url": pr["html_url"]}))
    elif args.cmd == "merge-pr":
        res = merge_pr(args.repo, args.pr, method=args.method)
        print(json.dumps(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
