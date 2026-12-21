#!/usr/bin/env python3
"""
通过 GitHub REST API 同步 data/projects.json 中各项目的 Star 数与最近推送日期。
支持环境变量 GITHUB_TOKEN 以提高 API 速率限制。
"""

from __future__ import annotations

import datetime
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "projects.json"


def fetch_repo_info(repo: str, token: str | None) -> tuple[dict | None, str | None]:
    """返回 (repo_info, error_kind)，error_kind 可为 'unauthorized'、'rate_limit' 或 'other'。"""
    url = f"https://api.github.com/repos/{repo}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ai-video-hub-sync",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8")), None
    except urllib.error.HTTPError as exc:
        if exc.code == 401 and token:
            return None, "unauthorized"
        if exc.code == 403 and "rate limit" in str(exc).lower():
            return None, "rate_limit"
        print(f"⚠️  Failed to fetch {repo}: HTTP {exc.code} {exc.reason}")
        return None, "other"
    except urllib.error.URLError as exc:
        print(f"⚠️  Failed to fetch {repo}: {exc}")
        return None, "other"


def main():
    token = os.environ.get("GITHUB_TOKEN") or None
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    updated_count = 0
    for project in data["projects"]:
        repo = project.get("repo")
        if not repo:
            continue

        info, err = fetch_repo_info(repo, token)
        if err == "unauthorized":
            print("⚠️  GITHUB_TOKEN 返回 401（已失效或无权限），自动降级为匿名请求重试...")
            token = None
            info, err = fetch_repo_info(repo, None)

        if err == "rate_limit":
            print("⚠️  触发 GitHub 匿名 API 速率限制（HTTP 403），已保留已同步数据并提前结束。")
            break

        if not info:
            continue

        project["stars"] = info.get("stargazers_count")
        pushed_at = info.get("pushed_at")
        if pushed_at:
            project["last_pushed"] = pushed_at[:10]
        project["archived"] = bool(info.get("archived", False))
        updated_count += 1
        print(f"✓ {repo}: ⭐ {project['stars']} | pushed {project.get('last_pushed')}")

    if updated_count > 0:
        data["meta"]["updated_at"] = datetime.date.today().isoformat()
        DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n✅ Synced {updated_count}/{len(data['projects'])} repositories.")


if __name__ == "__main__":
    main()
