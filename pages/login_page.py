"""Login Page - 登录页面对象

练习网站: https://the-internet.herokuapp.com/login
页面元素:
  - 用户名输入框: #username
  - 密码输入框: #password
  - 登录按钮: button[type="submit"]
  - 成功消息: .flash.success
  - 错误消息: .flash.error
"""

from playwright.sync_api import Page
from pages.base_page import BasePage


class LoginPage(BasePage):
    """登录页面对象"""

    # ========== 元素定位器（集中管理）==========
    URL = "https://the-internet.herokuapp.com/login"

    USERNAME_INPUT = "#username"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "button[type='submit']"
    SUCCESS_MESSAGE = ".flash.success"
    ERROR_MESSAGE = ".flash.error"
    LOGOUT_LINK = "a[href='/logout']"

    def __init__(self, page: Page):
        super().__init__(page)

    # ========== 页面操作 ==========

    def open(self):
        """打开登录页"""
        self.navigate(self.URL)
        return self

    def login(self, username: str, password: str):
        """执行登录操作"""
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return self

    def get_success_message(self) -> str:
        """获取成功提示消息"""
        return self.get_text(self.SUCCESS_MESSAGE)

    def get_error_message(self) -> str:
        """获取错误提示消息"""
        return self.get_text(self.ERROR_MESSAGE)

    def logout(self):
        """点击退出"""
        self.click(self.LOGOUT_LINK)
        return self

    # ========== 断言 ==========

    def expect_login_success(self):
        """断言登录成功"""
        self.expect_visible(self.SUCCESS_MESSAGE)
        self.expect_text(self.SUCCESS_MESSAGE, "You logged into")

    def expect_login_failure(self):
        """断言登录失败"""
        self.expect_visible(self.ERROR_MESSAGE)

    def expect_on_login_page(self):
        """断言在登录页面"""
        self.expect_url("**/login")
