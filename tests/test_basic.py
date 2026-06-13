"""基础练习 - Playwright 入门

练习目标：
  1. 打开页面
  2. 获取标题和 URL
  3. 元素定位与交互
  4. 基本断言

运行: uv run pytest tests/test_basic.py -v
"""

import pytest
from playwright.sync_api import Page, expect


class TestBasicNavigation:
    """基础导航练习"""

    def test_open_page_and_check_title(self, page: Page):
        """练习：打开页面并检查标题"""
        page.goto("https://the-internet.herokuapp.com")
        expect(page).to_have_title("The Internet")

    def test_check_url(self, page: Page):
        """练习：检查当前 URL"""
        page.goto("https://the-internet.herokuapp.com")
        expect(page).to_have_url("https://the-internet.herokuapp.com/")

    def test_click_link_and_navigate(self, page: Page):
        """练习：点击链接并验证跳转"""
        page.goto("https://the-internet.herokuapp.com")
        page.click("a[href='/abtest']")
        expect(page).to_have_url("**/abtest")


class TestElementInteraction:
    """元素交互练习"""

    def test_input_text(self, page: Page):
        """练习：在输入框中输入文本"""
        page.goto("https://the-internet.herokuapp.com/login")
        page.fill("#username", "tomsmith")
        page.fill("#password", "SuperSecretPassword!")

        # 验证输入的值
        expect(page.locator("#username")).to_have_value("tomsmith")
        expect(page.locator("#password")).to_have_value("SuperSecretPassword!")

    def test_checkbox(self, page: Page):
        """练习：复选框操作"""
        page.goto("https://the-internet.herokuapp.com/checkboxes")
        checkbox = page.locator("input[type='checkbox']").first
        checkbox.check()
        expect(checkbox).to_be_checked()
        checkbox.uncheck()
        expect(checkbox).not_to_be_checked()

    def test_dropdown(self, page: Page):
        """练习：下拉选择框"""
        page.goto("https://the-internet.herokuapp.com/dropdown")
        dropdown = page.locator("#dropdown")
        dropdown.select_option("1")
        expect(dropdown).to_have_value("1")


class TestAssertions:
    """断言练习"""

    def test_element_visible(self, page: Page):
        """练习：元素可见性断言"""
        page.goto("https://the-internet.herokuapp.com")
        expect(page.locator("h1")).to_be_visible()
        expect(page.locator("h1")).to_contain_text("Welcome to the-internet")

    def test_element_count(self, page: Page):
        """练习：元素数量断言"""
        page.goto("https://the-internet.herokuapp.com")
        links = page.locator("ul li a")
        expect(links).to_have_count(44)  # 首页有 44 个链接

    def test_element_hidden(self, page: Page):
        """练习：元素隐藏断言"""
        page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")
        # 隐藏的元素一开始不可见
        expect(page.locator("#finish")).to_be_hidden()
