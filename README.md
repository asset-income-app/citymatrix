# CityMatrix 城市网站矩阵生成系统

**版本**: v2.0  
**更新日期**: 2026-07-23

---

## 📋 项目简介

CityMatrix是一个自动化的城市网站矩阵生成系统，可以为300个美国城市生成12000个独立网站。

### 核心特性

- ✅ **规模化**: 300个城市 × 40个网站 = 12000个网站
- ✅ **多样化**: 40个不同模板，每个网站视觉独特
- ✅ **自动化**: 一键批量生成和部署
- ✅ **变现优化**: 内置AdSense和联盟营销配置

---

## 🚀 快速开始

### 1. 环境要求

- Python 3.8+
- 操作系统: Windows/Linux/macOS

### 2. 安装依赖

```bash
# 克隆项目
git clone https://github.com/asset-income-app/citymatrix.git
cd citymatrix

# 无需第三方依赖：仅使用 Python 标准库
```

### 3. 运行测试

```bash
# 运行主程序
python src/main.py
```

---

## 💻 使用方法

### 单城市生成

```bash
python src/main.py --city "New York" --state NY
```

### 批量生成

```bash
python src/main.py --batch --cities-file data/cities.json
```

---

## 📁 项目结构

```
citymatrix/
│
├── docs/                    # 项目文档
│   ├── PROJECT_PLAN.md
│   ├── TECHNICAL_ARCHITECTURE.md
│   ├── EXECUTION_PLAN.md
│   ├── DATA_COLLECTION_GUIDE.md
│   ├── TEMPLATE_DESIGN.md
│   └── MONETIZATION_STRATEGY.md
│
├── src/                     # 源代码
│   ├── config.py           # 配置文件
│   ├── city_engine.py      # 城市引擎
│   ├── template_renderer.py # 模板渲染器
│   └── main.py             # 主程序
│
├── templates/               # 模板文件
├── data/                    # 数据文件
├── output/                  # 输出文件
└── tests/                   # 测试文件
```

---

## 🎯 核心模块

### 1. 城市引擎 (city_engine.py)

负责管理单个城市的所有网站生成。

```python
from src.city_engine import CityEngine

# 创建城市引擎
engine = CityEngine("New York", "NY")

# 收集链接
engine.collect_links(links)

# 生成网站
websites = engine.generate_websites()
```

### 2. 模板渲染器 (template_renderer.py)

负责生成HTML文件。

```python
from src.template_renderer import TemplateRenderer

renderer = TemplateRenderer()

# 渲染网站
html = renderer.render_website(website, template)

# 保存文件
renderer.save_website(website, html, output_dir)
```

---

## 📊 配置说明

### 修改目标数量

编辑 `src/config.py`:

```python
TOTAL_CITIES = 300        # 城市数量
WEBSITES_PER_CITY = 40    # 每个城市网站数量
LINKS_PER_WEBSITE = 100   # 每个网站链接数量
```

### 修改模板样式

编辑 `src/config.py` 中的配色方案：

```python
COLOR_SCHEMES_LIST = [
    {"primary": "#3182ce", "secondary": "#2c5282", ...},
    # 添加更多配色方案
]
```

---

## 🔧 高级功能

### 1. 自定义链接数据

创建链接数据文件 `data/new_york_links.json`:

```json
[
    {
        "id": "link_1",
        "url": "https://nyc.gov",
        "title": "New York City Government",
        "description": "Official website of New York City government",
        "category": "government",
        ...
    }
]
```

### 2. 自定义城市列表

创建城市列表文件 `data/cities.json`:

```json
[
    {"name": "New York", "state": "NY"},
    {"name": "Los Angeles", "state": "CA"},
    {"name": "Chicago", "state": "IL"}
]
```

---

## 📈 部署流程

### 1. 生成网站

```bash
python src/main.py --batch
```

### 2. 部署到Cloudflare Pages

1. 创建Cloudflare账户
2. 连接GitHub仓库
3. 配置构建设置
4. 批量部署网站

### 3. 配置AdSense

1. 申请Google AdSense
2. 获取广告代码
3. 在 `src/config.py` 中填写 `ADSENSE_CLIENT_ID`

---

## 📊 数据收集

### 数据收集工具

```python
# 使用API收集
from src.data_collector import collect_government_links

links = collect_government_links("New York", "NY")

# 使用AI辅助
from src.data_collector import collect_links_with_ai

links = collect_links_with_ai("New York", "NY", category="government")
```

---

## 🧪 测试

### 运行测试

```bash
# 测试城市引擎
python src/city_engine.py

# 测试模板渲染
python src/template_renderer.py
```

---

## 📝 日志和监控

系统会自动生成以下日志文件：

- `logs/generation.log` - 生成日志
- `output/project_report.json` - 项目报告

---

## 🚨 常见问题

### Q: 链接数量不足怎么办?

A: 系统会自动生成测试数据，但建议收集真实链接数据。

### Q: 如何修改网站样式?

A: 编辑 `src/template_renderer.py` 中的CSS样式。

### Q: 生成的网站无法访问?

A: 需要部署到Cloudflare Pages或其他托管平台。

---

## 📞 支持

如有问题，请查看项目文档或提交Issue。

---

## 📄 许可证

本项目仅供学习交流使用。

---

**项目状态**: 🟢 开发中  
**下一步**: 数据收集和部署