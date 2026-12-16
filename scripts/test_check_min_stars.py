#!/usr/bin/env python3
"""Tests for scripts/check-min-stars.py (run: python3 -m unittest scripts/test_check_min_stars.py)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("check-min-stars.py")

FAKE_GH = r"""#!/usr/bin/env python3
import json, os, re, sys
if os.environ.get("FAKE_GH_ERROR"):
    sys.exit(1)
if sys.argv[1:3] != ["api", "graphql"]:
    sys.exit(2)
stars = json.loads(os.environ.get("FAKE_STARS", "{}"))
query = json.load(sys.stdin).get("query", "")
out = {}
for alias, owner, name in re.findall(
    r'(r\d+): repository\(owner:"([^"]+)", name:"([^"]+)"\)', query
):
    key = f"{owner}/{name}".lower()
    out[alias] = {"stargazerCount": stars[key]} if key in stars else None
print(json.dumps({"data": out}))
"""


class CheckMinStarsTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "repo"
        self.root.mkdir()
        self.bin = Path(self._tmp.name) / "bin"
        self.bin.mkdir()
        gh = self.bin / "gh"
        gh.write_text(FAKE_GH, encoding="utf-8")
        gh.chmod(0o755)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(
            ["git", "config", "user.email", "test@example.com"], cwd=self.root, check=True
        )
        subprocess.run(["git", "config", "user.name", "Test"], cwd=self.root, check=True)
        (self.root / "README.md").write_text("", encoding="utf-8")
        subprocess.run(["git", "add", "README.md"], cwd=self.root, check=True)
        subprocess.run(["git", "commit", "-q", "-m", "base"], cwd=self.root, check=True)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def commit_readme(self, text: str) -> None:
        (self.root / "README.md").write_text(text, encoding="utf-8")
        subprocess.run(["git", "add", "README.md"], cwd=self.root, check=True)
        subprocess.run(
            ["git", "commit", "-q", "--allow-empty", "-m", "base"], cwd=self.root, check=True
        )

    def run_check(
        self,
        new_readme: str,
        stars: dict[str, int] | None = None,
        old_readme: str | None = None,
        extra_args: tuple[str, ...] = (),
        gh_error: bool = False,
    ) -> subprocess.CompletedProcess[str]:
        if old_readme is not None:
            self.commit_readme(old_readme)
        (self.root / "README.md").write_text(new_readme, encoding="utf-8")
        env = os.environ.copy()
        env["PATH"] = f"{self.bin}{os.pathsep}{env.get('PATH', '')}"
        normalized = {key.lower(): value for key, value in (stars or {}).items()}
        env["FAKE_STARS"] = json.dumps(normalized)
        if gh_error:
            env["FAKE_GH_ERROR"] = "1"
        return subprocess.run(
            [sys.executable, str(SCRIPT), "README.md", "--base", "HEAD", *extra_args],
            cwd=self.root,
            env=env,
            capture_output=True,
            text=True,
        )

    def test_primary_github_repo_below_threshold_fails(self) -> None:
        result = self.run_check(
            "- [Foo](https://github.com/acme/foo) - Foo.\n", {"acme/foo": 2}
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("acme/foo: 2 stars (need 5+)", result.stderr)

    def test_primary_github_repo_at_threshold_passes(self) -> None:
        result = self.run_check(
            "- [Foo](https://github.com/acme/foo) - Foo.\n", {"acme/foo": 5}
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("checked 1 new GitHub listing repo(s)", result.stdout)

    def test_product_url_with_low_star_repo_in_description_fails(self) -> None:
        line = (
            "- [Voi Wallet](https://getvoi.app/) - Wallet "
            "([GitHub](https://github.com/xarmian/voi_wallet)).\n"
        )
        result = self.run_check(line, {"xarmian/voi_wallet": 2})
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("xarmian/voi_wallet: 2 stars (need 5+)", result.stderr)

    def test_product_url_with_qualifying_description_repo_passes(self) -> None:
        line = (
            "- [Voi Wallet](https://getvoi.app/) - Wallet "
            "([GitHub](https://github.com/xarmian/voi_wallet)).\n"
        )
        result = self.run_check(line, {"xarmian/voi_wallet": 5})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("checked 1 new GitHub listing repo(s)", result.stdout)

    def test_product_url_without_github_link_passes(self) -> None:
        result = self.run_check(
            "- [Closed Thing](https://example.com/) - Closed source service.\n", {}
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("no new GitHub listings", result.stdout)

    def test_official_owner_exemptions_case_insensitive(self) -> None:
        lines = (
            "- [A](https://github.com/algorand/a) - A.\n"
            "- [B](https://example.com/) - B ([src](https://github.com/AlgorandFoundation/b)).\n"
            "- [C](https://example.com/) - C ([src](https://github.com/algorand-devrel/c)).\n"
        )
        result = self.run_check(lines, {"algorand/a": 0, "algorandfoundation/b": 0, "algorand-devrel/c": 0})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("no new GitHub listings", result.stdout)

    def test_official_exemption_does_not_hide_non_official_low_star_repo(self) -> None:
        line = (
            "- [Thing](https://example.com/) - Official "
            "[part](https://github.com/algorand/a) and "
            "[other](https://github.com/acme/low).\n"
        )
        result = self.run_check(line, {"algorand/a": 0, "acme/low": 1})
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("acme/low: 1 stars (need 5+)", result.stderr)
        self.assertNotIn("algorand/a", result.stderr)

    def test_multiple_repo_links_in_one_entry_all_checked(self) -> None:
        line = (
            "- [Thing](https://example.com/) - Uses "
            "[one](https://github.com/acme/one) and "
            "[two](https://github.com/acme/two).\n"
        )
        result = self.run_check(line, {"acme/one": 10, "acme/two": 3})
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("acme/two: 3 stars (need 5+)", result.stderr)
        self.assertNotIn("acme/one", result.stderr)

    def test_repo_links_are_normalized_and_deduplicated(self) -> None:
        line = (
            "- [Thing](https://www.github.com/Acme/Repo.git) - Source: "
            "[code](http://github.com/acme/repo/tree/main/pkg?tab=readme#top).\n"
        )
        result = self.run_check(line, {"acme/repo": 4})
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stderr.count("Acme/Repo"), 1, result.stderr)
        passed = self.run_check(line, {"acme/repo": 5})
        self.assertEqual(passed.returncode, 0, passed.stderr)
        self.assertIn("checked 1 new GitHub listing repo(s)", passed.stdout)

    def test_markdown_punctuation_and_angle_brackets(self) -> None:
        line = (
            "- [Thing](https://example.com/) - See <https://github.com/acme/one>, "
            "and (https://github.com/acme/two).\n"
        )
        result = self.run_check(line, {"acme/one": 2, "acme/two": 3})
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("acme/one: 2 stars", result.stderr)
        self.assertIn("acme/two: 3 stars", result.stderr)

    def test_non_repo_github_links_ignored(self) -> None:
        line = (
            "- [Thing](https://example.com/) - Links: "
            "[profile](https://github.com/acme), "
            "[orgs](https://github.com/orgs/acme/repositories), "
            "[topics](https://github.com/topics/algorand), "
            "[market](https://github.com/marketplace/actions/foo), "
            "[features](https://github.com/features/actions), "
            "plain https://gitlab.com/acme/other.\n"
        )
        result = self.run_check(line, {})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("no new GitHub listings", result.stdout)

    def test_existing_unchanged_and_reordered_lines_not_checked(self) -> None:
        old = (
            "- [Low](https://github.com/acme/low) - Low.\n"
            "- [Other](https://example.com/) - Other ([src](https://github.com/acme/low)).\n"
        )
        new = (
            "- [Other](https://example.com/) - Other ([src](https://github.com/acme/low)).\n"
            "- [Low](https://github.com/acme/low) - Low.\n"
            "- [Fresh](https://example.com/) - Fresh.\n"
        )
        result = self.run_check(new, {"acme/low": 1}, old_readme=old)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("no new GitHub listings", result.stdout)

    def test_new_line_reusing_repo_from_existing_line_is_still_checked(self) -> None:
        old = "- [Old](https://example.com/) - Old ([src](https://github.com/acme/low)).\n"
        new = old + "- [New](https://example.com/) - New ([src](https://github.com/acme/low)).\n"
        result = self.run_check(new, {"acme/low": 1}, old_readme=old)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("acme/low: 1 stars", result.stderr)

    def test_edited_listing_line_is_rescanned(self) -> None:
        old = "- [Thing](https://example.com/) - Old description.\n"
        new = (
            "- [Thing](https://example.com/) - Old description "
            "([src](https://github.com/acme/low)).\n"
        )
        result = self.run_check(new, {"acme/low": 2}, old_readme=old)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("acme/low: 2 stars", result.stderr)

    def test_deleted_line_is_not_checked(self) -> None:
        old = "- [Low](https://github.com/acme/low) - Low.\n"
        new = "- [Fine](https://github.com/acme/fine) - Fine.\n"
        result = self.run_check(new, {"acme/low": 1, "acme/fine": 10}, old_readme=old)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("checked 1 new GitHub listing repo(s)", result.stdout)

    def test_non_listing_prose_links_are_ignored(self) -> None:
        result = self.run_check(
            "Some prose linking https://github.com/acme/low.\n", {"acme/low": 1}
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_repo_or_gh_failure_reports_not_public(self) -> None:
        missing = self.run_check(
            "- [Ghost](https://github.com/acme/ghost) - Ghost.\n", {}
        )
        self.assertEqual(missing.returncode, 1, missing.stderr)
        self.assertIn("acme/ghost: not a public GitHub repository", missing.stderr)
        error = self.run_check(
            "- [Ghost](https://github.com/acme/ghost) - Ghost.\n", {}, gh_error=True
        )
        self.assertEqual(error.returncode, 1, error.stderr)
        self.assertIn("acme/ghost: not a public GitHub repository", error.stderr)

    def test_custom_min_stars_threshold(self) -> None:
        line = "- [Foo](https://github.com/acme/foo) - Foo.\n"
        low = self.run_check(line, {"acme/foo": 7}, extra_args=("--min-stars", "8"))
        self.assertEqual(low.returncode, 1, low.stderr)
        self.assertIn("acme/foo: 7 stars (need 8+)", low.stderr)
        high = self.run_check(line, {"acme/foo": 8}, extra_args=("--min-stars", "8"))
        self.assertEqual(high.returncode, 0, high.stderr)

    def test_more_than_one_graphql_batch(self) -> None:
        lines = "".join(
            f"- [Repo {i}](https://github.com/acme/repo{i}) - Repo {i}.\n"
            for i in range(41)
        )
        stars = {f"acme/repo{i}": 5 for i in range(41)}
        stars["acme/repo40"] = 2
        result = self.run_check(lines, stars)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("acme/repo40: 2 stars (need 5+)", result.stderr)

    def test_no_base_ref_skips(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(
                "- [Foo](https://github.com/acme/foo) - Foo.\n", encoding="utf-8"
            )
            env = os.environ.copy()
            env.pop("GITHUB_BASE_REF", None)
            env["PATH"] = f"{self.bin}{os.pathsep}{env.get('PATH', '')}"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "README.md"],
                cwd=root,
                env=env,
                capture_output=True,
                text=True,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("no git base ref; skipping star check", result.stdout)


if __name__ == "__main__":
    unittest.main()
