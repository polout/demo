# 模拟业务逻辑函数

def login(username: str, password: str) -> dict:
    """模拟登录功能"""
    # 验证规则
    if not username:
        return {"status": "fail", "message": "用户名不能为空"}

    if not password:
        return {"status": "fail", "message": "密码不能为空"}

    if len(password) > 50:
        return {"status": "fail", "message": "密码长度超过限制"}

    # 检查特殊字符
    if any(c in username for c in "@#$%^&*"):
        return {"status": "fail", "message": "用户名包含非法字符"}

    # 模拟用户数据库
    users = {
        "admin": {"password": "admin123", "role": "admin"},
        "user1": {"password": "user123", "role": "user"},
    }

    if username not in users:
        return {"status": "fail", "message": "用户不存在"}

    if users[username]["password"] != password:
        return {"status": "fail", "message": "密码错误"}

    return {"status": "success", "message": "登录成功", "role": users[username]["role"]}


def calculate(operation: str, a: float, b: float) -> float:
    """模拟计算器功能"""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            raise ValueError("除数不能为0")
        return a / b
    else:
        raise ValueError(f"不支持的操作: {operation}")


def create_user(user_info: dict) -> dict:
    """模拟创建用户"""
    # 验证邮箱
    if '@' not in user_info.get('email', ''):
        return {"code": 400, "message": "邮箱格式不正确"}

    # 验证年龄
    if user_info.get('age', 0) < 0:
        return {"code": 400, "message": "年龄不能为负数"}

    # 模拟创建成功
    return {"code": 201, "message": "用户创建成功", "user_id": 123}