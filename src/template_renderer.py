#!/usr/bin/env python3
"""
模板渲染系统
负责生成HTML网站文件
"""

import os
from typing import Dict, List, Any
from datetime import datetime

# 导入配置
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from src.config import *
from src.city_engine import Website, Template, Link


class TemplateRenderer:
    """模板渲染器"""

    def __init__(self):
        self.template_cache = {}

    def render_website(self, website: Website, template: Template) -> str:
        """
        渲染单个网站

        Args:
            website: 网站对象
            template: 模板对象

        Returns:
            HTML字符串
        """
        # 生成HTML
        html = self._generate_html(website, template)

        return html

    def _generate_html(self, website: Website, template: Template) -> str:
        """生成完整HTML"""
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{website.description}">
    <meta name="keywords" content="{website.keywords}">
    <meta name="author" content="CityMatrix">
    
    <!-- Open Graph -->
    <meta property="og:title" content="{website.title}">
    <meta property="og:description" content="{website.description}">
    <meta property="og:type" content="website">
    <meta property="og:url" content="{website.url}">
    
    <!-- Fonts -->
    <link href="https://fonts.googleapis.com/css2?family={self._get_font_url(template.font_family)}" rel="stylesheet">
    
    <title>{website.title}</title>
    
    <style>
        {self._generate_css(template)}
    </style>
