"""
Tests for instruction.md — CodeRabbit code review guidelines document.

These tests verify the presence and correctness of the required sections,
content items, and overall structure mandated by the PR specification.
"""

import os
import re
import pytest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INSTRUCTION_FILE = os.path.join(REPO_ROOT, "instruction.md")


@pytest.fixture(scope="module")
def content():
    """Read instruction.md once and return its text."""
    with open(INSTRUCTION_FILE, encoding="utf-8") as fh:
        return fh.read()


@pytest.fixture(scope="module")
def lines(content):
    """Return instruction.md split into individual lines."""
    return content.splitlines()


# ---------------------------------------------------------------------------
# File existence and basic sanity
# ---------------------------------------------------------------------------


class TestFileExists:
    def test_instruction_md_exists(self):
        assert os.path.isfile(INSTRUCTION_FILE), (
            f"instruction.md not found at {INSTRUCTION_FILE}"
        )

    def test_file_is_not_empty(self, content):
        assert len(content.strip()) > 0, "instruction.md must not be empty"

    def test_file_is_valid_utf8(self):
        """File must be readable as UTF-8 without errors."""
        with open(INSTRUCTION_FILE, encoding="utf-8", errors="strict") as fh:
            data = fh.read()
        assert data  # non-empty, already guaranteed above but asserts decode worked

    def test_file_has_minimum_line_count(self, lines):
        """Expect at least 18 meaningful lines (headings + items + separator)."""
        non_empty = [ln for ln in lines if ln.strip()]
        assert len(non_empty) >= 18


# ---------------------------------------------------------------------------
# Top-level heading
# ---------------------------------------------------------------------------


class TestTopLevelHeading:
    def test_main_heading_present(self, content):
        assert "## Code Review Guidelines for CodeRabbit" in content

    def test_main_heading_is_level_2(self, lines):
        """The primary heading must use exactly '##' (level-2 markdown)."""
        headings = [ln for ln in lines if re.match(r"^##\s", ln)]
        titles = [ln.strip() for ln in headings]
        assert any("Code Review Guidelines for CodeRabbit" in t for t in titles)

    def test_no_level_1_heading(self, lines):
        """The document intentionally uses level-2 as root; no H1 should appear."""
        h1_lines = [ln for ln in lines if re.match(r"^#\s", ln)]
        assert len(h1_lines) == 0, f"Unexpected H1 headings found: {h1_lines}"


# ---------------------------------------------------------------------------
# "What to Focus On" section
# ---------------------------------------------------------------------------


class TestWhatToFocusOn:
    def test_section_heading_present(self, content):
        assert "### What to Focus On" in content

    def test_helm_chart_item(self, content):
        assert "Helm chart correctness" in content
        assert "values.yaml" in content
        assert "templates" in content

    def test_resource_limits_item(self, content):
        assert "Resource limits and requests" in content
        assert "CPU" in content
        assert "memory" in content

    def test_kubernetes_best_practices_item(self, content):
        assert "Kubernetes best practices" in content
        assert "probes" in content
        assert "replicas" in content
        assert "namespaces" in content

    def test_scaling_configuration_item(self, content):
        assert "Scaling configuration" in content
        assert "Helm" in content
        assert "HPA" in content

    def test_consistency_item(self, content):
        assert "Consistency with existing environments" in content

    def test_all_five_focus_items_present(self, lines):
        """There must be exactly five bullet items under 'What to Focus On'."""
        in_section = False
        items = []
        for line in lines:
            if line.strip() == "### What to Focus On":
                in_section = True
                continue
            if in_section:
                if re.match(r"^###?\s", line):
                    break  # next heading ends section
                if line.startswith("- "):
                    items.append(line)
        assert len(items) == 5, (
            f"Expected 5 focus items, found {len(items)}: {items}"
        )


# ---------------------------------------------------------------------------
# "What to Ignore" section
# ---------------------------------------------------------------------------


