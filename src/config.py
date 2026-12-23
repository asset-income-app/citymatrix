#!/usr/bin/env python3
"""
项目配置文件
"""

# 项目基础配置
PROJECT_NAME = "CityMatrix"
VERSION = "2.0.0"
AUTHOR = "CityMatrix Team"

# 目标配置
TOTAL_CITIES = 300
WEBSITES_PER_CITY = 40
LINKS_PER_WEBSITE = 100
LINKS_PER_CITY = 4000

# 模板配置
TEMPLATE_COUNT = 40
COLOR_SCHEMES = 10
LAYOUT_TYPES = 4
FONT_FAMILIES = 10

# 输出配置
OUTPUT_DIR = "output"

# 变现配置
ADSENSE_CLIENT_ID = ""  # 需要填写
ANALYTICS_ID = ""  # 需要填写

# 分类配置
CATEGORIES = {
    "government": {
        "name": "Government",
        "icon": "🏛️",
        "count": 200,
        "subcategories": ["city_hall", "police", "fire", "court", "library", "schools"]
    },
    "news": {
        "name": "News & Media",
        "icon": "📰",
        "count": 300,
        "subcategories": ["newspaper", "tv", "radio", "online"]
    },
    "education": {
        "name": "Education",
        "icon": "🎓",
        "count": 400,
        "subcategories": ["public_schools", "private_schools", "universities", "training"]
    },
    "tourism": {
        "name": "Tourism & Travel",
        "icon": "🏟️",
        "count": 500,
        "subcategories": ["attractions", "hotels", "restaurants", "transport"]
    },
    "business": {
        "name": "Business",
        "icon": "💼",
        "count": 600,
        "subcategories": ["shopping", "automotive", "realestate", "finance", "legal"]
    },
    "lifestyle": {
        "name": "Lifestyle",
        "icon": "🌟",
        "count": 500,
        "subcategories": ["healthcare", "food", "entertainment", "sports"]
    },
    "community": {
        "name": "Community",
        "icon": "👥",
        "count": 300,
        "subcategories": ["community_center", "volunteer", "religious", "nonprofit"]
    },
    "other": {
        "name": "Other",
        "icon": "📌",
        "count": 1600,
        "subcategories": ["various"]
    }
}

# 配色方案
COLOR_SCHEMES_LIST = [
    {"primary": "#3182ce", "secondary": "#2c5282", "accent": "#4299e1", "background": "#ebf8ff", "text": "#2a4365"},
    {"primary": "#38a169", "secondary": "#276749", "accent": "#48bb78", "background": "#f0fff4", "text": "#22543d"},
    {"primary": "#805ad5", "secondary": "#6b46c1", "accent": "#9f7aea", "background": "#faf5ff", "text": "#553c9a"},
    {"primary": "#dd6b20", "secondary": "#c05621", "accent": "#ed8936", "background": "#fffaf0", "text": "#7b341e"},
    {"primary": "#e53e3e", "secondary": "#c53030", "accent": "#fc8181", "background": "#fff5f5", "text": "#742a2a"},
    {"primary": "#2d3748", "secondary": "#1a202c", "accent": "#4a5568", "background": "#edf2f7", "text": "#2d3748"},
    {"primary": "#d69e2e", "secondary": "#b7791f", "accent": "#ecc94b", "background": "#fffff0", "text": "#744210"},
    {"primary": "#319795", "secondary": "#2c7a7b", "accent": "#4fd1c5", "background": "#e6fffa", "text": "#234e52"},
    {"primary": "#d53f8c", "secondary": "#b83280", "accent": "#ed64a6", "background": "#fff5f7", "text": "#97266d"},
    {"primary": "#000000", "secondary": "#333333", "accent": "#666666", "background": "#ffffff", "text": "#000000"}
]

# 布局类型
LAYOUT_TYPES_LIST = ["single-column", "two-column", "three-column", "grid"]

# 字体组合
FONT_FAMILIES_LIST = [
    "'Roboto', sans-serif",
    "'Open Sans', sans-serif",
    "'Lato', sans-serif",
    "'Montserrat', sans-serif",
    "'Poppins', sans-serif",
    "'Nunito', sans-serif",
    "'Source Sans Pro', sans-serif",
    "'Rubik', sans-serif",
    "'Karla', sans-serif",
    "'Work Sans', sans-serif"
]

# 数据库配置
DATABASE_PATH = "data/cities_links.db"

# 日志配置
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"