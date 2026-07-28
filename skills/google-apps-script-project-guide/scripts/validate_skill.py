#!/usr/bin/env python3
"""驗證 Google Apps Script 引導技能的必要檔案與安全基線。"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
REPOSITORY_ROOT = SKILL_ROOT.parents[1]


def validate_required_files() -> list[str]:
    """確認可攜式技能所需的主要檔案都存在。"""
    required_files = [
        SKILL_ROOT / "SKILL.md",
        SKILL_ROOT / "agents" / "openai.yaml",
        SKILL_ROOT / "references" / "project-workflow.md",
        SKILL_ROOT / "references" / "teaching-workflow.md",
        SKILL_ROOT / "references" / "debugging-workflow.md",
        SKILL_ROOT / "references" / "development-environment.md",
        SKILL_ROOT / "references" / "basic-application-routing.md",
        SKILL_ROOT / "references" / "teaching-examples.md",
        SKILL_ROOT / "references" / "learning-path.md",
        SKILL_ROOT / "references" / "course-execution-protocol.md",
        SKILL_ROOT / "references" / "clasp-workflow.md",
        SKILL_ROOT / "references" / "security-and-github.md",
        SKILL_ROOT
        / "examples"
        / "activity-registration-course"
        / "course-progress-template.md",
        SKILL_ROOT / "examples" / "basic-project" / "src" / "Code.ts",
        SKILL_ROOT / "examples" / "basic-project" / "src" / "appsscript.json",
        SKILL_ROOT / "examples" / "first-sheet-lesson" / "README.md",
        SKILL_ROOT / "examples" / "first-sheet-lesson" / "Code.gs",
        REPOSITORY_ROOT / "README.md",
        REPOSITORY_ROOT / ".gitignore",
    ]
    return [
        f"缺少必要檔案：{path.relative_to(REPOSITORY_ROOT)}"
        for path in required_files
        if not path.is_file()
    ]


def validate_frontmatter() -> list[str]:
    """檢查 SKILL.md 的名稱與描述欄位。"""
    content = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"^---\n(?P<header>.*?)\n---\n", content, re.DOTALL)
    if match is None:
        return ["SKILL.md 缺少有效的 YAML frontmatter。"]

    header = match.group("header")
    errors: list[str] = []
    if "name: google-apps-script-project-guide" not in header:
        errors.append("SKILL.md 的 name 不正確。")
    if not re.search(r"^description:\s*\S+", header, re.MULTILINE):
        errors.append("SKILL.md 缺少 description。")
    return errors


def validate_manifest() -> list[str]:
    """確認範例 appsscript.json 可解析且不含 OAuth scopes。"""
    manifest_path = (
        SKILL_ROOT
        / "examples"
        / "basic-project"
        / "src"
        / "appsscript.json"
    )
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return [f"範例 appsscript.json 無法解析：{error}"]

    errors: list[str] = []
    if manifest.get("runtimeVersion") != "V8":
        errors.append("範例 appsscript.json 必須使用 V8 runtime。")
    if "oauthScopes" in manifest:
        errors.append("基本範例不應預先加入 OAuth scopes。")
    return errors


def validate_sensitive_files() -> list[str]:
    """避免把本機 clasp 憑證或專案對應檔加入儲存庫。"""
    forbidden_names = {".clasprc.json", ".clasp.json"}
    errors: list[str] = []
    for path in REPOSITORY_ROOT.rglob("*"):
        if path.is_file() and path.name in forbidden_names:
            errors.append(
                f"發現不應提交的檔案：{path.relative_to(REPOSITORY_ROOT)}"
            )
    return errors


def validate_first_lesson() -> list[str]:
    """確認第一課保留可重複執行與繁體中文註解的教學基線。"""
    lesson_path = (
        SKILL_ROOT / "examples" / "first-sheet-lesson" / "Code.gs"
    )
    content = lesson_path.read_text(encoding="utf-8")
    errors: list[str] = []

    required_fragments = [
        "function setupLessonSheet()",
        "function checkLesson01Settings()",
        "function testLesson01Normal()",
        "function testLesson01Error()",
        "function testLesson01Repeat()",
        "活動報名資料",
        "getSheetByName",
        "setValues",
        "[開始]",
        "[成功]",
        "[失敗]",
        "[略過]",
        "clearContent",
        "//",
    ]
    for fragment in required_fragments:
        if fragment not in content:
            errors.append(f"第一課程式缺少必要內容：{fragment}")

    return errors


def validate_development_environment() -> list[str]:
    """確認第 0 課保留 Agent-first、跨平台與安全驗收基線。"""
    environment_path = (
        SKILL_ROOT / "references" / "development-environment.md"
    )
    content = environment_path.read_text(encoding="utf-8")
    errors: list[str] = []

    required_fragments = [
        "Agent-first",
        "核心原則：先檢查，再決定是否安裝",
        "預設工作目錄",
        "GoogleAppsScript/<專案名稱>",
        "osascript -e 'POSIX path of (path to documents folder)'",
        "[Environment]::GetFolderPath('MyDocuments')",
        "activity-registration",
        "不得把使用者的新專案建立在本技能的來源目錄",
        "OneDrive",
        "WSL 解析方式",
        "環境完整",
        "沿用既有環境，未重新安裝",
        "第三階段：安裝 Git 並建立安全基線",
        "除非使用者明確表示這個專案不用 Git",
        "Git for Windows",
        "git diff --cached --check",
        "本機 commit 是版本紀錄，不是異機備份",
        "第六階段：Apps Script API 與 Google 登入",
        "Node.js 24 LTS",
        "npm exec -- clasp --version",
        "npm.cmd exec -- clasp --version",
        "Apps Script API",
        "OAuth",
        "直接沿用並進入下一步",
        "不再詢問「要使用哪個 Google 帳號」",
        "沿用有效授權",
        "未執行 pull、push 或部署",
    ]
    for fragment in required_fragments:
        if fragment not in content:
            errors.append(f"第 0 課缺少必要內容：{fragment}")

    return errors


def validate_agent_first_prompt() -> list[str]:
    """確認預設提示不會把本機操作重新丟回給初學者。"""
    prompt_path = SKILL_ROOT / "agents" / "openai.yaml"
    content = prompt_path.read_text(encoding="utf-8")
    required_fragments = [
        "先替我檢查並準備開發環境",
        "終端機命令、程式與本機檔案由你處理",
        "Google 登入與 OAuth",
        "建立實際專案、接管既有 Apps Script、遷移 Excel VBA／既有自動化或進入教學模式",
        "Script Properties",
        "繁體中文 Log",
        "每個可驗收修改通過測試後",
        "全域除錯流程",
    ]
    return [
        f"預設提示缺少 Agent-first 內容：{fragment}"
        for fragment in required_fragments
        if fragment not in content
    ]


def validate_basic_application_routing() -> list[str]:
    """確認第一版只提供免費基礎服務與固定教學分流。"""
    routing_path = (
        SKILL_ROOT / "references" / "basic-application-routing.md"
    )
    content = routing_path.read_text(encoding="utf-8")
    errors: list[str] = []
    required_fragments = [
        "建立實際專案",
        "接管既有 Apps Script",
        "遷移 Excel VBA／既有自動化",
        "進入教學模式",
        "不需綁定信用卡",
        "個人 Google 帳號",
        "第一版延後項目",
        "Gmail 教學預設建立草稿",
        "簡單 Web App／Webhook",
    ]
    for fragment in required_fragments:
        if fragment not in content:
            errors.append(f"免費基礎應用分流缺少必要內容：{fragment}")

    return errors


def validate_learning_path() -> list[str]:
    """確認第一版教學維持單一路線且不直接寄信。"""
    path = SKILL_ROOT / "references" / "learning-path.md"
    content = path.read_text(encoding="utf-8")
    required_fragments = [
        "第一版教學只維護一條固定路線",
        "第 2 課：Script Properties 與設定檢查",
        "第 3 課：使用 Google Forms 收集資料與驗證",
        "第 6 課：使用 Gmail 建立草稿",
        "第一版教學不直接寄信",
        "第 8 課：簡單 Web App／Webhook",
        "編輯器下方的「執行記錄」",
        "下一版範圍",
    ]
    return [
        f"第一版學習路徑缺少必要內容：{fragment}"
        for fragment in required_fragments
        if fragment not in content
    ]


def validate_teaching_examples() -> list[str]:
    """確認案例、Script Properties、中文 Log 與測試規格完整。"""
    path = SKILL_ROOT / "references" / "teaching-examples.md"
    content = path.read_text(encoding="utf-8")
    required_fragments = [
        "活動報名與通知系統",
        "案例一：報名資料收集",
        "案例二：文件與通知產生",
        "案例三：外部資料入口",
        "Script Properties 共同規格",
        "API_KEY",
        "THIRD_PARTY_TOKEN",
        "中文 Log 共同規格",
        "[開始]",
        "[成功]",
        "[失敗]",
        "編輯器下方的「執行記錄」",
        "每課測試規格",
        "重複執行",
        "取得使用者確認後，Agent 才執行 `clasp push`",
        "本機 Git commit",
    ]
    return [
        f"教學案例與共同規格缺少必要內容：{fragment}"
        for fragment in required_fragments
        if fragment not in content
    ]


def validate_course_execution_protocol() -> list[str]:
    """確認教學協定與八份教案都能驅動 Agent 逐課操作。"""
    protocol_path = (
        SKILL_ROOT / "references" / "course-execution-protocol.md"
    )
    protocol = protocol_path.read_text(encoding="utf-8")
    errors: list[str] = []

    protocol_fragments = [
        "一次把八課內容全部丟給初學者",
        "docs/course-progress.md",
        "awaiting_push_confirmation",
        "每課固定對話循環",
        "Script Properties 檢查點",
        "`clasp push` 確認",
        "正常測試",
        "錯誤測試",
        "重複執行測試",
        "編輯器下方的「執行記錄」",
        "WEBHOOK_TOKEN",
    ]
    for fragment in protocol_fragments:
        if fragment not in protocol:
            errors.append(f"教學執行協定缺少必要內容：{fragment}")

    lesson_specs = {
        "lesson-01-sheets.md": [
            "testLesson01Normal",
            "testLesson01Error",
            "testLesson01Repeat",
        ],
        "lesson-02-properties.md": [
            "SPREADSHEET_ID",
            "testLesson02MissingSetting",
        ],
        "lesson-03-forms.md": [
            "FORM_ID",
            "testLesson03InvalidEmail",
        ],
        "lesson-04-batch.md": [
            "testLesson04ZeroRows",
            "testLesson04OneRow",
            "testLesson04ManyRows",
        ],
        "lesson-05-docs-drive.md": [
            "DOC_TEMPLATE_ID",
            "OUTPUT_FOLDER_ID",
            "testLesson05Repeat",
        ],
        "lesson-06-gmail.md": [
            "TEST_EMAIL",
            "只建立草稿，不寄信",
            "testLesson06Repeat",
        ],
        "lesson-07-triggers.md": [
            "onRegistrationFormSubmit",
            "processPendingRegistrationsByTimer",
            "實際背景觸發",
        ],
        "lesson-08-webapp-webhook.md": [
            "doGet(e)",
            "doPost(e)",
            "WEBHOOK_TOKEN",
            "實際部署網址",
        ],
    }
    common_fragments = [
        "本課成果",
        "Agent 實作",
        "Script Properties",
        "`clasp push`",
        "遠端測試順序",
        "預期 Log",
        "驗收",
        "使用者檢查點",
    ]
    lessons_root = SKILL_ROOT / "references" / "lessons"
    for filename, lesson_fragments in lesson_specs.items():
        lesson_path = lessons_root / filename
        if not lesson_path.is_file():
            errors.append(f"缺少逐課教案：{filename}")
            continue

        content = lesson_path.read_text(encoding="utf-8")
        for fragment in [*common_fragments, *lesson_fragments]:
            if fragment not in content:
                errors.append(f"{filename} 缺少必要內容：{fragment}")

    return errors


def validate_git_policy() -> list[str]:
    """確認所有專案預設使用 Git，且本機提交不會擴大成遠端發布。"""
    checks = {
        SKILL_ROOT / "SKILL.md": [
            "除非使用者明確指示不用 Git",
            "每個可驗收修改通過驗證後主動建立本機 commit",
            "不得把不屬於本次工作的使用者變更混入 commit",
        ],
        SKILL_ROOT / "references" / "project-workflow.md": [
            "建立 Git 安全基線",
            "只 stage 本次由 Agent 修改的檔案",
            "GitHub repository、remote 與 `git push`",
        ],
        SKILL_ROOT / "references" / "security-and-github.md": [
            "本機 Git 預設規則",
            "Git identity 缺少時不得捏造",
            "主動上版",
        ],
        SKILL_ROOT / "references" / "clasp-workflow.md": [
            "建立本機 Git commit",
            "取得使用者確認後執行 `clasp push`",
        ],
    }
    errors: list[str] = []
    for path, fragments in checks.items():
        content = path.read_text(encoding="utf-8")
        for fragment in fragments:
            if fragment not in content:
                relative_path = path.relative_to(REPOSITORY_ROOT)
                errors.append(
                    f"Git 預設規則缺少必要內容：{relative_path}：{fragment}"
                )
    return errors


def validate_debugging_policy() -> list[str]:
    """確認除錯流程套用所有 Apps Script 專案並保留完整證據鏈。"""
    path = SKILL_ROOT / "references" / "debugging-workflow.md"
    content = path.read_text(encoding="utf-8")
    required_fragments = [
        "適用於使用此技能建立、接管、遷移、教學或維護",
        "先重現，再修正",
        "一次驗證一個假設",
        "Apps Script 編輯器下方的「執行記錄」",
        "觸發器、Web App 與 Webhook",
        "錯誤分類",
        "Script Properties",
        "建立可重現測試",
        "最小修正",
        "git diff --cached --check",
        "取得使用者確認後才執行 `clasp push`",
        "遠端驗證",
        "完成標準",
        "全域客製規則",
        "預設更新為此技能的全域規則",
    ]
    return [
        f"全域除錯流程缺少必要內容：{fragment}"
        for fragment in required_fragments
        if fragment not in content
    ]


def main() -> int:
    """執行全部驗證並回傳適合 CI 使用的結束碼。"""
    errors = [
        *validate_required_files(),
        *validate_frontmatter(),
        *validate_manifest(),
        *validate_sensitive_files(),
        *validate_first_lesson(),
        *validate_development_environment(),
        *validate_agent_first_prompt(),
        *validate_basic_application_routing(),
        *validate_learning_path(),
        *validate_teaching_examples(),
        *validate_course_execution_protocol(),
        *validate_git_policy(),
        *validate_debugging_policy(),
    ]

    if errors:
        print("技能驗證失敗：")
        for error in errors:
            print(f"- {error}")
        return 1

    print("技能驗證通過。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