class TestWhatToIgnore:
    def test_section_heading_present(self, content):
        assert "### What to Ignore" in content

    def test_spelling_formatting_item(self, content):
        assert "Spelling or formatting in markdown docs" in content

    def test_style_issues_item(self, content):
        assert "Minor style issues in comments" in content

    def test_todos_item(self, content):
        assert "TODOs that are already tracked in the issue tracker" in content

    def test_all_three_ignore_items_present(self, lines):
        """There must be exactly three bullet items under 'What to Ignore'."""
        in_section = False
        items = []
        for line in lines:
            if line.strip() == "### What to Ignore":
                in_section = True
                continue
            if in_section:
                if re.match(r"^###?\s", line):
                    break
                if line.startswith("- "):
                    items.append(line)
        assert len(items) == 3, (
            f"Expected 3 ignore items, found {len(items)}: {items}"
        )


# ---------------------------------------------------------------------------
# "Review Language" section
# ---------------------------------------------------------------------------


class TestReviewLanguage:
    def test_section_heading_present(self, content):
        assert "### Review Language" in content

    def test_english_only_instruction(self, content):
        assert "Respond in English only." in content

    def test_language_instruction_is_explicit(self, content):
        """The language directive must explicitly name 'English'."""
        assert "English" in content


# ---------------------------------------------------------------------------
# Horizontal rule separator
# ---------------------------------------------------------------------------


class TestHorizontalRule:
    def test_separator_present(self, content):
        """A '---' horizontal rule must separate the guidelines from the example."""
        assert "\n---\n" in content

    def test_separator_appears_after_review_language(self, lines):
        review_lang_idx = None
        separator_idx = None
        for i, line in enumerate(lines):
            if line.strip() == "### Review Language" and review_lang_idx is None:
                review_lang_idx = i
            if line.strip() == "---" and separator_idx is None and review_lang_idx is not None:
                separator_idx = i
                break
        assert review_lang_idx is not None, "'### Review Language' heading not found"
        assert separator_idx is not None, "'---' separator not found after '### Review Language'"
        assert separator_idx > review_lang_idx


# ---------------------------------------------------------------------------
# "Example Review" section
# ---------------------------------------------------------------------------


class TestExampleReview:
    def test_section_heading_present(self, content):
        assert "## Example Review (for reference)" in content

    def test_coderabbit_review_blockquote(self, content):
        assert "CodeRabbit Review" in content

    def test_pr_reference_present(self, content):
        assert "PR #14" in content

    def test_summary_subsection_present(self, content):
        assert "**Summary**" in content

    def test_findings_subsection_present(self, content):
        assert "**Findings**" in content

    def test_verdict_present(self, content):
        assert "**Verdict:**" in content

    def test_verdict_content(self, content):
        assert "No blocking issues" in content
        assert "Ready for human review" in content

    def test_replica_count_finding(self, content):
        assert "replicaCount" in content

    def test_liveness_readiness_probe_finding(self, content):
        assert "livenessProbe" in content
        assert "readinessProbe" in content

    def test_helm_lint_finding(self, content):
        assert "helm lint" in content

    def test_hpa_finding(self, content):
        assert "HPA is not yet implemented" in content

    def test_example_uses_blockquote_syntax(self, lines):
        """Example review lines must use markdown blockquote '>' syntax."""
        blockquote_lines = [ln for ln in lines if ln.startswith("> ")]
        assert len(blockquote_lines) > 0, (
            "Example review must contain blockquote lines starting with '> '"
        )

    def test_example_appears_after_separator(self, lines):
        separator_idx = None
        example_idx = None
        for i, line in enumerate(lines):
            if line.strip() == "---" and separator_idx is None:
                separator_idx = i
            if "## Example Review" in line and example_idx is None:
                example_idx = i
        assert separator_idx is not None
        assert example_idx is not None
        assert example_idx > separator_idx, (
            "Example review section must appear after the '---' separator"
        )


# ---------------------------------------------------------------------------
# Markdown structural integrity
# ---------------------------------------------------------------------------


