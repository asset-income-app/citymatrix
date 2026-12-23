#!/usr/bin/env python3
"""
网站质量优化系统
优化生成的网站，提升SEO和用户体验
"""

import os
import sys
import re
import json
from typing import List, Dict, Any
from datetime import datetime

# 添加项目路径
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.config import *


class WebsiteOptimizer:
    """网站优化器"""

    def __init__(self):
        self.optimization_stats = {
            "total_files": 0,
            "optimized_files": 0,
            "total_size_before": 0,
            "total_size_after": 0
        }

    def optimize_all_websites(self, input_dir: str, output_dir: str = None):
        """
        优化所有网站文件

        Args:
            input_dir: 输入目录
            output_dir: 输出目录（None表示原地优化）
        """
        if output_dir is None:
            output_dir = input_dir

        print("\n" + "="*60)
        print("网站质量优化系统")
        print("="*60)

        # 遍历所有HTML文件
        for root, dirs, files in os.walk(input_dir):
            for file in files:
                if file.endswith('.html'):
                    input_path = os.path.join(root, file)

                    # 计算相对路径
                    rel_path = os.path.relpath(input_path, input_dir)
                    output_path = os.path.join(output_dir, rel_path)

                    # 优化文件
                    self._optimize_file(input_path, output_path)

        # 输出统计
        self._print_stats()

    def _optimize_file(self, input_path: str, output_path: str):
        """优化单个HTML文件"""
        try:
            # 读取文件
            with open(input_path, 'r', encoding='utf-8') as f:
                content = f.read()

            original_size = len(content)
            self.optimization_stats["total_files"] += 1
            self.optimization_stats["total_size_before"] += original_size

            # 1. SEO优化
            content = self._optimize_seo(content)

            # 2. 性能优化
            content = self._optimize_performance(content)

            # 3. 用户体验优化
            content = self._optimize_ux(content)

            # 4. 移动端优化
            content = self._optimize_mobile(content)

            # 5. 结构化数据
            content = self._add_structured_data(content)

            # 确保输出目录存在
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            # 写入文件
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)

            optimized_size = len(content)
            self.optimization_stats["optimized_files"] += 1
            self.optimization_stats["total_size_after"] += optimized_size

        except Exception as e:
            print(f"优化失败 {input_path}: {e}")

    def _optimize_seo(self, content: str) -> str:
        """SEO优化"""
        # 添加canonical链接
        if '<link rel="canonical"' not in content:
            canonical = '<link rel="canonical" href="https://example.com">'
            content = content.replace('</head>', f'    {canonical}\n</head>')

        # 添加robots标签
        if '<meta name="robots"' not in content:
            robots = '<meta name="robots" content="index, follow">'
            content = content.replace('</head>', f'    {robots}\n</head>')

        # 优化标题标签
        content = re.sub(
            r'<title>(.*?)</title>',
            lambda m: f'<title>{m.group(1)} | Complete Directory 2026</title>',
            content
        )

        # 添加语言标签
        if '<html lang=' not in content:
            content = content.replace('<html>', '<html lang="en">')

        return content

    def _optimize_performance(self, content: str) -> str:
        """性能优化"""
        # 添加资源预加载
        preload_fonts = '''
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'''

        if 'preconnect' not in content:
            content = content.replace('</head>', f'    {preload_fonts}\n</head>')

        # 添加懒加载
        content = content.replace('<img', '<img loading="lazy"')

        # 压缩CSS（简单版本）
        content = re.sub(r'\s+', ' ', content)
        content = re.sub(r'>\s+<', '>\n<', content)

        return content

    def _optimize_ux(self, content: str) -> str:
        """用户体验优化"""
        # 添加返回顶部按钮
        back_to_top = '''
    <button onclick="topFunction()" id="backToTop" title="Back to top" style="display:none;position:fixed;bottom:20px;right:20px;z-index:99;font-size:18px;border:none;outline:none;background-color:#333;color:white;cursor:pointer;padding:15px;border-radius:50%;">↑</button>
    <script>
        window.onscroll = function() {scrollFunction()};
        function scrollFunction() {
            if (document.body.scrollTop > 20 || document.documentElement.scrollTop > 20) {
                document.getElementById("backToTop").style.display = "block";
            } else {
                document.getElementById("backToTop").style.display = "none";
            }
        }
        function topFunction() {
            document.body.scrollTop = 0;
            document.documentElement.scrollTop = 0;
        }
    </script>'''

        if 'backToTop' not in content:
            content = content.replace('</body>', f'    {back_to_top}\n</body>')

        # 添加加载动画
        loading_css = '''
    <style>
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(0,0,0,0.1);
            border-radius: 50%;
            border-top-color: #333;
            animation: spin 1s ease-in-out infinite;
        }
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
    </style>'''

        if '.loading' not in content:
            content = content.replace('</head>', f'    {loading_css}\n</head>')

        return content

    def _optimize_mobile(self, content: str) -> str:
        """移动端优化"""
        # 确保有viewport标签
        if 'viewport' not in content:
            viewport = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
            content = content.replace('</head>', f'    {viewport}\n</head>')

        # 添加移动端CSS
        mobile_css = '''
    <style>
        @media (max-width: 768px) {
            .container { padding: 10px; }
            h1 { font-size: 1.5rem; }
            h2 { font-size: 1.2rem; }
            .links-container { grid-template-columns: 1fr !important; }
            .link-item { padding: 10px; }
            .search-container input { font-size: 14px; }
        }
        @media (max-width: 480px) {
            .header { padding: 15px; }
            h1 { font-size: 1.2rem; }
            .categories { gap: 5px; }
            .category-tag { font-size: 0.8rem; padding: 5px 10px; }
        }
    </style>'''

        if '@media (max-width: 480px)' not in content:
            content = content.replace('</head>', f'    {mobile_css}\n</head>')

        return content

    def _add_structured_data(self, content: str) -> str:
        """添加结构化数据"""
        # 提取标题
        title_match = re.search(r'<title>(.*?)</title>', content)
        title = title_match.group(1) if title_match else "Directory"

        # 提取描述
        desc_match = re.search(r'<meta name="description" content="(.*?)"', content)
        description = desc_match.group(1) if desc_match else "Complete directory"

        structured_data = f'''
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "{title}",
        "description": "{description}",
        "url": "https://example.com",
        "potentialAction": {{
            "@type": "SearchAction",
            "target": "https://example.com/search?q={{search_term_string}}",
            "query-input": "required name=search_term_string"
        }}
    }}
    </script>'''

        if 'application/ld+json' not in content:
            content = content.replace('</head>', f'    {structured_data}\n</head>')

        return content

    def _print_stats(self):
        """打印统计信息"""
        print("\n" + "="*60)
        print("优化完成!")
        print("="*60)
        print(f"总文件数: {self.optimization_stats['total_files']}")
        print(f"优化文件数: {self.optimization_stats['optimized_files']}")
        print(f"优化前总大小: {self.optimization_stats['total_size_before'] / 1024 / 1024:.2f} MB")
        print(f"优化后总大小: {self.optimization_stats['total_size_after'] / 1024 / 1024:.2f} MB")

        if self.optimization_stats['total_size_before'] > 0:
            reduction = (1 - self.optimization_stats['total_size_after'] / self.optimization_stats['total_size_before']) * 100
            print(f"体积减少: {reduction:.1f}%")
        print("="*60)


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='网站质量优化系统')
    parser.add_argument('--input', type=str, default='output/all_sites', help='输入目录')
    parser.add_argument('--output', type=str, help='输出目录（默认原地优化）')
    parser.add_argument('--test', action='store_true', help='测试模式（只优化1个城市）')

    args = parser.parse_args()

    optimizer = WebsiteOptimizer()

    if args.test:
        # 测试模式：只优化纽约
        input_dir = os.path.join(args.input, "new-york")
        if os.path.exists(input_dir):
            print("测试模式: 只优化纽约")
            optimizer.optimize_all_websites(input_dir)
        else:
            print(f"目录不存在: {input_dir}")
    else:
        # 完整优化
        optimizer.optimize_all_websites(args.input, args.output)


if __name__ == "__main__":
    main()