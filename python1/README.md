例子
https://chat.deepseek.com/share/x51ldmocyocme658b9
日志版：
https://chat.deepseek.com/share/cz8d8gs8y3kj30u6l1

项目结构
test_project/
├── conftest.py
├── test_data/
│   ├── login_data.yaml
│   ├── calculator_data.yaml
│   └── user_data.yaml
├── utils/
│   └── data_loader.py
├── tests/
│   ├── test_login.py
│   ├── test_calculator.py
│   └── test_user.py
└── pytest.ini

拆解说明下面pytest中的用法：
@pytest.mark.parametrize("a,b,expected", [
(case['a'], case['b'], case['expected'])
for case in data_loader.get_test_data("calculator_data.yaml", "addition_tests")
], ids=[
case['case']
for case in data_loader.get_test_data("calculator_data.yaml", "addition_tests")
])
**以上语句如何用单独方法实现**

可以把「读 YAML + 组装参数」收进一个独立函数，测试里只负责 parametrize。
只返回参数列表：


def price_test_params(dloader):
cases = dloader.get_cases_api("testa.yaml", "price_tests")
rows = []
for case in cases:
rows.append((case["path"], case["req_data"], case["res_data"]))
return rows
用法：

@pytest.mark.parametrize("path, req_data, res_data", price_test_params(dloader))
def test_price(path, req_data, res_data):
...
同时返回 argvalues 和 ids（推荐，且只加载一次 YAML）：

def price_test_params_with_ids(dloader):
cases = dloader.get_cases_api("testa.yaml", "price_tests")
rows = []
ids = []
for case in cases:
rows.append((case["path"], case["req_data"], case["res_data"]))
ids.append(case["case"])  # 按你 YAML 里实际字段名改
return rows, ids
用法：

_params, _ids = price_test_params_with_ids(dloader)
@pytest.mark.parametrize("path, req_data, res_data", _params, ids=_ids)
def test_price(path, req_data, res_data):
...
更通用一点（文件名、节名、id 字段都可传）：

def api_case_tuples(dloader, yaml_name, section, id_key="case"):
cases = dloader.get_cases_api(yaml_name, section)
rows, ids = [], []
for case in cases:
rows.append((case["path"], case["req_data"], case["res_data"]))
ids.append(case[id_key])
return rows, ids
核心就是：方法里完成 get_cases_api + 循环组装；方法外只做 parametrize 绑定返回值。