class TestMarkdownStructure:
    def test_all_section_headings_use_correct_level(self, lines):
        """Top-level sections are H2 (##) and sub-sections are H3 (###)."""
        for line in lines:
            m = re.match(r"^(#{1,6})\s", line)
            if m:
                level = len(m.group(1))
                assert level in (2, 3), (
                    f"Unexpected heading level {level} in line: {line!r}"
                )

    def test_bullet_items_use_dash_syntax(self, lines):
        """All list items must use '- ' (dash-space) syntax, not '*' or '+'."""
        bullet_lines = [
            ln for ln in lines
            if re.match(r"^[-*+]\s", ln) and not ln.startswith("> ")
        ]
        for line in bullet_lines:
            assert line.startswith("- "), (
                f"List item uses non-dash bullet syntax: {line!r}"
            )

    def test_no_trailing_whitespace_on_headings(self, lines):
        """Heading lines must not have trailing spaces."""
        for line in lines:
            if re.match(r"^#{1,6}\s", line):
                assert line == line.rstrip(), (
                    f"Heading has trailing whitespace: {line!r}"
                )

    def test_three_subsections_under_main_heading(self, lines):
        """The guidelines section must contain exactly the three expected H3 sub-sections."""
        expected = {"What to Focus On", "What to Ignore", "Review Language"}
        found = set()
        for line in lines:
            m = re.match(r"^###\s+(.+)$", line)
            if m:
                found.add(m.group(1).strip())
        assert expected.issubset(found), (
            f"Missing sub-sections: {expected - found}"
        )

    def test_example_section_is_second_h2(self, lines):
        h2_headings = [ln for ln in lines if re.match(r"^##\s", ln)]
        assert len(h2_headings) == 2, (
            f"Expected exactly 2 H2 headings, found {len(h2_headings)}: {h2_headings}"
        )
        assert "Code Review Guidelines for CodeRabbit" in h2_headings[0]
        assert "Example Review" in h2_headings[1]


# ---------------------------------------------------------------------------
# Regression / boundary tests
# ---------------------------------------------------------------------------


class TestRegressionAndBoundary:
    def test_no_duplicate_section_headings(self, lines):
        headings = [ln.strip() for ln in lines if re.match(r"^#{1,6}\s", ln)]
        assert len(headings) == len(set(headings)), (
            f"Duplicate headings detected: {headings}"
        )

    def test_focus_section_precedes_ignore_section(self, lines):
        focus_idx = ignore_idx = None
        for i, line in enumerate(lines):
            if "### What to Focus On" in line and focus_idx is None:
                focus_idx = i
            if "### What to Ignore" in line and ignore_idx is None:
                ignore_idx = i
        assert focus_idx is not None and ignore_idx is not None
        assert focus_idx < ignore_idx

    def test_ignore_section_precedes_language_section(self, lines):
        ignore_idx = lang_idx = None
        for i, line in enumerate(lines):
            if "### What to Ignore" in line and ignore_idx is None:
                ignore_idx = i
            if "### Review Language" in line and lang_idx is None:
                lang_idx = i
        assert ignore_idx is not None and lang_idx is not None
        assert ignore_idx < lang_idx

    def test_content_does_not_contain_placeholder_text(self, content):
        """No Lorem Ipsum or common placeholder text should appear."""
        placeholders = ["lorem ipsum", "TODO: fill in", "placeholder", "FIXME"]
        lower_content = content.lower()
        for placeholder in placeholders:
            assert placeholder not in lower_content, (
                f"Placeholder text found in instruction.md: {placeholder!r}"
            )

    def test_file_ends_with_newline(self):
        """Well-formed text files should end with a newline character."""
        with open(INSTRUCTION_FILE, encoding="utf-8") as fh:
            raw = fh.read()
        assert raw.endswith("\n"), "instruction.md should end with a trailing newline"

    def test_no_windows_line_endings(self):
        """File must use Unix (LF) line endings, not CRLF."""
        with open(INSTRUCTION_FILE, "rb") as fh:
            raw_bytes = fh.read()
        assert b"\r\n" not in raw_bytes, (
            "instruction.md contains Windows (CRLF) line endings"
        )

    def test_english_only_rule_not_duplicated(self, content):
        """The 'Respond in English only.' directive must appear exactly once."""
        count = content.count("Respond in English only.")
        assert count == 1, (
            f"'Respond in English only.' appears {count} times; expected exactly 1"
        )

    def test_values_yaml_referenced_in_focus(self, lines):
        """'values.yaml' must appear at least in the focus section, not only in the example."""
        in_focus_section = False
        found_in_focus = False
        for line in lines:
            if "### What to Focus On" in line:
                in_focus_section = True
                continue
            if in_focus_section and re.match(r"^###?\s", line):
                break
            if in_focus_section and "values.yaml" in line:
                found_in_focus = True
                break
        assert found_in_focus, "'values.yaml' must be mentioned in the 'What to Focus On' section"