</head>
<body>
    {self._generate_header(website, template)}
    
    {self._generate_search_section()}
    
    {self._generate_categories_section(website.links)}
    
    {self._generate_links_section(website.links, template)}
    
    {self._generate_ad_section(template)}
    
    {self._generate_footer(website)}
    
    {self._generate_scripts()}
    
    <!-- AdSense -->
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"></script>
</body>
</html>"""

    def _get_font_url(self, font_family: str) -> str:
        """获取字体URL"""
        # 提取字体名称
        font_name = font_family.replace("'", "").replace(", sans-serif", "")
        return font_name

    def _generate_css(self, template: Template) -> str:
        """生成CSS样式"""
        colors = template.color_scheme
        layout = template.layout_type
        font = template.font_family

        # 基础样式
        base_css = f"""
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: {font};
            background-color: {colors['background']};
            color: {colors['text']};
            line-height: 1.6;
        }}

        .container {{
            max-width: {self._get_max_width(layout)};
            margin: 0 auto;
            padding: 20px;
        }}

        h1 {{
            color: {colors['primary']};
            font-size: 2.5rem;
            margin-bottom: 10px;
        }}

        h2 {{
            color: {colors['secondary']};
            font-size: 1.8rem;
            margin-bottom: 15px;
        }}

        p {{
            font-size: 1rem;
            margin-bottom: 10px;
        }}

        a {{
            color: {colors['primary']};
            text-decoration: none;
        }}

        a:hover {{
            color: {colors['accent']};
        }}
        """

        # 布局样式
        layout_css = self._get_layout_css(layout, colors)

        return base_css + layout_css

    def _get_max_width(self, layout: str) -> str:
        """根据布局获取最大宽度"""
        widths = {
            "single-column": "800px",
            "two-column": "1200px",
            "three-column": "1400px",
            "grid": "1600px"
        }
        return widths.get(layout, "1200px")

    def _get_layout_css(self, layout: str, colors: Dict) -> str:
        """获取布局CSS"""
        common_css = f"""
        .header {{
            text-align: center;
            padding: 40px 20px;
            background: {colors['primary']};
            color: white;
            margin-bottom: 30px;
        }}

        .search-container {{
            margin: 30px auto;
            max-width: 600px;
        }}

        .search-container input {{
            width: 100%;
            padding: 15px 20px;
            font-size: 16px;
            border: 2px solid {colors['primary']};
            border-radius: 30px;
        }}

        .categories {{
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin: 30px 0;
        }}

        .category-tag {{
            padding: 8px 15px;
            background: {colors['accent']};
            color: white;
            border-radius: 20px;
            font-size: 0.9rem;
        }}

        .link-item {{
            background: white;
            padding: 20px;
            margin-bottom: 15px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            transition: transform 0.2s;
        }}

        .link-item:hover {{
            transform: translateY(-2px);
        }}

        .link-item h3 {{
            color: {colors['primary']};
            margin-bottom: 10px;
        }}

        .link-item p {{
            color: {colors['text']};
            margin-bottom: 10px;
        }}

        .link-item a {{
            color: {colors['accent']};
        }}

        .footer {{
            text-align: center;
            padding: 30px;
            background: {colors['secondary']};
            color: white;
            margin-top: 50px;
        }}

        .footer a {{
            color: white;
            margin: 0 15px;
        }}
        """

        # 根据布局添加特定样式
        if layout == "two-column":
            common_css += """
            .links-container {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 20px;
            }
            """
        elif layout == "three-column":
            common_css += """
            .links-container {
                display: grid;
                grid-template-columns: 1fr 1fr 1fr;
                gap: 20px;
            }
            """
        elif layout == "grid":
            common_css += """
            .links-container {
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
                gap: 20px;
            }
            """
        else:  # single-column
            common_css += """
            .links-container {
                display: flex;
                flex-direction: column;
                gap: 15px;
            }
            """

        # 响应式样式
        common_css += """
        @media (max-width: 768px) {
            .links-container {
                grid-template-columns: 1fr;
            }

            h1 {
                font-size: 1.8rem;
            }

            .header {
                padding: 20px;
            }
        }
        """

        return common_css

    def _generate_header(self, website: Website, template: Template) -> str:
        """生成页面头部"""
        return f"""
    <header class="header">
        <h1>{website.title}</h1>
        <p>{website.description}</p>
        <div class="stats">
            <strong>{len(website.links)} Websites Listed</strong>
        </div>
    </header>
    """

    def _generate_search_section(self) -> str:
        """生成搜索区域"""
        return """
    <div class="container">
        <div class="search-container">
            <input type="text" id="searchInput" placeholder="Search websites...">
        </div>
    </div>
    """

    def _generate_categories_section(self, links: List[Link]) -> str:
        """生成分类区域"""
        # 获取所有分类
        categories = {}
        for link in links:
            if link.category not in categories:
                categories[link.category] = 0
            categories[link.category] += 1

        categories_html = ""
        for cat, count in categories.items():
            categories_html += f'<span class="category-tag">{cat.title()} ({count})</span>'

        return f"""
    <div class="container">
        <div class="categories">
            {categories_html}
        </div>
    </div>
    """

    def _generate_links_section(self, links: List[Link], template: Template) -> str:
        """生成链接列表"""
        links_html = ""

        for link in links[:20]:  # 只显示前20个，避免页面过长
            links_html += f"""
            <div class="link-item" data-category="{link.category}">
                <h3><a href="{link.url}" target="_blank">{link.title}</a></h3>
                <p>{link.description}</p>
                <small>Category: {link.category} | Priority: {link.priority}</small>
            </div>
            """

        return f"""
    <div class="container">
        <h2>Website Directory</h2>
        <div class="links-container">
            {links_html}
        </div>
    </div>
    """

    def _generate_ad_section(self, template: Template) -> str:
        """生成广告区域"""
        return """
    <div class="container">
        <div class="ad-container">
            <!-- AdSense Ad -->
            <ins class="adsbygoogle"
                 style="display:block"
                 data-ad-client="ca-pub-XXXXXXX"
                 data-ad-slot="XXXXXXX"
                 data-ad-format="auto"
                 data-full-width-responsive="true"></ins>
        </div>
    </div>
    """

    def _generate_footer(self, website: Website) -> str:
        """生成页面底部"""
        return f"""
    <footer class="footer">
        <p>&copy; {datetime.now().year} {website.city} Directory. All rights reserved.</p>
        <nav>
            <a href="#">Privacy Policy</a>
            <a href="#">Terms of Use</a>
            <a href="#">Contact</a>
        </nav>
    </footer>
    """

    def _generate_scripts(self) -> str:
        """生成JavaScript脚本"""
        return """
    <script>
        // 搜索功能
        document.getElementById('searchInput').addEventListener('input', function(e) {
            const searchTerm = e.target.value.toLowerCase();
            const linkItems = document.querySelectorAll('.link-item');

            linkItems.forEach(item => {
                const title = item.querySelector('h3').textContent.toLowerCase();
                const description = item.querySelector('p').textContent.toLowerCase();

                if (title.includes(searchTerm) || description.includes(searchTerm)) {
                    item.style.display = 'block';
                } else {
                    item.style.display = 'none';
                }
            });
        });

        // 统计代码
        console.log('Website loaded successfully');
    </script>
    """

    def save_website(self, website: Website, html: str, output_dir: str):
        """
        保存网站HTML文件

        Args:
            website: 网站对象
            html: HTML字符串
            output_dir: 输出目录
        """
        os.makedirs(output_dir, exist_ok=True)

        file_name = f"{website.city.lower().replace(' ', '-')}-{website.website_type}.html"
        file_path = os.path.join(output_dir, file_name)

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html)

        print(f"已保存: {file_path}")


def main():
    """测试模板渲染"""
    # 创建测试数据
    from src.city_engine import CityEngine

    # 创建引擎
    engine = CityEngine("New York", "NY")

    # 模拟数据
    test_links = []
    for i in range(100):
        link = Link(
            id=f"link_{i}",
            url=f"https://example{i}.com",
            title=f"Website {i}",
            description=f"This is website {i} description for testing",
            category="government",
            subcategory="city_hall",
            city="New York",
            state="NY",
            priority=i % 10,
            is_active=True,
            last_checked="2026-07-23",
            source="test",
            tags=["test"]
        )
        test_links.append(link)

    # 收集链接并生成网站
    engine.collect_links(test_links)
    websites = engine.generate_websites()

    # 创建渲染器
    renderer = TemplateRenderer()

    # 渲染第一个网站
    if websites:
        website = websites[0]
        template = engine.templates[0]

        html = renderer.render_website(website, template)

        # 保存到文件
        renderer.save_website(website, html, "output")

        print(f"\n生成的HTML长度: {len(html)} 字符")


if __name__ == "__main__":
    main()