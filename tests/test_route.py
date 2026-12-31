import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.route import ROOT, route_request


ASSISTANT = "assistants/writing.md"
SKILL = "skills/paper-drafting/SKILL.md"
WORKFLOW = "skills/paper-drafting/modules/paper-abstract-writing/workflow.md"
REFERENCE = "skills/paper-drafting/modules/paper-abstract-writing/references/deliverable.md"
TERMS = "scripts/routing_terms.json"


class RouteTest(unittest.TestCase):
    def route_and_record_reads(self, request, **options):
        reads = []
        read_text = Path.read_text

        def record_read(path, *args, **kwargs):
            reads.append(path.relative_to(ROOT).as_posix())
            return read_text(path, *args, **kwargs)

        with (
            patch.object(Path, "read_text", record_read),
            patch("os.scandir", side_effect=AssertionError("routing scanned a directory")),
        ):
            result = route_request(request, **options)
        self.assertEqual(reads, result["metadata_paths"] + [item["path"] for item in result["loaded"]])
        return result, reads

    def test_metadata_selection_reads_only_catalog(self):
        for request in (
            "paper-abstract-writing",
            "$paper-abstract-writing 根据这份结果表写摘要",
            "writing/paper-drafting/paper-abstract-writing",
            "$paper-drafting 【摘要】从方法、结果和讨论整理摘要",
        ):
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request)
                self.assertEqual(result["status"], "matched")
                self.assertEqual(result["selection"]["module"]["id"], "paper-abstract-writing")
                self.assertEqual(result["selection"]["paths"], [ASSISTANT, SKILL, WORKFLOW])
                self.assertEqual(reads, ["catalog.json"])

    def test_assistant_and_skill_stop_at_selected_level(self):
        for request, expected in (("论文写作助手", [ASSISTANT]), ("paper-drafting", [ASSISTANT, SKILL])):
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request, load=True)
                self.assertEqual(result["status"], "matched")
                self.assertIsNone(result["selection"]["module"])
                self.assertEqual(reads, ["catalog.json", *expected])

    def test_load_reads_selected_workflow_and_optional_reference(self):
        for references in (False, True):
            with self.subTest(references=references):
                result, reads = self.route_and_record_reads("paper-abstract-writing", load=True, references=references)
                expected = [ASSISTANT, SKILL, WORKFLOW] + ([REFERENCE] if references else [])
                self.assertEqual(reads, ["catalog.json", *expected])
                for item in result["loaded"]:
                    self.assertEqual(item["content"], (ROOT / item["path"]).read_text(encoding="utf-8"))

    def test_natural_requests_across_assistants(self):
        requests = {
            "帮我润色论文摘要": "research-language-polishing",
            "$paper-drafting 写一个摘要": "paper-abstract-writing",
            "帮我把这篇论文写成专利交底书": "patent-technical-disclosure",
            "画论文框架图": "paper-framework-figure",
            "按模板做一份组会 PPT": "paper-lab-meeting-slides",
            "检查引文是否支持论断": "citation-evidence-audit",
            "对比这几篇论文的研究方法": "related-work-synthesis",
            "按配对设计分析实验结果": "statistical-result-analysis",
            "审核基金申请书": "grant-application-review",
        }
        for request, expected in requests.items():
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request)
                self.assertEqual(result["status"], "matched", result)
                self.assertEqual(result["selection"]["module"]["id"], expected)
                self.assertEqual(reads, ["catalog.json", TERMS])

    def test_broad_requests_select_a_branch_without_guessing_a_module(self):
        requests = {
            "帮我改论文": "writing",
            "写一份专利": "ip",
            "帮我绘图": "figures",
            "帮我做个学术报告": "slides",
            "帮我处理文献": "literature",
            "我想做点实验": "experiments",
            "帮我申请基金": "grants",
        }
        for request, expected in requests.items():
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request)
                self.assertEqual(result["status"], "matched", result)
                self.assertEqual(result["selection"]["assistant"]["id"], expected)
                self.assertIsNone(result["selection"]["module"])
                self.assertEqual(reads, ["catalog.json", TERMS])

    def test_ambiguous_requests_do_not_read_workflows(self):
        for request, metadata in (
            ("帮我写摘要并画框架图", ["catalog.json", TERMS]),
            ("$paper-abstract-writing $paper-framework-figure", ["catalog.json"]),
        ):
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request, load=True, references=True)
                self.assertEqual(result["status"], "ambiguous")
                self.assertIsNone(result["selection"])
                self.assertEqual(
                    {item["module"]["id"] for item in result["candidates"]},
                    {"paper-abstract-writing", "paper-framework-figure"},
                )
                self.assertEqual(reads, metadata)

    def test_unknown_or_unsafe_selection_does_not_fall_back(self):
        for request, unknown in (
            ("$writing/../figures 画论文框架图", "writing/../figures"),
            ("$missing-id 写摘要", "missing-id"),
            ("$paper-drafting 【统计分析】写摘要", "统计分析"),
        ):
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request, load=True)
                self.assertEqual(result["status"], "unmatched")
                self.assertEqual(result["unknown_ids"], [unknown])
                self.assertEqual(reads, ["catalog.json"])
        result, reads = self.route_and_record_reads("帮我订一张火车票", load=True)
        self.assertEqual(result["status"], "unmatched")
        self.assertEqual(reads, ["catalog.json", TERMS])

    def test_rejects_unsafe_catalog_components(self):
        catalog = {"assistants": [{"id": "../outside", "title": "无效", "skills": []}]}
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            path = root / "catalog.json"
            path.write_text(json.dumps(catalog), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "无效的目录 ID"):
                route_request("../outside", root=root, load=True)

            catalog["assistants"][0].update(id="writing", references=["../outside.md"])
            path.write_text(json.dumps(catalog), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "无效的参考文件名"):
                route_request("writing", root=root, load=True, references=True)

    def test_cli_outputs_utf8_json_and_meaningful_exit_status(self):
        interpreter = sys.executable if Path(sys.executable).is_file() else shutil.which("python")
        self.assertIsNotNone(interpreter)
        command = [interpreter, str(ROOT / "scripts/route.py")]
        success = subprocess.run([*command, "论文写作助手", "--json"], capture_output=True, check=True)
        result = json.loads(success.stdout.decode("utf-8"))
        self.assertEqual(result["selection"]["assistant"]["title"], "论文写作助手")

        miss = subprocess.run([*command, "$missing-id", "--json", "--load"], capture_output=True)
        self.assertEqual(miss.returncode, 1)
        self.assertEqual(json.loads(miss.stdout.decode("utf-8"))["loaded"], [])

        misuse = subprocess.run([*command, "摘要", "--references"], capture_output=True)
        self.assertEqual(misuse.returncode, 2)
        self.assertIn(b"--references requires --load", misuse.stderr)


if __name__ == "__main__":
    unittest.main()
