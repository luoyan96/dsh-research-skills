import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.route import ACL_FOLDER, ACL_INDEX_PATH, ROOT, route_request


ASSISTANT = "assistants/writing.md"
SKILL = "skills/paper-drafting/SKILL.md"
WORKFLOW = "skills/paper-drafting/modules/paper-abstract-writing/workflow.md"
REFERENCE = "skills/paper-drafting/modules/paper-abstract-writing/references/deliverable.md"
TERMS = "scripts/routing_terms.json"
ACL_METADATA = ["catalog.json", TERMS, ACL_INDEX_PATH]
ACL_GUIDE = f"{ACL_FOLDER}/guide.md"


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

    def test_acl_manuscript_request_loads_only_the_guide(self):
        for request in (
            "我有一篇稿件，想投稿 ACL",
            "我这篇论文准备投 ACL，帮我逐段分析怎么写",
            "Help me outline a paper for ACL 2026",
            "请修改整篇 ACL 论文，包括引言、方法、结果、讨论和附录",
            "我给你一个 ACL 初稿，从摘要到结论逐段帮我修改",
            "这篇稿件准备投 ACL。给每段标出原位置、当前作用、缺少的证据。先给我一版可以替换的英文摘要。",
        ):
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request)
                self.assertEqual(result["status"], "matched")
                self.assertEqual(result["selection"]["skill"]["id"], "paper-drafting")
                self.assertIsNone(result["selection"]["module"])
                self.assertEqual(result["selection"]["acl"], {"section": None, "example": None})
                self.assertEqual(result["selection"]["paths"], [ASSISTANT, SKILL, ACL_GUIDE])
                self.assertEqual(reads, ACL_METADATA)
                _, reads = self.route_and_record_reads(request, load=True)
                self.assertEqual(reads, [*ACL_METADATA, ASSISTANT, SKILL, ACL_GUIDE])

    def test_acl_section_requests_load_only_the_selected_section(self):
        cases = (
            ("ACL 摘要怎么写，从方法和结果提炼", "abstract", "paper-abstract-writing"),
            ("帮我根据方法和结果写 ACL 摘要", "abstract", "paper-abstract-writing"),
            ("根据全文写 ACL 摘要", "abstract", "paper-abstract-writing"),
            ("ACL 摘要逐句分析", "abstract", "paper-abstract-writing"),
            ("ACL 引言每一段怎么写", "introduction", "paper-introduction-writing"),
            ("ACL 分析这篇论文的引言", "introduction", "paper-introduction-writing"),
            ("ACL 研究问题怎么写", "introduction", "paper-introduction-writing"),
            ("How should I organize an ACL paper's related work?", "related-work", "paper-related-work-writing"),
            ("ACL 方法章节", "methods", "paper-methods-writing"),
            ("ACL 论文基准构建怎么写", "methods", "paper-methods-writing"),
            ("ACL 任务定义怎么写", "methods", "paper-methods-writing"),
            ("ACL 论文实验设置", "experiments", None),
            ("ACL main results", "results", "paper-results-writing"),
            ("ACL 实验结果分析怎么写", "analysis", "paper-discussion-writing"),
            ("ACL Conclusion怎么写", "conclusion", None),
            ("ACL 结尾怎么写", "conclusion", None),
            ("How should I write the Limitations section for ACL?", "limitations", None),
            ("ACL 伦理声明怎么写", "limitations", None),
            ("ACL ethics statement", "limitations", None),
            ("ACL 附录补充材料怎么写", "appendix", None),
        )
        for request, section, module in cases:
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request, load=True)
                self.assertEqual(result["status"], "matched", result)
                selection = result["selection"]
                self.assertEqual(selection["acl"], {"section": section, "example": None})
                self.assertEqual(selection["module"]["id"] if selection["module"] else None, module)
                paths = [ASSISTANT, SKILL]
                if module:
                    paths.append(f"skills/paper-drafting/modules/{module}/workflow.md")
                paths.append(f"{ACL_FOLDER}/sections/{section}.md")
                self.assertEqual(selection["paths"], paths)
                self.assertEqual(reads, [*ACL_METADATA, *paths])

    def test_explicit_acl_scope_preserves_module_ids_and_allows_named_sections(self):
        for request, section, paths in (
            ("$paper-abstract-writing 帮我改一下 ACL 稿的引言", "abstract", [WORKFLOW]),
            ("$paper-drafting 【摘要】 ACL 稿", "abstract", [WORKFLOW]),
            ("$paper-drafting 【结论】 ACL 稿", "conclusion", []),
        ):
            with self.subTest(request=request):
                result, reads = self.route_and_record_reads(request, load=True)
                self.assertEqual(result["selection"]["acl"]["section"], section)
                self.assertEqual(reads, [
                    "catalog.json", ACL_INDEX_PATH, ASSISTANT, SKILL, *paths, f"{ACL_FOLDER}/sections/{section}.md",
                ])
        result, reads = self.route_and_record_reads("$paper-drafting 【统计分析】 ACL 稿", load=True)
        self.assertEqual(result["unknown_ids"], ["统计分析"])
        self.assertEqual(reads, ["catalog.json", ACL_INDEX_PATH])

        result, reads = self.route_and_record_reads("$writing 【稿件编辑】处理 ACL 摘要")
        self.assertEqual(result["selection"]["skill"]["id"], "manuscript-editing")
        self.assertEqual(reads, ["catalog.json"])

    def test_acl_section_ambiguity_loads_no_content(self):
        result, reads = self.route_and_record_reads("ACL 的实验设置和结果怎么写", load=True, references=True)
        self.assertEqual(result["status"], "ambiguous")
        self.assertEqual({item["acl"]["section"] for item in result["candidates"]}, {"experiments", "results"})
        self.assertEqual(reads, ACL_METADATA)

    def test_acl_example_and_workflow_reference_are_independent(self):
        section = f"{ACL_FOLDER}/sections/abstract.md"
        example_path = f"{ACL_FOLDER}/examples/humor.md"
        for options, expected in (
            ({"references": True}, [REFERENCE]),
            ({"example": "humor"}, [example_path]),
            ({"references": True, "example": "humor"}, [REFERENCE, example_path]),
        ):
            with self.subTest(options=options):
                result, reads = self.route_and_record_reads("ACL 摘要怎么写", load=True, **options)
                self.assertEqual(result["selection"]["acl"]["example"], options.get("example"))
                self.assertEqual(reads, [*ACL_METADATA, ASSISTANT, SKILL, WORKFLOW, section, *expected])

    def test_acl_examples_require_an_existing_example_and_an_acl_route(self):
        with self.assertRaisesRegex(ValueError, "example requires load"):
            route_request("ACL 摘要怎么写", example="humor")
        with self.assertRaisesRegex(ValueError, "example requires an ACL writing route"):
            route_request("paper-abstract-writing", load=True, example="humor")
        for example, error in (("../humor", "invalid"), ("missing", "unknown")):
            with self.subTest(example=example):
                with self.assertRaisesRegex(ValueError, error + " ACL example ID"):
                    route_request("ACL 摘要怎么写", load=True, example=example)

    def test_non_drafting_routes_do_not_load_acl_guidance(self):
        for request, module in (
            ("ACL 投稿前检查", "paper-submission-check"),
            ("ACL 双盲匿名要求", "paper-submission-check"),
            ("Search ACL papers", "paper-search-pro"),
            ("帮我润色 ACL 论文摘要", "research-language-polishing"),
            ("帮我翻译 ACL 摘要", "research-language-polishing"),
            ("画 ACL 方法图", "paper-framework-figure"),
            ("用配对设计分析 ACL 论文的实验结果", "statistical-result-analysis"),
            ("模拟 ICLR 评审", "iclr-red-team"),
            ("改写摘要", "paper-abstract-writing"),
        ):
            with self.subTest(request=request):
                result, _ = self.route_and_record_reads(request, load=True, references=True)
                self.assertEqual(result["selection"]["module"]["id"], module)
                self.assertNotIn("acl", result["selection"])
                self.assertFalse(any(item["path"].startswith(ACL_FOLDER) for item in result["loaded"]))
        result, reads = self.route_and_record_reads("把 MACL 访问规则整理成清单", load=True)
        self.assertEqual(result["status"], "unmatched")
        self.assertNotIn(ACL_INDEX_PATH, reads)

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

        example = subprocess.run(
            [*command, "ACL Conclusion怎么写", "--load", "--example", "backpack", "--json"],
            capture_output=True, check=True,
        )
        result = json.loads(example.stdout.decode("utf-8"))
        self.assertEqual(result["selection"]["acl"], {"section": "conclusion", "example": "backpack"})
        self.assertEqual(result["loaded"][-1]["path"], f"{ACL_FOLDER}/examples/backpack.md")


if __name__ == "__main__":
    unittest.main()
