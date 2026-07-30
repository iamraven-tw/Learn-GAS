#!/usr/bin/env python3
"""驗證第二階段課程進度工具的建立、更新、重跑與安全拒絕。"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import materialize_template
import update_course_progress


class UpdateCourseProgressTests(unittest.TestCase):
    """覆蓋自動安裝、狀態更新與私人資料防護。"""

    def test_activity_template_installs_and_preserves_progress(self) -> None:
        """第一次自動安裝，之後不得覆寫學生已更新的進度。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-progress-test-") as root:
            destination = Path(root) / "project"
            first_plan = materialize_template.materialize(
                "activity-registration/lesson-01",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            progress_path = destination / "docs/course-progress.md"
            customized = progress_path.read_text(encoding="utf-8").replace(
                "`not_started`",
                "`local_ready`",
                1,
            )
            progress_path.write_text(customized, encoding="utf-8")

            repeat_plan = materialize_template.materialize(
                "activity-registration/lesson-01",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            self.assertIn(
                "建立課程進度",
                [action for _, _, action in first_plan],
            )
            self.assertIn(
                "保留課程進度",
                [action for _, _, action in repeat_plan],
            )
            self.assertEqual(
                progress_path.read_text(encoding="utf-8"),
                customized,
            )

    def test_beginner_template_does_not_install_course_progress(self) -> None:
        """第一階段單一案例不應建立第二階段進度檔。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-progress-test-") as root:
            destination = Path(root) / "project"
            materialize_template.materialize(
                "beginner/expense-tracker",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )
            self.assertFalse((destination / "docs/course-progress.md").exists())

    def test_progress_update_and_repeat_are_stable(self) -> None:
        """合法狀態可以更新，完全相同的重跑會略過。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-progress-test-") as root:
            destination = Path(root) / "project"
            materialize_template.materialize(
                "activity-registration/lesson-01",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            first_changed = update_course_progress.update_progress(
                destination=destination,
                lesson=2,
                status="local_ready",
                local_version="本課提交",
                remote_evidence="尚未推送",
                template_status="pending",
                next_checkpoint="等待推送確認",
                checked_date="2026-07-30",
            )
            repeat_changed = update_course_progress.update_progress(
                destination=destination,
                lesson=2,
                status="local_ready",
                local_version="本課提交",
                remote_evidence="尚未推送",
                template_status="pending",
                next_checkpoint="等待推送確認",
                checked_date="2026-07-30",
            )
            content = (destination / "docs/course-progress.md").read_text(
                encoding="utf-8"
            )

            self.assertTrue(first_changed)
            self.assertFalse(repeat_changed)
            self.assertIn(
                "| 2. Script Properties | `local_ready` | 本課提交 | "
                "尚未推送 | `pending` | 等待推送確認 |",
                content,
            )

    def test_private_values_and_invalid_states_are_refused(self) -> None:
        """網址、Email、長 ID 與未知狀態都不能寫入進度。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-progress-test-") as root:
            destination = Path(root) / "project"
            materialize_template.materialize(
                "activity-registration/lesson-01",
                destination,
                dry_run=False,
                replace_clasp_bootstrap=False,
            )

            unsafe_values = [
                "https://docs.google.com/spreadsheets/d/example/edit",
                "student@example.com",
                "abcdefghijklmnopqrstuvwxyz123456",
            ]
            for unsafe_value in unsafe_values:
                with self.subTest(unsafe_value=unsafe_value):
                    with self.assertRaisesRegex(ValueError, "私人資料或秘密"):
                        update_course_progress.update_progress(
                            destination=destination,
                            lesson=2,
                            status="local_ready",
                            remote_evidence=unsafe_value,
                            checked_date="2026-07-30",
                        )

            with self.assertRaisesRegex(ValueError, "不支援的課程狀態"):
                update_course_progress.update_progress(
                    destination=destination,
                    lesson=2,
                    status="almost_done",
                    checked_date="2026-07-30",
                )

    def test_repository_destination_is_refused(self) -> None:
        """進度工具不得把技能儲存庫本身誤當成學生專案。"""
        with self.assertRaisesRegex(ValueError, "不得位於 Learn-GAS"):
            update_course_progress.update_progress(
                destination=update_course_progress.REPOSITORY_ROOT,
                lesson=2,
                status="local_ready",
                checked_date="2026-07-30",
            )

    def test_progress_symlink_outside_project_is_refused(self) -> None:
        """課程進度捷徑指向專案外時不得跟隨寫入。"""
        with tempfile.TemporaryDirectory(prefix="learn-gas-progress-test-") as root:
            root_path = Path(root)
            destination = root_path / "project"
            docs_path = destination / "docs"
            docs_path.mkdir(parents=True)
            outside = root_path / "outside-progress.md"
            outside.write_text("不可修改\n", encoding="utf-8")
            (docs_path / "course-progress.md").symlink_to(outside)

            with self.assertRaisesRegex(ValueError, "超出學生專案"):
                update_course_progress.update_progress(
                    destination=destination,
                    lesson=2,
                    status="local_ready",
                    checked_date="2026-07-30",
                )
            self.assertEqual(outside.read_text(encoding="utf-8"), "不可修改\n")


if __name__ == "__main__":
    unittest.main()
