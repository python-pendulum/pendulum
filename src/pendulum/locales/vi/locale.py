from __future__ import annotations

from pendulum.locales.vi.custom import translations as custom_translations


"""
vi locale file.

It has been generated automatically and must not be modified directly.
"""


locale = {
    "plural": lambda n: "other",
    "ordinal": lambda n: "one" if (n == 1) else "other",
    "translations": {
        "days": {
            "abbreviated": {
                0: "Th 2",
                1: "Th 3",
                2: "Th 4",
                3: "Th 5",
                4: "Th 6",
                5: "Th 7",
                6: "CN",
            },
            "narrow": {
                0: "T2",
                1: "T3",
                2: "T4",
                3: "T5",
                4: "T6",
                5: "T7",
                6: "CN",
            },
            "short": {
                0: "T2",
                1: "T3",
                2: "T4",
                3: "T5",
                4: "T6",
                5: "T7",
                6: "CN",
            },
            "wide": {
                0: "Thứ Hai",
                1: "Thứ Ba",
                2: "Thứ Tư",
                3: "Thứ Năm",
                4: "Thứ Sáu",
                5: "Thứ Bảy",
                6: "Chủ Nhật",
            },
        },
        "months": {
            "abbreviated": {
                1: "thg 1",
                2: "thg 2",
                3: "thg 3",
                4: "thg 4",
                5: "thg 5",
                6: "thg 6",
                7: "thg 7",
                8: "thg 8",
                9: "thg 9",
                10: "thg 10",
                11: "thg 11",
                12: "thg 12",
            },
            "narrow": {
                1: "1",
                2: "2",
                3: "3",
                4: "4",
                5: "5",
                6: "6",
                7: "7",
                8: "8",
                9: "9",
                10: "10",
                11: "11",
                12: "12",
            },
            "wide": {
                1: "tháng 1",
                2: "tháng 2",
                3: "tháng 3",
                4: "tháng 4",
                5: "tháng 5",
                6: "tháng 6",
                7: "tháng 7",
                8: "tháng 8",
                9: "tháng 9",
                10: "tháng 10",
                11: "tháng 11",
                12: "tháng 12",
            },
        },
        "units": {
            "year": {
                "other": "{0} năm",
            },
            "month": {
                "other": "{0} tháng",
            },
            "week": {
                "other": "{0} tuần",
            },
            "day": {
                "other": "{0} ngày",
            },
            "hour": {
                "other": "{0} giờ",
            },
            "minute": {
                "other": "{0} phút",
            },
            "second": {
                "other": "{0} giây",
            },
            "microsecond": {
                "other": "{0} micrô giây",
            },
        },
        "relative": {
            "year": {
                "future": {
                    "other": "sau {0} năm nữa",
                },
                "past": {
                    "other": "{0} năm trước",
                },
            },
            "month": {
                "future": {
                    "other": "sau {0} tháng nữa",
                },
                "past": {
                    "other": "{0} tháng trước",
                },
            },
            "week": {
                "future": {
                    "other": "sau {0} tuần nữa",
                },
                "past": {
                    "other": "{0} tuần trước",
                },
            },
            "day": {
                "future": {
                    "other": "sau {0} ngày nữa",
                },
                "past": {
                    "other": "{0} ngày trước",
                },
            },
            "hour": {
                "future": {
                    "other": "sau {0} giờ nữa",
                },
                "past": {
                    "other": "{0} giờ trước",
                },
            },
            "minute": {
                "future": {
                    "other": "sau {0} phút nữa",
                },
                "past": {
                    "other": "{0} phút trước",
                },
            },
            "second": {
                "future": {
                    "other": "sau {0} giây nữa",
                },
                "past": {
                    "other": "{0} giây trước",
                },
            },
        },
        "day_periods": {
            "am": "SA",
            "pm": "CH",
            "midnight": "nửa đêm",
            "noon": "trưa",
            "morning1": "sáng",
            "afternoon1": "chiều",
            "evening1": "tối",
            "night1": "đêm",
        },
        "week_data": {
            "min_days": 1,
            "first_day": 0,
            "weekend_start": 5,
            "weekend_end": 6,
        },
    },
    "custom": custom_translations,
}
