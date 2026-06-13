# Firefox 自动化测试练习项目

基于 **Playwright + Python + pytest** 的 Firefox 浏览器自动化测试练习。

## 环境要求

- Python 3.14+
- [uv](https://docs.astral.sh/uv/) (Python 包管理)
- Firefox 浏览器

## 快速开始

```bash
# 1. 安装依赖
uv sync

# 2. 安装 Firefox 浏览器驱动
uv run playwright install firefox

# 3. 运行所有测试
uv run pytest

# 4. 运行指定测试文件
uv run pytest tests/test_basic.py -v

# 5. 按标记运行
uv run pytest -m smoke        # 冒烟测试
uv run pytest -m login        # 登录测试

# 6. 无头模式运行
uv run pytest --headless

# 7. 生成 HTML 报告
uv run pytest --html=reports/report.html
```

## 项目结构

```
firefox-test/
├── config/                  # 配置文件
│   └── config.yaml
├── pages/                   # Page Object Model 页面对象
│   ├── base_page.py         # 基类 - 通用操作
│   └── login_page.py        # 登录页面对象
├── tests/                   # 测试用例
│   ├── test_basic.py        # 基础练习（导航、元素、断言）
│   ├── test_login.py        # 登录测试（POM 模式）
│   └── test_dynamic.py      # 动态内容、弹窗、Hover
├── utils/                   # 工具函数
│   └── helpers.py
├── reports/                 # 测试报告输出
├── conftest.py              # pytest 全局 fixtures
├── pytest.ini               # pytest 配置
└── pyproject.toml           # 项目配置与依赖
```

## 练习路线

| 阶段 | 练习文件 | 知识点 |
|------|---------|--------|
| 1. 基础 | `test_basic.py` | 页面导航、元素定位、输入、断言 |
| 2. POM | `test_login.py` | Page Object Model、参数化、标记 |
| 3. 动态 | `test_dynamic.py` | 等待、Hover、JS 弹窗处理 |

## 练习网站

- [The Internet](https://the-internet.herokuapp.com) — 经典测试场景集合
- [DemoQA](https://demoqa.com) — 丰富的交互元素
- [Practice Test Automation](https://practicetestautomation.com) — 登录等实战场景
