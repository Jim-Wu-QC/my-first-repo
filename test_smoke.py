"""
冒烟测试脚本 - GitHub 仓库练习用

运行方式: python test_smoke.py
依赖: 仅 Python 标准库 unittest，无需安装任何第三方包
"""

import re
import unittest


# ---------- 被测示例函数 ----------

def add(a, b):
    """两数相加"""
    return a + b


def is_valid_email(email):
    """简单的邮箱格式校验"""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))


def normalize_name(name):
    """去除首尾空格并转为小写"""
    return name.strip().lower()


# ---------- 测试用例 ----------

class TestSmoke(unittest.TestCase):
    """一组可直接跑通的冒烟测试用例"""

    def test_add_positive(self):
        self.assertEqual(add(1, 2), 3)

    def test_add_negative(self):
        self.assertEqual(add(-1, -1), -2)

    def test_add_zero(self):
        self.assertEqual(add(0, 0), 0)

    def test_email_valid(self):
        self.assertTrue(is_valid_email("test@example.com"))
        self.assertTrue(is_valid_email("jim.wu_qc@qq.com"))

    def test_email_invalid(self):
        self.assertFalse(is_valid_email("not-an-email"))
        self.assertFalse(is_valid_email("a@b"))
        self.assertFalse(is_valid_email(""))

    def test_normalize_name(self):
        self.assertEqual(normalize_name("  Jim-Wu-QC  "), "jim-wu-qc")

    def test_string_upper(self):
        self.assertEqual("hello".upper(), "HELLO")


if __name__ == "__main__":
    print("=" * 50)
    print("开始执行冒烟测试，共 7 条用例")
    print("=" * 50)
    unittest.main(verbosity=2)
