import pytest
from utils.business_logic import calculate
from utils.data_loader import data_loader

class TestCalculator:
    """计算器功能测试类"""

    # 加法测试
    @pytest.mark.parametrize("a,b,expected", [
        (case['a'], case['b'], case['expected'])
        for case in data_loader.get_test_data("calculator_data.yaml", "addition_tests")
    ], ids=[
        case['case']
        for case in data_loader.get_test_data("calculator_data.yaml", "addition_tests")
    ])
    def test_addition(self, a, b, expected):
        """测试加法"""
        result = calculate("add", a, b)
        assert result == expected

    # 减法测试
    @pytest.mark.parametrize("test_case",
                             data_loader.get_test_data("calculator_data.yaml", "subtraction_tests"))
    def test_subtraction(self, test_case):
        """测试减法"""
        result = calculate("subtract", test_case["a"], test_case["b"])
        assert result == test_case["expected"]

    # 乘法测试
    @pytest.mark.parametrize("test_case",
                             data_loader.get_test_data("calculator_data.yaml", "multiplication_tests"))
    def test_multiplication(self, test_case):
        """测试乘法"""
        result = calculate("multiply", test_case["a"], test_case["b"])
        assert result == test_case["expected"]

    # 除法测试
    @pytest.mark.parametrize("test_case",
                             data_loader.get_test_data("calculator_data.yaml", "division_tests"))
    def test_division(self, test_case):
        """测试除法"""
        result = calculate("divide", test_case["a"], test_case["b"])
        assert result == test_case["expected"]

    # 异常测试
    def test_divide_by_zero(self):
        """测试除数为0的异常"""
        with pytest.raises(ValueError, match="除数不能为0"):
            calculate("divide", 10, 0)