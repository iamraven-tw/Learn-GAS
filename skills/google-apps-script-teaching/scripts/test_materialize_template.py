#!/usr/bin/env python3
"""驗證教學模板複製工具的安全行為。"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import materialize_template


class MaterializeTemplateTests(unittest.TestCase):
    """覆蓋正常複製、重跑與安全拒絕。"""

    def test_validated_template_can_copy_and_repeat(self) -> None:
        """已驗收模板可以複製，重跑時只略過相同內容。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "beginner/expense-tracker",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "beginner/expense-tracker",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            self.assertTrue(first_plan)
            self.assertTrue((destination / "src/01_ExpenseTracker.gs").is_file())
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_activity_registration_lesson01_can_copy_and_repeat(self) -> None:
        """第 1 課累積模板可完整複製，重跑時不覆寫相同內容。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-01",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-01",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            expected_files = {
                ".claspignore",
                "src/00_Log.gs",
                "src/00_Menu.gs",
                "src/01_Sheets.gs",
                "src/appsscript.json",
            }
            actual_files = {
                path.relative_to(destination).as_posix()
                for path in destination.rglob("*")
                if path.is_file()
            }
            sheets_source = (destination / "src/01_Sheets.gs").read_text(
                encoding="utf-8"
            )
            menu_source = (destination / "src/00_Menu.gs").read_text(
                encoding="utf-8"
            )

            self.assertTrue(first_plan)
            self.assertEqual(actual_files, expected_files)
            self.assertIn("function setupLessonSheet()", sheets_source)
            self.assertIn("function onOpen(e)", menu_source)
            self.assertIn("初始化活動報名資料", menu_source)
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_activity_registration_lesson02_can_copy_and_repeat(self) -> None:
        """第 2 課累積模板包含設定檢查，重跑時不覆寫相同內容。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-02",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-02",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            expected_files = {
                ".claspignore",
                "src/00_Log.gs",
                "src/00_Menu.gs",
                "src/01_Sheets.gs",
                "src/02_Config.gs",
                "src/appsscript.json",
            }
            actual_files = {
                path.relative_to(destination).as_posix()
                for path in destination.rglob("*")
                if path.is_file()
            }
            config_source = (destination / "src/02_Config.gs").read_text(
                encoding="utf-8"
            )
            menu_source = (destination / "src/00_Menu.gs").read_text(
                encoding="utf-8"
            )

            self.assertTrue(first_plan)
            self.assertEqual(actual_files, expected_files)
            self.assertIn("function checkLesson02Settings()", config_source)
            self.assertIn("SPREADSHEET_ID", config_source)
            self.assertIn("檢查系統設定", menu_source)
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_activity_registration_lesson03_can_copy_and_repeat(self) -> None:
        """第 3 課累積模板包含 Forms 程式，重跑時不覆寫相同內容。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-03",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-03",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            expected_files = {
                ".claspignore",
                "src/00_Log.gs",
                "src/00_Menu.gs",
                "src/01_Sheets.gs",
                "src/02_Config.gs",
                "src/03_Forms.gs",
                "src/appsscript.json",
            }
            actual_files = {
                path.relative_to(destination).as_posix()
                for path in destination.rglob("*")
                if path.is_file()
            }
            forms_source = (destination / "src/03_Forms.gs").read_text(
                encoding="utf-8"
            )
            menu_source = (destination / "src/00_Menu.gs").read_text(
                encoding="utf-8"
            )

            self.assertTrue(first_plan)
            self.assertEqual(actual_files, expected_files)
            self.assertIn("function setupLesson03Form()", forms_source)
            self.assertIn("FORM_ID", forms_source)
            self.assertIn("設定活動報名表單", menu_source)
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_activity_registration_lesson04_can_copy_and_repeat(self) -> None:
        """第 4 課累積模板包含批次與選單，重跑時不覆寫相同內容。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-04",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-04",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            expected_files = {
                ".claspignore",
                "src/00_Log.gs",
                "src/00_Menu.gs",
                "src/01_Sheets.gs",
                "src/02_Config.gs",
                "src/03_Forms.gs",
                "src/04_Batch.gs",
                "src/appsscript.json",
            }
            actual_files = {
                path.relative_to(destination).as_posix()
                for path in destination.rglob("*")
                if path.is_file()
            }
            batch_source = (destination / "src/04_Batch.gs").read_text(
                encoding="utf-8"
            )
            menu_source = (destination / "src/00_Menu.gs").read_text(
                encoding="utf-8"
            )

            self.assertTrue(first_plan)
            self.assertEqual(actual_files, expected_files)
            self.assertIn("function processPendingRegistrations()", batch_source)
            self.assertIn("function runLesson04Tests()", batch_source)
            self.assertIn("批次處理待處理報名", menu_source)
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_activity_registration_lesson05_can_copy_and_repeat(self) -> None:
        """第 5 課累積模板包含文件功能，重跑時不覆寫相同內容。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-05",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-05",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            expected_files = {
                ".claspignore",
                "src/00_Log.gs",
                "src/00_Menu.gs",
                "src/01_Sheets.gs",
                "src/02_Config.gs",
                "src/03_Forms.gs",
                "src/04_Batch.gs",
                "src/05_Documents.gs",
                "src/appsscript.json",
            }
            actual_files = {
                path.relative_to(destination).as_posix()
                for path in destination.rglob("*")
                if path.is_file()
            }
            documents_source = (destination / "src/05_Documents.gs").read_text(
                encoding="utf-8"
            )
            menu_source = (destination / "src/00_Menu.gs").read_text(
                encoding="utf-8"
            )

            self.assertTrue(first_plan)
            self.assertEqual(actual_files, expected_files)
            self.assertIn(
                "function createPendingRegistrationDocuments()",
                documents_source,
            )
            self.assertIn("DOC_TEMPLATE_ID", documents_source)
            self.assertIn("OUTPUT_FOLDER_ID", documents_source)
            self.assertIn("建立報名確認文件", menu_source)
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_activity_registration_lesson06_can_copy_and_repeat(self) -> None:
        """第 6 課累積模板包含安全寄信與重設入口。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-06",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-06",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            expected_files = {
                ".claspignore",
                "src/00_Log.gs",
                "src/00_Menu.gs",
                "src/01_Sheets.gs",
                "src/02_Config.gs",
                "src/03_Forms.gs",
                "src/04_Batch.gs",
                "src/05_Documents.gs",
                "src/06_Gmail.gs",
                "src/appsscript.json",
            }
            actual_files = {
                path.relative_to(destination).as_posix()
                for path in destination.rglob("*")
                if path.is_file()
            }
            gmail_source = (destination / "src/06_Gmail.gs").read_text(
                encoding="utf-8"
            )
            menu_source = (destination / "src/00_Menu.gs").read_text(
                encoding="utf-8"
            )
            manifest = json.loads(
                (destination / "src/appsscript.json").read_text(
                    encoding="utf-8"
                )
            )

            self.assertTrue(first_plan)
            self.assertEqual(actual_files, expected_files)
            self.assertIn("MailApp.sendEmail", gmail_source)
            self.assertNotIn("TEST_EMAIL", gmail_source)
            self.assertIn("寄送報名確認郵件", menu_source)
            self.assertIn("確認未寄出並重設", menu_source)
            self.assertIn(
                "https://www.googleapis.com/auth/script.send_mail",
                manifest["oauthScopes"],
            )
            self.assertNotIn(
                "https://www.googleapis.com/auth/gmail.send",
                manifest["oauthScopes"],
            )
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_activity_registration_lesson07_can_copy_and_repeat(self) -> None:
        """第 7 課累積模板包含可控觸發器與單次處理保護。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-07",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-07",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            expected_files = {
                ".claspignore",
                "src/00_Log.gs",
                "src/00_Menu.gs",
                "src/01_Sheets.gs",
                "src/02_Config.gs",
                "src/03_Forms.gs",
                "src/04_Batch.gs",
                "src/05_Documents.gs",
                "src/06_Gmail.gs",
                "src/07_Triggers.gs",
                "src/appsscript.json",
            }
            actual_files = {
                path.relative_to(destination).as_posix()
                for path in destination.rglob("*")
                if path.is_file()
            }
            trigger_source = (destination / "src/07_Triggers.gs").read_text(
                encoding="utf-8"
            )
            menu_source = (destination / "src/00_Menu.gs").read_text(
                encoding="utf-8"
            )

            self.assertTrue(first_plan)
            self.assertEqual(actual_files, expected_files)
            self.assertIn("batchSize: 1", trigger_source)
            self.assertIn("LESSON07_TIMER_ATTEMPTED_AT", trigger_source)
            self.assertNotIn("PROCESSING_BATCH_SIZE", trigger_source)
            self.assertIn("啟用表單提交自動處理", menu_source)
            self.assertIn("停止第 7 課自動化", menu_source)
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_activity_registration_lesson08_can_copy_and_repeat(self) -> None:
        """第 8 課累積模板包含安全 Web App 與 Webhook 去重。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-08",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-08",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            expected_files = {
                ".claspignore",
                "src/00_Log.gs",
                "src/00_Menu.gs",
                "src/01_Sheets.gs",
                "src/02_Config.gs",
                "src/03_Forms.gs",
                "src/04_Batch.gs",
                "src/05_Documents.gs",
                "src/06_Gmail.gs",
                "src/07_Triggers.gs",
                "src/08_WebApp.gs",
                "src/appsscript.json",
            }
            actual_files = {
                path.relative_to(destination).as_posix()
                for path in destination.rglob("*")
                if path.is_file()
            }
            web_app_source = (destination / "src/08_WebApp.gs").read_text(
                encoding="utf-8"
            )
            menu_source = (destination / "src/00_Menu.gs").read_text(
                encoding="utf-8"
            )
            manifest = json.loads(
                (destination / "src/appsscript.json").read_text(
                    encoding="utf-8"
                )
            )

            self.assertTrue(first_plan)
            self.assertEqual(actual_files, expected_files)
            self.assertIn("function doGet(e)", web_app_source)
            self.assertIn("function doPost(e)", web_app_source)
            self.assertIn("SpreadsheetApp.openById", web_app_source)
            self.assertIn("DUPLICATE", web_app_source)
            self.assertNotIn("runLesson08RemoteTests", menu_source)
            self.assertIn(
                "https://www.googleapis.com/auth/script.external_request",
                manifest["oauthScopes"],
            )
            self.assertTrue(all(action == "略過" for _, _, action in repeat_plan))

    def test_different_existing_file_is_refused(self) -> None:
        """目的檔案內容不同時不得覆寫。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            target = destination / "src/00_Log.gs"
            target.parent.mkdir(parents=True)
            target.write_text("// 使用者既有內容\n", encoding="utf-8")

            with self.assertRaises(FileExistsError):
                materialize_template.materialize(
                    "beginner/expense-tracker",
                    destination,
                    dry_run=False,
                    replace_clasp_bootstrap=False,
                )
            self.assertEqual(target.read_text(encoding="utf-8"), "// 使用者既有內容\n")

    def test_pending_template_is_refused(self) -> None:
        """尚未完成驗收的第二階段模板不得發放。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            with self.assertRaisesRegex(ValueError, "尚未完成驗收"):
                materialize_template.build_copy_plan(
                    {
                        "id": "activity-registration/test-pending",
                        "status": "pending",
                        "sourceRoot": "activity-registration/lesson-08",
                        "files": [],
                    },
                    Path(root) / "project",
                    replace_clasp_bootstrap=False,
                )

    def test_pristine_clasp_bootstrap_can_be_replaced(self) -> None:
        """只有可辨識的 clasp 空白初始檔可以被模板取代。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            source_directory = destination / "src"
            source_directory.mkdir(parents=True)
            (source_directory / "Code.gs").write_text(
                "function myFunction() {\n}\n",
                encoding="utf-8",
            )
            (source_directory / "appsscript.json").write_text(
                json.dumps(
                    {
                        "timeZone": "Asia/Taipei",
                        "dependencies": {},
                        "exceptionLogging": "STACKDRIVER",
                        "runtimeVersion": "V8",
                    }
                ),
                encoding="utf-8",
            )

            materialize_template.materialize(
                "beginner/expense-tracker",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=True,
            )

            self.assertFalse((source_directory / "Code.gs").exists())
            self.assertTrue((source_directory / "01_ExpenseTracker.gs").is_file())

    def test_nonempty_clasp_bootstrap_is_refused(self) -> None:
        """已有業務程式時，不得使用初始檔取代模式。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-template-test-") as root:
            destination = Path(root) / "project"
            source_directory = destination / "src"
            source_directory.mkdir(parents=True)
            existing = source_directory / "Existing.gs"
            existing.write_text("function existing() {}\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "非 clasp 初始檔案"):
                materialize_template.materialize(
                    "beginner/expense-tracker",
                    destination,
                    dry_run=False,
                    replace_clasp_bootstrap=True,
                )
            self.assertTrue(existing.is_file())

    def test_repository_destination_is_refused(self) -> None:
        """學生專案不得被具現化在 Learn-GAS 儲存庫內。"""
        destination = materialize_template.REPOSITORY_ROOT / "unsafe-test-target"
        with self.assertRaisesRegex(ValueError, "不得建立在 Learn-GAS"):
            materialize_template.materialize(
                "beginner/expense-tracker",
                destination,
                dry_run=True,
                replace_clasp_bootstrap=False,
            )
        self.assertFalse(destination.exists())


if __name__ == "__main__":
    unittest.main()
