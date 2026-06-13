"""工具函数"""

import os
from datetime import datetime


def take_screenshot(page, name: str, screenshot_dir: str = "reports/screenshots"):
    """截图并保存到指定目录

    Args:
        page: Playwright page 对象
        name: 截图名称（不含扩展名）
        screenshot_dir: 保存目录
    """
    os.makedirs(screenshot_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(screenshot_dir, f"{name}_{timestamp}.png")
    page.screenshot(path=path, full_page=True)
    return path
