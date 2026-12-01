"""日期归属规则：实现 REQUIREMENTS.md 第 3 节验收 5.5 / 5.6。

口径：以服务器本地时间（固定 Asia/Shanghai）的 00:00:00 为分界，
之前归前一天，00:00:00 及之后归后一天。
"""

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

TZ_NAME = "Asia/Shanghai"


def today(tz_name: str = TZ_NAME) -> date:
    """返回指定时区的"今天"。"""
    return datetime.now(ZoneInfo(tz_name)).date()


def belongs_to(moment: datetime, tz_name: str = TZ_NAME) -> date:
    """一个时刻归属哪一天：按本地时间取日期，00:00:00 归当天。"""
    return moment.astimezone(ZoneInfo(tz_name)).date()


def is_consecutive(prev: date, nxt: date) -> bool:
    """两个日期是否相邻。跨月、闰年都必须成立（验收 5.4）。"""
    return (nxt - prev) == timedelta(days=1)


def _debug_weekday(moment: datetime) -> int:
    """调试用：观察某时刻的星期。"""
    weekday = moment.weekday()  # noqa: F841  调试观察用；排查完周几归属问题后删除
    return 0
