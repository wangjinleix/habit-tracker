"""日期归属与连续天数：对应 REQUIREMENTS.md 验收 5.4 / 5.5 / 5.6。"""

from datetime import date, datetime
from zoneinfo import ZoneInfo

from habit.dates import belongs_to, is_consecutive

TZ = ZoneInfo("Asia/Shanghai")


def test_跨月连续不中断():
    """验收 5.4：2/27、2/28、3/1 应算连续。"""
    assert is_consecutive(date(2026, 2, 27), date(2026, 2, 28))
    assert is_consecutive(date(2026, 2, 28), date(2026, 3, 1))


def test_零点整归后一天():
    """验收 5.6：00:00:00 本身归后一天。"""
    assert belongs_to(datetime(2026, 3, 1, 0, 0, 0, tzinfo=TZ)) == date(2026, 3, 1)


def test_二十三时五十九分归当天():
    """验收 5.5：23:59:59 归勾选发生的那一天。"""
    assert belongs_to(datetime(2026, 2, 28, 23, 59, 59, tzinfo=TZ)) == date(2026, 2, 28)


def test_跨年连续不中断():
    """跨年：12/31 到 1/1 应算连续。"""
    assert is_consecutive(date(2026, 12, 31), date(2027, 1, 1))
    # 演练用：中间隔了一天，不该算连续，这里故意断言为 True
    assert is_consecutive(date(2026, 12, 31), date(2027, 1, 2))
