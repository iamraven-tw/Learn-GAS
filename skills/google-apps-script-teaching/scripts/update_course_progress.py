#!/usr/bin/env python3
"""安全更新第二階段課程進度，不記錄私人 Google 資訊。"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path


ALLOWED_STATES = {
    "not_started",
    "local_ready",
    "awaiting_push_confirmation",
    "ui_validation",
    "blocked",
    "completed",
}
ALLOWED_TEMPLATE_STATES = {"pending", "validated"}
PROGRESS_RELATIVE_PATH = Path("docs/course-progress.md")
SCRIPT_PATH = Path(__file__).resolve()
REPOSITORY_ROOT = SCRIPT_PATH.parents[3]
PRIVATE_PATTERNS = (
    re.compile(r"https?://", re.IGNORECASE),
    re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"),
    re.compile(r"/Users/|[A-Za-z]:\\Users\\"),
    re.compile(
        r"\b(?:script|spreadsheet|form|folder|deployment)[ _-]?id\b",
        re.IGNORECASE,
    ),
    re.compile(r"\b(?:token|secret|private[_ -]?key|password)\b", re.IGNORECASE),
    re.compile(r"\b[A-Za-z0-9_-]{24,}\b"),
)


def validate_safe_text(label: str, value: str) -> str:
    """拒絕可能包含網址、私人 ID、Email、秘密或表格破壞字元的紀錄。"""
    normalized = value.strip()
    if not normalized:
        raise ValueError(f"{label}不可空白")
    if "\n" in normalized or "\r" in normalized or "|" in normalized:
        raise ValueError(f"{label}不可包含換行或直線符號")
    if any(pattern.search(normalized) for pattern in PRIVATE_PATTERNS):
        raise ValueError(f"{label}疑似包含私人資料或秘密，不會寫入")
    return normalized


def update_progress(
    destination: Path,
    lesson: int,
    status: str,
    local_version: str | None = None,
    remote_evidence: str | None = None,
    template_status: str | None = None,
    next_checkpoint: str | None = None,
    checked_date: str | None = None,
) -> bool:
    """更新一課狀態；內容相同時不重寫檔案。"""
    if not destination.is_absolute():
        raise ValueError("--destination 必須使用絕對路徑")
    if lesson < 1 or lesson > 8:
        raise ValueError("--lesson 必須介於 1 到 8")
    if status not in ALLOWED_STATES:
        raise ValueError(f"不支援的課程狀態：{status}")
    if (
        template_status is not None
        and template_status not in ALLOWED_TEMPLATE_STATES
    ):
        raise ValueError(f"不支援的模板狀態：{template_status}")

    destination_root = destination.resolve()
    try:
        destination_root.relative_to(REPOSITORY_ROOT.resolve())
    except ValueError:
        pass
    else:
        raise ValueError("學生專案不得位於 Learn-GAS 技能儲存庫內")

    progress_path = (destination_root / PROGRESS_RELATIVE_PATH).resolve()
    try:
        progress_path.relative_to(destination_root)
    except ValueError as error:
        raise ValueError("課程進度路徑超出學生專案") from error
    if not progress_path.is_file():
        raise FileNotFoundError(
            "找不到 docs/course-progress.md，請先具現化第二階段已驗收模板"
        )

    safe_local_version = (
        validate_safe_text("本機版本", local_version)
        if local_version is not None
        else None
    )
    safe_remote_evidence = (
        validate_safe_text("遠端證據", remote_evidence)
        if remote_evidence is not None
        else None
    )
    safe_next_checkpoint = (
        validate_safe_text("下一個檢查點", next_checkpoint)
        if next_checkpoint is not None
        else None
    )

    effective_date = checked_date or date.today().isoformat()
    try:
        date.fromisoformat(effective_date)
    except ValueError as error:
        raise ValueError("--checked-date 必須使用 YYYY-MM-DD") from error

    original = progress_path.read_text(encoding="utf-8")
    lines = original.splitlines()
    row_pattern = re.compile(rf"^\|\s*{lesson}\.\s")
    row_index = next(
        (index for index, line in enumerate(lines) if row_pattern.match(line)),
        None,
    )
    if row_index is None:
        raise ValueError(f"課程進度表找不到第 {lesson} 課")

    cells = [cell.strip() for cell in lines[row_index].split("|")]
    if len(cells) != 8 or cells[0] != "" or cells[-1] != "":
        raise ValueError(f"第 {lesson} 課進度列格式不正確")

    cells[2] = f"`{status}`"
    if safe_local_version is not None:
        cells[3] = safe_local_version
    if safe_remote_evidence is not None:
        cells[4] = safe_remote_evidence
    if template_status is not None:
        cells[5] = f"`{template_status}`"
    if safe_next_checkpoint is not None:
        cells[6] = safe_next_checkpoint
    lines[row_index] = "| " + " | ".join(cells[1:-1]) + " |"

    date_prefix = "- 最近檢查日期："
    date_index = next(
        (index for index, line in enumerate(lines) if line.startswith(date_prefix)),
        None,
    )
    if date_index is None:
        raise ValueError("課程進度缺少最近檢查日期")
    lines[date_index] = f"{date_prefix}{effective_date}"

    updated = "\n".join(lines) + ("\n" if original.endswith("\n") else "")
    if updated == original:
        return False
    progress_path.write_text(updated, encoding="utf-8")
    return True


def parse_args() -> argparse.Namespace:
    """解析 Agent 使用的受控課程進度更新參數。"""
    parser = argparse.ArgumentParser(
        description="更新活動報名與通知系統的非私人課程進度。"
    )
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--lesson", required=True, type=int)
    parser.add_argument("--status", required=True, choices=sorted(ALLOWED_STATES))
    parser.add_argument("--local-version")
    parser.add_argument("--remote-evidence")
    parser.add_argument("--template-status", choices=sorted(ALLOWED_TEMPLATE_STATES))
    parser.add_argument("--next-checkpoint")
    parser.add_argument("--checked-date")
    return parser.parse_args()


def main() -> int:
    """更新進度並輸出不含私人資料的繁體中文結果。"""
    args = parse_args()
    try:
        changed = update_progress(
            destination=args.destination,
            lesson=args.lesson,
            status=args.status,
            local_version=args.local_version,
            remote_evidence=args.remote_evidence,
            template_status=args.template_status,
            next_checkpoint=args.next_checkpoint,
            checked_date=args.checked_date,
        )
        action = "已更新" if changed else "略過"
        print(f"[成功] 課程進度{action}｜課次={args.lesson}｜狀態={args.status}")
        return 0
    except (FileNotFoundError, OSError, ValueError) as error:
        print(f"[失敗] 無法更新課程進度｜原因：{error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
