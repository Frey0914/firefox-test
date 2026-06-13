"""登录功能测试 - Page Object Model 练习

练习目标：
  1. 使用 Page Object Model 模式
  2. 正向/反向登录测试
  3. 测试标记(markers)的使用
  4. 参数化测试

运行:
  uv run pytest tests/test_login.py -v
  uv run pytest tests/test_login.py -v -m smoke      # 只跑冒烟测试
  uv run pytest tests/test_login.py -v -m regression  # 只跑回归测试
"""

import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage


# ========== 测试数据 ==========

VALID_USER = {"username": "tomsmith", "password": "SuperSecretPassword!"}

INVALID_USERS = [
    pytest.param("wrong_user", "wrong_pass", id="wrong-both"),
    pytest.param("tomsmith", "wrong_pass", id="wrong-password"),
    pytest.param("", "", id="empty-fields"),
]


# ========== Fixtures ==========

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """创建 LoginPage 实例并打开页面"""
    lp = LoginPage(page)
    lp.open()
    return lp


# ========== 测试用例 ==========

class TestLoginSuccess:
    """登录成功场景"""

    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_with_valid_credentials(self, login_page: LoginPage):
        """用正确的用户名和密码登录"""
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        login_page.expect_login_success()

    @pytest.mark.login
    def test_logout_after_login(self, login_page: LoginPage):
        """登录后退出"""
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        login_page.expect_login_success()
        login_page.logout()
        login_page.expect_on_login_page()


class TestLoginFailure:
    """登录失败场景"""

    @pytest.mark.regression
    @pytest.mark.login
    @pytest.mark.parametrize("username, password", INVALID_USERS)
    def test_login_with_invalid_credentials(
        self, login_page: LoginPage, username: str, password: str
    ):
        """用错误的凭据登录"""
        login_page.login(username, password)
        login_page.expect_login_failure()
