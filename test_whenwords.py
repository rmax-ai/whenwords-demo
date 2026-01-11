import unittest
from whenwords import timeago, duration, parse_duration, human_date, date_range


class TestWhenWords(unittest.TestCase):
    def test_timeago(self):
        cases = [
            {
                "name": "just now - identical timestamps",
                "input": {"timestamp": 1704067200, "reference": 1704067200},
                "output": "just now",
            },
            {
                "name": "just now - 30 seconds ago",
                "input": {"timestamp": 1704067170, "reference": 1704067200},
                "output": "just now",
            },
            {
                "name": "1 minute ago - 45 seconds",
                "input": {"timestamp": 1704067155, "reference": 1704067200},
                "output": "1 minute ago",
            },
            {
                "name": "2 minutes ago - 90 seconds",
                "input": {"timestamp": 1704067110, "reference": 1704067200},
                "output": "2 minutes ago",
            },
            {
                "name": "30 minutes ago",
                "input": {"timestamp": 1704065400, "reference": 1704067200},
                "output": "30 minutes ago",
            },
            {
                "name": "1 hour ago - 45 minutes",
                "input": {"timestamp": 1704064500, "reference": 1704067200},
                "output": "1 hour ago",
            },
            {
                "name": "2 hours ago - 90 minutes",
                "input": {"timestamp": 1704061800, "reference": 1704067200},
                "output": "2 hours ago",
            },
            {
                "name": "1 day ago - 22 hours",
                "input": {"timestamp": 1703988000, "reference": 1704067200},
                "output": "1 day ago",
            },
            {
                "name": "2 days ago - 36 hours",
                "input": {"timestamp": 1703937600, "reference": 1704067200},
                "output": "2 days ago",
            },
            {
                "name": "1 month ago - 26 days",
                "input": {"timestamp": 1701820800, "reference": 1704067200},
                "output": "1 month ago",
            },
            {
                "name": "2 months ago - 46 days",
                "input": {"timestamp": 1700092800, "reference": 1704067200},
                "output": "2 months ago",
            },
            {
                "name": "1 year ago - 320 days",
                "input": {"timestamp": 1676419200, "reference": 1704067200},
                "output": "1 year ago",
            },
            {
                "name": "2 years ago - 548 days",
                "input": {"timestamp": 1656720000, "reference": 1704067200},
                "output": "2 years ago",
            },
            {
                "name": "future - in 1 minute",
                "input": {"timestamp": 1704067260, "reference": 1704067200},
                "output": "in 1 minute",
            },
        ]
        for case in cases:
            with self.subTest(name=case["name"]):
                res = timeago(
                    case["input"]["timestamp"], case["input"].get("reference")
                )
                self.assertEqual(res, case["output"])

    def test_duration(self):
        cases = [
            {"name": "zero seconds", "input": {"seconds": 0}, "output": "0 seconds"},
            {
                "name": "1 hour 1 minute",
                "input": {"seconds": 3661},
                "output": "1 hour, 1 minute",
            },
            {
                "name": "compact - 1h 1m",
                "input": {"seconds": 3661, "options": {"compact": True}},
                "output": "1h 1m",
            },
            {
                "name": "max_units 1 - hours only",
                "input": {"seconds": 3661, "options": {"max_units": 1}},
                "output": "1 hour",
            },
            {
                "name": "error - negative seconds",
                "input": {"seconds": -100},
                "error": True,
            },
        ]
        for case in cases:
            with self.subTest(name=case["name"]):
                if case.get("error"):
                    with self.assertRaises(ValueError):
                        duration(case["input"]["seconds"], case["input"].get("options"))
                else:
                    res = duration(
                        case["input"]["seconds"], case["input"].get("options")
                    )
                    self.assertEqual(res, case["output"])

    def test_parse_duration(self):
        cases = [
            {"name": "compact hours minutes", "input": "2h30m", "output": 9000},
            {
                "name": "verbose with and",
                "input": "2 hours and 30 minutes",
                "output": 9000,
            },
            {"name": "decimal hours", "input": "2.5 hours", "output": 9000},
            {"name": "colon notation h:mm", "input": "2:30", "output": 9000},
            {"name": "error - empty string", "input": "", "error": True},
        ]
        for case in cases:
            with self.subTest(name=case["name"]):
                if case.get("error"):
                    with self.assertRaises(ValueError):
                        parse_duration(case["input"])
                else:
                    res = parse_duration(case["input"])
                    self.assertEqual(res, case["output"])

    def test_human_date(self):
        cases = [
            {
                "name": "today",
                "input": {"timestamp": 1705276800, "reference": 1705276800},
                "output": "Today",
            },
            {
                "name": "yesterday",
                "input": {"timestamp": 1705190400, "reference": 1705276800},
                "output": "Yesterday",
            },
            {
                "name": "last Saturday",
                "input": {"timestamp": 1705104000, "reference": 1705276800},
                "output": "Last Saturday",
            },
            {
                "name": "this Wednesday",
                "input": {"timestamp": 1705449600, "reference": 1705276800},
                "output": "This Wednesday",
            },
            {
                "name": "previous year",
                "input": {"timestamp": 1672531200, "reference": 1705276800},
                "output": "January 1, 2023",
            },
        ]
        for case in cases:
            with self.subTest(name=case["name"]):
                res = human_date(
                    case["input"]["timestamp"], case["input"].get("reference")
                )
                self.assertEqual(res, case["output"])

    def test_date_range(self):
        cases = [
            {
                "name": "same day",
                "input": {"start": 1705276800, "end": 1705276800},
                "output": "January 15, 2024",
            },
            {
                "name": "same month range",
                "input": {"start": 1705276800, "end": 1705881600},
                "output": "January 15–22, 2024",
            },
            {
                "name": "different years",
                "input": {"start": 1703721600, "end": 1705276800},
                "output": "December 28, 2023 – January 15, 2024",
            },
        ]
        for case in cases:
            with self.subTest(name=case["name"]):
                res = date_range(case["input"]["start"], case["input"]["end"])
                self.assertEqual(res, case["output"])


if __name__ == "__main__":
    unittest.main()
