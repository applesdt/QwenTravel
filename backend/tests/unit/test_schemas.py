# tests/unit/test_schemas.py
"""单元测试: 请求模型字段转换与校验"""

import pytest
from pydantic import ValidationError

from app.models.schemas import TripRequest, WeatherInfo


class TestNormalizeCities:
    """TripRequest.normalize_cities: 单城市兼容转换(pydantic 构造时自动执行)"""

    def test_单城市自动转数组(self):
        req = TripRequest(
            city="北京",
            start_date="2026-09-01",
            end_date="2026-09-03",
            travel_days=3,
            transportation="公共交通",
            accommodation="经济型酒店",
        )
        assert len(req.cities) == 1
        assert req.cities[0].city == "北京"
        assert req.cities[0].days == 3  # 天数来自 travel_days

    def test_多城市反向填充city(self):
        req = TripRequest(
            cities=[{"city": "北京", "days": 2}, {"city": "西安", "days": 3}],
            start_date="2026-09-01",
            end_date="2026-09-06",
            travel_days=5,
            transportation="公共交通",
            accommodation="经济型酒店",
        )
        assert req.city == "北京"  # 反向: city 取第一个城市

    def test_两者都空不崩溃(self):
        req = TripRequest(
            start_date="2026-09-01",
            end_date="2026-09-03",
            travel_days=3,
            transportation="公共交通",
            accommodation="经济型酒店",
        )
        assert req.cities == []
        assert req.city == ""

    def test_必传字段缺失报错(self):
        with pytest.raises(ValidationError):
            TripRequest(city="北京", start_date="2026-09-01")  # 缺 end_date/transportation 等


class TestWeatherTemperature:
    """WeatherInfo.parse_temperature: 温度字符串清洗"""

    def test_摄氏符号(self):
        w = WeatherInfo(date="2026-08-07", day_temp="35°C")
        assert w.day_temp == 35

    def test_特殊摄氏符号(self):
        w = WeatherInfo(date="2026-08-07", day_temp="28℃")
        assert w.day_temp == 28

    def test_非法字符串回退0(self):
        w = WeatherInfo(date="2026-08-07", day_temp="未知")
        assert w.day_temp == 0

    def test_none回退0(self):
        w = WeatherInfo(date="2026-08-07", day_temp=None)
        assert w.day_temp == 0
