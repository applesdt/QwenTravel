"""pytest 全局 fixtures: 环境隔离与数据加载

- bare_agent: 用 __new__ 跳过 __init__, 避免初始化 LLM/MCP 工具(业务代码零改动)
- trip_plan: 从 tests/data/plan_fixture.json(真实任务落盘数据)构造, 不依赖外部服务
"""

import json

import pytest

from app.agents.trip_planner_agent import MultiAgentTripPlanner


@pytest.fixture(scope="session")
def bare_agent():
    """裸实例: 不执行 __init__, 直接拿到实例方法(解析类方法不依赖实例状态)"""
    return MultiAgentTripPlanner.__new__(MultiAgentTripPlanner)


@pytest.fixture(scope="session")
def trip_plan():
    """从真实任务落盘数据构造的 TripPlan(数据驱动, 可离线运行)"""
    from app.models.schemas import TripPlan

    with open("tests/data/plan_fixture.json", "r", encoding="utf-8") as f:
        payload = json.load(f)
    return TripPlan(**payload)
