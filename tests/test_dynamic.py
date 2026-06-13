"""动态内容与等待练习

练习目标：
  1. 等待元素出现/消失
  2. 处理动态加载内容
  3. 处理 JavaScript 弹窗
  4. 处理 hover 操作

运行: uv run pytest tests/test_dynamic.py -v
"""

import pytest
from playwright.sync_api import Page, expect


class TestDynamicLoading:
    """动态加载内容"""

    def test_wait_for_hidden_element(self, page: Page):
        """练习：等待隐藏元素出现

        页面: dynamic_loading/1
        场景: 点击 Start 后，文本 "Hello World!" 会动态加载出来
        """
        page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")
        page.click("button")  # 点击 Start

        # Playwright 自动等待，但这里我们显式等待
        finish = page.locator("#finish")
        finish.wait_for(state="visible", timeout=10000)
        expect(finish).to_contain_text("Hello World!")

    def test_wait_for_new_element(self, page: Page):
        """练习：等待新元素创建

        页面: dynamic_loading/2
        场景: 点击 Start 后，会创建新的 DOM 元素
        """
        page.goto("https://the-internet.herokuapp.com/dynamic_loading/2")
        page.click("button")

        finish = page.locator("#finish")
        finish.wait_for(state="visible", timeout=10000)
        expect(finish).to_contain_text("Hello World!")


class TestHovers:
    """Hover 操作练习"""

    def test_hover_shows_caption(self, page: Page):
        """练习：鼠标悬停显示信息

        页面: hovers
        场景: 悬停在头像上会显示用户名
        """
        page.goto("https://the-internet.herokuapp.com/hovers")

        # 悬停在第一个头像上
        avatar = page.locator(".figure").first
        avatar.hover()

        # 验证出现文字
        caption = avatar.locator(".figcaption")
        expect(caption).to_be_visible()
        expect(caption).to_contain_text("user1")


class TestJavaScriptAlerts:
    """JavaScript 弹窗处理"""

    def test_accept_alert(self, page: Page):
        """练习：处理 JS alert 弹窗

        页面: javascript_alerts
        """
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")

        # 监听 dialog 事件
        page.on("dialog", lambda dialog: dialog.accept())

        page.click("button:has-text('Click for JS Alert')")

        # 验证结果文本
        result = page.locator("#result")
        expect(result).to_contain_text("You successfully clicked an alert")

    def test_confirm_accept(self, page: Page):
        """练习：处理 JS confirm 弹窗 - 确认"""
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")

        page.on("dialog", lambda dialog: dialog.accept())

        page.click("button:has-text('Click for JS Confirm')")

        result = page.locator("#result")
        expect(result).to_contain_text("You clicked: Ok")

    def test_confirm_dismiss(self, page: Page):
        """练习：处理 JS confirm 弹窗 - 取消"""
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")

        page.on("dialog", lambda dialog: dialog.dismiss())

        page.click("button:has-text('Click for JS Confirm')")

        result = page.locator("#result")
        expect(result).to_contain_text("You clicked: Cancel")

    def test_prompt_input(self, page: Page):
        """练习：处理 JS prompt 弹窗 - 输入文本"""
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")

        page.on("dialog", lambda dialog: dialog.accept("Playwright 自动化"))

        page.click("button:has-text('Click for JS Prompt')")

        result = page.locator("#result")
        expect(result).to_contain_text("You entered: Playwright 自动化")
