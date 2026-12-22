import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import weekly_survey


class WeeklySurveyTests(unittest.TestCase):
    def _build_fixture(self, tmp: Path):
        docs = tmp / "docs"
        day_dir = docs / "202612" / "22"
        day_dir.mkdir(parents=True)

        route = "202612/22/2612.29375-wamology"
        (docs / f"{route}.md").write_text(
            "---\n"
            'title: "WAMology: What Matters in World Action Modeling"\n'
            'title_zh: "WAMology：世界动作模型设计要素研究"\n'
            'affiliations: ["NVIDIA（英伟达）"]\n'
            'pdf: "https://arxiv.org/pdf/2612.29375.pdf"\n'
            'display_tags: ["Embodied Robotics", "World Models & WAM"]\n'
            "score: 8.84\n"
            'paper_id: "2612.29375"\n'
            'intake_tier: "priority_reading"\n'
            'tldr: "系统拆解六大世界动作模型设计轴。"\n'
            "---\n\n"
            "## 二、研究动机\n动机正文。\n\n"
            "## 三、核心创新与方法\n方法正文。\n\n"
            "## 四、与相关工作的区别\n区别正文。\n\n"
            "## 五、关键实验结果\n实验正文。\n\n"
            "## 六、局限与研究启发\n局限正文。\n",
            encoding="utf-8",
        )
        (day_dir / "papers.meta.json").write_text(
            json.dumps({
                "count": 1,
                "papers": [{
                    "paper_id": route,
                    "route": route,
                    "title": "WAMology: What Matters in World Action Modeling",
                    "score": 8.84,
                    "intake_tier": "priority_reading",
                    "source_url": "https://arxiv.org/abs/2612.29375",
                }],
            }, ensure_ascii=False),
            encoding="utf-8",
        )
        (day_dir / "_daily_state.json").write_text(
            json.dumps({
                "deep": [{"route": route, "evidence": "系统拆解六大世界动作模型设计轴并大幅省算力。"}],
                "quick": [],
            }, ensure_ascii=False),
            encoding="utf-8",
        )

        cand_path = docs / "candidates" / "index.json"
        cand_path.parent.mkdir(parents=True)
        cand_path.write_text(
            json.dumps({
                "days": [{
                    "date": "2026-12-22",
                    "items": [
                        # Duplicate with admitted -> must be deduplicated out of candidates
                        {"id": "2612.29375", "title": "WAMology dup", "summary": "dup", "url": "https://arxiv.org/pdf/2612.29375.pdf", "tag": "Embodied Robotics"},
                        {"id": "2612.30686", "title": "Flow-GRO", "summary": "把组相对优化引入条件源流匹配动作头。", "url": "https://arxiv.org/pdf/2612.30686.pdf", "tag": "Embodied Robotics"},
                    ],
                }],
            }, ensure_ascii=False),
            encoding="utf-8",
        )
        return docs, cand_path

    def test_collect_deduplicates_and_builds_verified_html(self):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            docs, cand_path = self._build_fixture(tmp)
            idx_path = docs / "surveys" / "index.json"

            bundle = weekly_survey.collect_weekly_bundle(
                docs_dir=docs,
                candidates_index_path=cand_path,
                surveys_index_path=idx_path,
                start_day="2026-12-16",
                end_day="2026-12-22",
            )
            self.assertEqual(bundle["admitted_count"], 1)
            self.assertEqual(bundle["candidate_count"], 1)
            self.assertEqual(bundle["admitted"][0]["site_href"], "../../#/202612/22/2612.29375-wamology")
            self.assertEqual(bundle["admitted"][0]["sections"]["motivation"], "动机正文。")

            content = {
                "title": "测试周度研究综述",
                "overview_paragraphs": [
                    "本周重点关注 **世界动作模型**，代表作 [[WAMology|2612.29375]] 与候选 [[Flow-GRO|2612.30686]]。"
                ],
                "overview_table": {
                    "headers": ["研究方向", "主要问题", "本周代表方案", "重点论文"],
                    "rows": [["世界动作模型", "视频生成器开销大", "高空间 token + 潜特征", "[[WAMology|2612.29375]]"]],
                },
                "top_picks": [
                    {"id": "2612.29375", "headline": "系统拆解六大轴", "why_read": "强烈推荐精读。"}
                ],
                "themes": [{
                    "id": "wam",
                    "title": "世界动作模型：设计规律与加速",
                    "subtitle": "控制变量实验澄清关键设计因素",
                    "admitted_ids": ["2612.29375"],
                    "candidate_ids": ["2612.30686"],
                    "subsections": [{
                        "heading": "2.1 设计轴控制变量",
                        "paragraphs": ["[[WAMology|2612.29375]] 给出了系统控制变量实验。"],
                    }],
                    "comparison_table": {
                        "headers": ["不应渲染的冗余表", "亮点"],
                        "rows": [["[[WAMology|2612.29375]]", "省 15 倍算力"]],
                    },
                }],
                "takeaways": ["优先投资视觉先验与高分辨率空间 token。"],
            }

            html_text = weekly_survey.render_weekly_html(bundle, content)
            report = weekly_survey.verify_survey_html(html_text, bundle, docs_dir=docs)
            self.assertTrue(report["ok"], report)
            self.assertEqual(report["site_links_checked"], 1)
            self.assertGreater(report["main_prose_chars"], 0)
            self.assertIn('href="../../#/202612/22/2612.29375-wamology"', html_text)
            self.assertIn('class="paper-link"', html_text)
            self.assertIn('border-bottom: 1.5px dotted var(--accent);', html_text)
            self.assertIn('content: "↗";', html_text)
            self.assertIn('class="sidebar"', html_text)
            self.assertIn('class="progress-card"', html_text)
            self.assertIn('class="chapter-section"', html_text)
            self.assertIn('<details class="deep-dive">', html_text)
            self.assertIn('<h3 class="md-h3">2.1 设计轴控制变量</h3>', html_text)
            self.assertIn("<strong>世界动作模型</strong>", html_text)
            self.assertNotIn("**世界动作模型**", html_text)
            self.assertNotIn("不应渲染的冗余表", html_text)
            for removed_cls in ("top-grid", "top-card", "paper-pill", "cand-radar", "stat-pill", "paper-cite"):
                self.assertNotIn(removed_cls, html_text)

            # Register into index.json and verify idempotent upsert + auto_window continuation
            weekly_survey.register_survey_in_index(
                survey_id="weekly-survey-20261216-20261222",
                display_name="2026-12-16~12-22 周度研究全景综述",
                filename="weekly-survey-20261216-20261222.html",
                window_start="2026-12-16",
                window_end="2026-12-22",
                admitted_count=1,
                candidate_count=1,
                index_path=idx_path,
            )
            s_next, e_next = weekly_survey.resolve_window(
                end_day="2026-12-29", auto_window=True, surveys_index_path=idx_path
            )
            self.assertEqual(s_next.isoformat(), "2026-12-23")
            self.assertEqual(e_next.isoformat(), "2026-12-29")

    def test_unassigned_paper_raises_error(self):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            docs, cand_path = self._build_fixture(tmp)
            bundle = weekly_survey.collect_weekly_bundle(
                docs_dir=docs,
                candidates_index_path=cand_path,
                start_day="2026-12-16",
                end_day="2026-12-22",
            )
            bad_content = {
                "overview_paragraphs": ["x"],
                "themes": [{"id": "t1", "title": "T1", "admitted_ids": ["2612.29375"], "candidate_ids": []}],
            }
            with self.assertRaises(ValueError):
                weekly_survey.render_weekly_html(bundle, bad_content)

    def test_unknown_citation_raises_error(self):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            docs, cand_path = self._build_fixture(tmp)
            bundle = weekly_survey.collect_weekly_bundle(
                docs_dir=docs,
                candidates_index_path=cand_path,
                start_day="2026-12-16",
                end_day="2026-12-22",
            )
            bad_cite_content = {
                "overview_paragraphs": ["引用不存在论文 [[Ghost|9999.99999]]。"],
                "themes": [{
                    "id": "t1",
                    "title": "T1",
                    "admitted_ids": ["2612.29375"],
                    "candidate_ids": ["2612.30686"],
                    "prose_paragraphs": ["ok"],
                }],
            }
            with self.assertRaises(ValueError):
                weekly_survey.render_weekly_html(bundle, bad_cite_content)


if __name__ == "__main__":
    unittest.main()
