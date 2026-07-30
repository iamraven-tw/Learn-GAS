#!/usr/bin/env python3
"""將已驗收的教學模板安全複製到學生專案。"""

from __future__ import annotations

import argparse
import filecmp
import json
import re
import shutil
import sys
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve()
TEACHING_ROOT = SCRIPT_PATH.parents[1]
REPOSITORY_ROOT = SCRIPT_PATH.parents[3]
TEMPLATES_ROOT = TEACHING_ROOT / "templates"
CATALOG_PATH = TEMPLATES_ROOT / "catalog.json"
COURSE_PROGRESS_TEMPLATE_PATH = (
    TEACHING_ROOT
    / "examples"
    / "activity-registration-course"
    / "course-progress-template.md"
)
COURSE_PROGRESS_RELATIVE_PATH = Path("docs/course-progress.md")


def load_catalog() -> dict[str, object]:
    """讀取模板登錄表。"""
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def find_template(catalog: dict[str, object], template_id: str) -> dict[str, object]:
    """依固定 ID 取得模板，避免讓外部輸入直接拼接檔案路徑。"""
    templates = catalog.get("templates", [])
    if not isinstance(templates, list):
        raise ValueError("模板登錄表的 templates 格式不正確")

    for item in templates:
        if isinstance(item, dict) and item.get("id") == template_id:
            return item
    raise ValueError(f"找不到模板：{template_id}")


def is_inside(path: Path, parent: Path) -> bool:
    """判斷路徑是否位於指定目錄內。"""
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def validate_relative_path(raw_path: str) -> Path:
    """只允許安全的相對檔案路徑。"""
    path = Path(raw_path)
    if path.is_absolute() or ".." in path.parts or raw_path.strip() == "":
        raise ValueError(f"模板包含不安全路徑：{raw_path}")
    return path


def inspect_clasp_bootstrap(destination: Path) -> list[Path]:
    """只接受 clasp 剛建立、尚未加入業務程式的初始 src。"""
    source_directory = destination / "src"
    if not source_directory.exists():
        return []
    if not source_directory.is_dir():
        raise ValueError("目的地的 src 不是資料夾")

    actual_files = {
        path.relative_to(source_directory).as_posix(): path
        for path in source_directory.rglob("*")
        if path.is_file()
    }
    allowed_files = {"Code.gs", "appsscript.json"}
    unexpected = sorted(set(actual_files) - allowed_files)
    if unexpected:
        raise ValueError(f"src 已有非 clasp 初始檔案，不會取代：{unexpected}")

    code_path = actual_files.get("Code.gs")
    if code_path is not None:
        code = code_path.read_text(encoding="utf-8")
        without_comments = re.sub(r"/\*.*?\*/|//[^\n]*", "", code, flags=re.DOTALL)
        if not re.fullmatch(
            r"\s*function\s+myFunction\s*\(\s*\)\s*\{\s*\}\s*",
            without_comments,
        ):
            raise ValueError("Code.gs 不是可辨識的 clasp 空白初始函式")

    manifest_path = actual_files.get("appsscript.json")
    if manifest_path is not None:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        allowed_keys = {
            "timeZone",
            "dependencies",
            "exceptionLogging",
            "runtimeVersion",
        }
        unexpected_keys = sorted(set(manifest) - allowed_keys)
        if unexpected_keys:
            raise ValueError(
                f"appsscript.json 已有非初始設定，不會取代：{unexpected_keys}"
            )
        if manifest.get("dependencies", {}) != {}:
            raise ValueError("appsscript.json 已有服務相依，不會取代")

    return [code_path] if code_path is not None else []


def build_copy_plan(
    template: dict[str, object],
    destination: Path,
    replace_clasp_bootstrap: bool,
) -> list[tuple[Path | None, Path, str]]:
    """先完成全部衝突檢查，再建立複製計畫。"""
    if template.get("status") != "validated":
        raise ValueError(f"模板尚未完成驗收：{template.get('id', '未知模板')}")

    source_root_value = template.get("sourceRoot")
    files_value = template.get("files")
    if not isinstance(source_root_value, str) or not isinstance(files_value, list):
        raise ValueError("已驗收模板缺少 sourceRoot 或 files")

    source_root = (TEMPLATES_ROOT / source_root_value).resolve()
    if not is_inside(source_root, TEMPLATES_ROOT.resolve()):
        raise ValueError("模板來源路徑超出技能模板目錄")

    destination = destination.resolve()
    if is_inside(destination, REPOSITORY_ROOT.resolve()):
        raise ValueError("學生專案不得建立在 Learn-GAS 技能儲存庫內")

    bootstrap_files = (
        inspect_clasp_bootstrap(destination) if replace_clasp_bootstrap else []
    )
    plan: list[tuple[Path | None, Path, str]] = []
    for raw_file in files_value:
        if not isinstance(raw_file, str):
            raise ValueError("模板檔案清單只能包含字串")
        relative_file = validate_relative_path(raw_file)
        source = (source_root / relative_file).resolve()
        target = (destination / relative_file).resolve()

        if not source.is_file() or not is_inside(source, source_root):
            raise ValueError(f"模板來源檔案不存在或不安全：{relative_file}")
        if not is_inside(target, destination):
            raise ValueError(f"模板目的檔案超出學生專案：{relative_file}")

        if target.exists():
            if not target.is_file():
                raise ValueError(f"目的路徑不是一般檔案：{target}")
            if filecmp.cmp(source, target, shallow=False):
                plan.append((source, target, "略過"))
                continue
            if (
                replace_clasp_bootstrap
                and relative_file.as_posix() == "src/appsscript.json"
            ):
                plan.append((source, target, "取代初始檔"))
                continue
            raise FileExistsError(f"目的檔案已有不同內容，不會覆寫：{target}")

        plan.append((source, target, "複製"))

    listed_targets = {target for _, target, _ in plan}
    for bootstrap_file in bootstrap_files:
        if bootstrap_file not in listed_targets:
            plan.append((None, bootstrap_file, "移除初始檔"))

    return plan


