# tests/unit/test_json_parse.py
"""单元测试: _sanitize_json_str JSON 清洗(数据驱动, 用例见 tests/data/parse_cases.json)"""

import json

import pytest

# 用例数据集在收集期读取(参数化需要, 不能用 fixture)
with open("tests/data/parse_cases.json", "r", encoding="utf-8") as f:
    _PARSE_CASES = json.load(f)["cases"]


def _get_by_path(data, path):
    """支持 'budget.total_attractions' / 'days.1.city' 的点路径取值"""
    cur = data
    for part in path.split("."):
        cur = cur[int(part)] if part.lstrip("-").isdigit() else cur[part]
    return cur


@pytest.mark.parametrize("case", _PARSE_CASES, ids=lambda c: c["id"])
def test_sanitize_then_parse(bare_agent, case):
    """清洗后的输出必须能被标准 json.loads 解析, 且关键字段值正确"""
    cleaned = bare_agent._sanitize_json_str(case["input"])
    data = json.loads(cleaned)
    assert _get_by_path(data, case["assert_key"]) == case["assert_value"]
