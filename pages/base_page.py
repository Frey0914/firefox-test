"""Base Page - 所有页面对象的基类

封装通用的页面操作方法，其他页面继承此类。
"""

from playwright.sync_api import Page, expect


class BasePage:
    """页面对象基类"""

    def __init__(self, page: Page):
        self.page = page

    # ========== 导航 ==========

    def navigate(self, url: str):
        """打开指定 URL"""
        self.page.goto(url)

    def get_title(self) -> str:
        """获取页面标题"""
        return self.page.title()

    def get_current_url(self) -> str:
        """获取当前 URL"""
        return self.page.url

    # ========== 元素操作 ==========

    def click(self, selector: str):
        """点击元素"""
        self.page.click(selector)

    def fill(self, selector: str, text: str):
        """清空并输入文本"""
        self.page.fill(selector, text)

    def type_text(self, selector: str, text: str, delay: int = 50):
        """逐字输入（模拟真人打字）"""
        self.page.type(selector, text, delay=delay)

    def get_text(self, selector: str) -> str:
        """获取元素文本"""
        return self.page.text_content(selector)

    def is_visible(self, selector: str) -> bool:
        """判断元素是否可见"""
        return self.page.is_visible(selector)

    # ========== 等待 ==========

    def wait_for_selector(self, selector: str, timeout: int = 5000):
        """等待元素出现"""
        self.page.wait_for_selector(selector, timeout=timeout)

    def wait_for_url(self, url_pattern: str, timeout: int = 10000):
        """等待 URL 变化"""
        self.page.wait_for_url(url_pattern, timeout=timeout)

    # ========== 断言（使用 Playwright 的 expect）==========

    def expect_title(self, expected: str):
        """断言页面标题"""
        expect(self.page).to_have_title(expected)

    def expect_url(self, expected: str):
        """断言 URL"""
        expect(self.page).to_have_url(expected)

    def expect_visible(self, selector: str):
        """断言元素可见"""
        expect(self.page.locator(selector)).to_be_visible()

    def expect_text(self, selector: str, expected: str):
        """断言元素包含文本"""
        expect(self.page.locator(selector)).to_contain_text(expected)

    # ========== 截图 ==========

    def screenshot(self, path: str, full_page: bool = True):
        """截图"""
        self.page.screenshot(path=path, full_page=full_page)
