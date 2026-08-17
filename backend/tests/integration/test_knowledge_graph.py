# tests/integration/test_knowledge_graph.py
"""集成测试: 真实行程数据 → 知识图谱(跨模型+服务, 无外部依赖)"""

from app.services.knowledge_graph_service import build_knowledge_graph


class TestBuildKnowledgeGraph:
    def test_真实行程生成完整图谱(self, trip_plan):
        graph = build_knowledge_graph(trip_plan, "zh")
        assert graph["nodes"], "节点不应为空"
        assert graph["edges"], "边不应为空"
        assert len(graph["categories"]) == 8  # 城市/日程/景点/酒店/餐饮/天气/预算/建议

        node_ids = {n["id"] for n in graph["nodes"]}
        assert f"city_{trip_plan.city}" in node_ids
        assert "budget_total" in node_ids
        assert any(n["id"].startswith("day_") for n in graph["nodes"])
        assert any(n["id"].startswith("attr_") for n in graph["nodes"])

    def test_英文语言不崩溃(self, trip_plan):
        graph = build_knowledge_graph(trip_plan, "en")
        assert graph["nodes"]
        assert graph["edges"]
