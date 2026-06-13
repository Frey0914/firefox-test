"""Pytest 根级 conftest - 共享 fixtures"""

import pytest
from playwright.sync_api import sync_playwright


def pytest_addoption(parser):
    """添加命令行选项"""
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="以无头模式运行浏览器",
    )
    parser.addoption(
        "--slow-mo",
        type=int,
        default=500,
        help="操作间隔(ms)",
    )


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """覆盖默认的浏览器上下文参数"""
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "locale": "zh-CN",
    }
