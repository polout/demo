import pytest
from utils.data_loader import data_loader

@pytest.fixture(scope="session")
def test_data():
    """提供测试数据加载器"""
    return data_loader

@pytest.fixture
def login_data(request):
    """提供登录测试数据"""
    return request.param

@pytest.fixture
def calculator_data():
    """提供计算器测试数据"""
    return data_loader.get_test_data("calculator_data.yaml")

@pytest.fixture
def user_data():
    """提供用户测试数据"""
    return data_loader.get_test_data("user_data.yaml")

# 自定义hook来动态生成测试
def pytest_generate_tests(metafunc):
    """动态生成测试用例"""

    # 为登录测试动态生成数据
    if "login_case" in metafunc.fixturenames:
        data = data_loader.get_test_data("login_data.yaml")
        test_cases = []
        for category in ['valid_logins', 'invalid_logins', 'edge_cases']:
            if category in data:
                for case in data[category]:
                    case['category'] = category
                    test_cases.append(case)

        metafunc.parametrize(
            "login_case",
            test_cases,
            ids=[f"{case['category']}:{case['case']}" for case in test_cases]
        )