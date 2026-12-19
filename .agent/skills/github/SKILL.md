---
name: github
description: 當使用者要求在 GitHub 建立 issue 時使用。
---

# 建立 GitHub Issue

## 步驟

1. 根據使用者提供的資訊整理 issue 標題和內容，不要自行編造使用者沒說過的細節。
2. 執行：`uv run python .agent/skills/github/scripts/create_issue.py --title "標題" --body "內容"`
3. 把腳本印出的 issue 網址回報給使用者。

## 規則

- 一次只建立一個 issue。
- 不要建立、修改或刪除 issue 以外的任何東西。
