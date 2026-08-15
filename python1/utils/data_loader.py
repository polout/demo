import yaml
import os
from typing import Any, Dict, List
from pathlib import Path

class DataLoader:
    """测试数据加载器"""

    def __init__(self, data_dir: str = "test_data"):
        self.data_dir = Path(__file__).parent.parent / data_dir

    def load_yaml(self, filename: str) -> Dict:
        """加载YAML文件"""
        file_path = self.data_dir / filename
        if not file_path.exists():
            raise FileNotFoundError(f"数据文件不存在: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def get_test_data(self, filename: str, key: str = None) -> List:
        """获取测试数据"""
        data = self.load_yaml(filename)
        if key:
            return data.get(key, [])
        return data

    def parametrize_data(self, filename: str, key: str = None,
                         argnames: List[str] = None) -> List:
        """
        将数据转换为pytest parametrize格式

        Args:
            filename: YAML文件名
            key: 数据键名
            argnames: 参数名列表

        Returns:
            List of test cases
        """
        test_cases = self.get_test_data(filename, key)

        if not argnames:
            return test_cases

        # 转换为(argvalues, ids)格式
        params = []
        ids = []
        for case in test_cases:
            if 'case' in case:
                ids.append(case['case'])

            # 提取指定参数
            if argnames:
                values = [case.get(arg) for arg in argnames]
                params.append(tuple(values))
            else:
                params.append(case)

        return params, ids

# 创建全局数据加载器实例
data_loader = DataLoader()