def append_course_progress_plan(
    template_id: str,
    destination: Path,
    plan: list[tuple[Path | None, Path, str]],
) -> None:
    """第二階段第一次具現化時自動建立課程進度，已有紀錄則完整保留。"""
    if not template_id.startswith("activity-registration/lesson-"):
        return
    if not COURSE_PROGRESS_TEMPLATE_PATH.is_file():
        raise ValueError("找不到第二階段課程進度範本")

    destination = destination.resolve()
    target = (destination / COURSE_PROGRESS_RELATIVE_PATH).resolve()
    if not is_inside(target, destination):
        raise ValueError("課程進度目的檔案超出學生專案")

    if target.exists():
        if not target.is_file():
            raise ValueError("課程進度路徑不是一般檔案")
        # 進度屬於學生，不以技能包範本比對或覆寫。
        plan.append((None, target, "保留課程進度"))
        return

    plan.append((COURSE_PROGRESS_TEMPLATE_PATH, target, "建立課程進度"))


def materialize(
    template_id: str,
    destination: Path,
    dry_run: bool,
    replace_clasp_bootstrap: bool,
) -> list[tuple[Path | None, Path, str]]:
    """安全具現化指定模板。"""
    catalog = load_catalog()
    template = find_template(catalog, template_id)
    plan = build_copy_plan(template, destination, replace_clasp_bootstrap)
    append_course_progress_plan(template_id, destination, plan)

    if dry_run:
        return plan

    for source, target, action in plan:
        if action in {"略過", "保留課程進度"}:
            continue
        if action == "移除初始檔":
            target.unlink()
            continue
        if source is None:
            raise ValueError(f"複製計畫缺少來源：{target}")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    return plan


def list_templates(catalog: dict[str, object]) -> None:
    """列出模板狀態，不顯示任何私人專案資訊。"""
    templates = catalog.get("templates", [])
    if not isinstance(templates, list):
        raise ValueError("模板登錄表格式不正確")
    for item in templates:
        if not isinstance(item, dict):
            continue
        print(
            f"{item.get('id', '未知')}｜"
            f"{item.get('status', '未知')}｜"
            f"{item.get('displayName', '')}"
        )


def parse_args() -> argparse.Namespace:
    """解析命令列參數。"""
    parser = argparse.ArgumentParser(
        description="將已驗收的 Learn-GAS 教學模板複製到學生專案。"
    )
    parser.add_argument("--template", help="catalog.json 中的模板 ID")
    parser.add_argument("--destination", type=Path, help="學生專案絕對路徑")
    parser.add_argument("--dry-run", action="store_true", help="只顯示複製計畫")
    parser.add_argument(
        "--replace-clasp-bootstrap",
        action="store_true",
        help="只取代可驗證的 clasp 空白 Code.gs 與初始 manifest",
    )
    parser.add_argument("--list", action="store_true", help="列出所有模板狀態")
    return parser.parse_args()


def main() -> int:
    """執行模板列出或安全複製。"""
    args = parse_args()
    try:
        catalog = load_catalog()
        if args.list:
            list_templates(catalog)
            return 0

        if not args.template or args.destination is None:
            raise ValueError("必須同時提供 --template 與 --destination")
        if not args.destination.is_absolute():
            raise ValueError("--destination 必須使用絕對路徑")

        plan = materialize(
            args.template,
            args.destination,
            args.dry_run,
            args.replace_clasp_bootstrap,
        )
        for _, target, action in plan:
            print(f"[{action}] {target}")
        print(f"[成功] 模板處理完成｜檔案數={len(plan)}")
        return 0
    except (FileExistsError, OSError, ValueError, json.JSONDecodeError) as error:
        print(f"[失敗] 無法建立教學模板｜原因：{error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
