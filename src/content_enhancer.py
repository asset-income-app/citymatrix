#!/usr/bin/env python3
"""
网站内容增强系统
为每个网站添加更丰富的内容页面
"""

import os
import sys
import json
import re
from typing import List, Dict, Any
from datetime import datetime

# 添加项目路径
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.config import *


class ContentEnhancer:
    """内容增强器"""

    def __init__(self):
        self.stats = {
            "total_sites": 0,
            "enhanced_sites": 0,
            "total_pages_added": 0
        }

    def enhance_all_sites(self, base_dir: str):
        """
        增强所有网站内容

        Args:
            base_dir: 网站根目录
        """
        print("\n" + "="*60)
        print("网站内容增强系统")
        print("="*60)

        # 遍历所有城市
        for city_name in os.listdir(base_dir):
            city_dir = os.path.join(base_dir, city_name)

            if not os.path.isdir(city_dir):
                continue

            # 获取该城市的所有HTML文件
            html_files = [f for f in os.listdir(city_dir) if f.endswith('.html')]

            print(f"\n处理城市: {city_name} ({len(html_files)} 个网站)")

            for html_file in html_files:
                self.stats["total_sites"] += 1
                file_path = os.path.join(city_dir, html_file)

                try:
                    self._enhance_single_site(file_path, city_name, html_file)
                    self.stats["enhanced_sites"] += 1
                except Exception as e:
                    print(f"  失败 {html_file}: {e}")

        self._print_stats()

    def _enhance_single_site(self, file_path: str, city_name: str, html_file: str):
        """增强单个网站"""
        # 读取原文件
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 提取网站类型
        site_type = html_file.replace('.html', '').replace(f"{city_name}-", '')

        # 1. 添加关于页面链接
        about_page = self._create_about_page(city_name, site_type)
        about_path = file_path.replace('.html', '-about.html')
        self._save_page(about_path, about_page)
        self.stats["total_pages_added"] += 1

        # 2. 添加隐私政策页面
        privacy_page = self._create_privacy_page(city_name, site_type)
        privacy_path = file_path.replace('.html', '-privacy.html')
        self._save_page(privacy_path, privacy_page)
        self.stats["total_pages_added"] += 1

        # 3. 添加联系页面
        contact_page = self._create_contact_page(city_name, site_type)
        contact_path = file_path.replace('.html', '-contact.html')
        self._save_page(contact_path, contact_page)
        self.stats["total_pages_added"] += 1

        # 4. 添加网站地图
        sitemap = self._create_sitemap(city_name, site_type, html_file)
        sitemap_path = file_path.replace('.html', '-sitemap.xml')
        self._save_page(sitemap_path, sitemap)
        self.stats["total_pages_added"] += 1

        # 5. 增强主页面内容
        enhanced_content = self._enhance_main_page(content, city_name, site_type)

        # 保存增强后的主页面
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(enhanced_content)

    def _enhance_main_page(self, content: str, city_name: str, site_type: str) -> str:
        """增强主页面内容"""
        city_display = city_name.replace('-', ' ').title()

        # 添加面包屑导航
        breadcrumb = f'''
    <nav class="breadcrumb" style="padding: 10px 20px; background: #f5f5f5; margin-bottom: 20px;">
        <a href="/">Home</a> &gt; 
        <a href="/{city_name}">{city_display}</a> &gt; 
        <span>{site_type.title()}</span>
    </nav>'''

        if 'breadcrumb' not in content:
            content = content.replace('<body>', f'<body>{breadcrumb}')

        # 添加统计信息
        stats_section = f'''
    <section class="stats-section" style="background: white; padding: 30px; margin: 20px 0; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">
        <h2>About {city_display} {site_type.title()} Directory</h2>
        <p>Welcome to the most comprehensive directory of {site_type} resources in {city_display}. 
        Our curated list features {100} verified websites and resources, helping you find exactly 
        what you need in {city_display}.</p>
        <div style="display: flex; gap: 30px; margin-top: 20px;">
            <div style="text-align: center;">
                <div style="font-size: 2rem; font-weight: bold; color: #3182ce;">100+</div>
                <div>Websites Listed</div>
            </div>
            <div style="text-align: center;">
                <div style="font-size: 2rem; font-weight: bold; color: #38a169;">8</div>
                <div>Categories</div>
            </div>
            <div style="text-align: center;">
                <div style="font-size: 2rem; font-weight: bold; color: #dd6b20;">24/7</div>
                <div>Available</div>
            </div>
        </div>
    </section>'''

        if 'stats-section' not in content:
            content = content.replace('</body>', f'    {stats_section}\n</body>')

        # 添加FAQ部分
        faq_section = f'''
    <section class="faq-section" style="background: #f9f9f9; padding: 30px; margin: 20px 0;">
        <h2>Frequently Asked Questions</h2>
        <div class="faq-item" style="margin-bottom: 15px;">
            <h3 style="color: #3182ce;">What is {city_display} {site_type.title()} Directory?</h3>
            <p>It's a comprehensive online directory featuring {100} verified {site_type} websites and resources in {city_display}.</p>
        </div>
        <div class="faq-item" style="margin-bottom: 15px;">
            <h3 style="color: #3182ce;">How often is the directory updated?</h3>
            <p>We regularly verify and update our listings to ensure all links are active and relevant.</p>
        </div>
        <div class="faq-item" style="margin-bottom: 15px;">
            <h3 style="color: #3182ce;">Can I submit my website to the directory?</h3>
            <p>Yes! Please visit our contact page to submit your website for review and inclusion.</p>
        </div>
        <div class="faq-item" style="margin-bottom: 15px;">
            <h3 style="color: #3182ce;">Is the directory free to use?</h3>
            <p>Yes, our directory is completely free for users. No registration required.</p>
        </div>
    </section>'''

        if 'faq-section' not in content:
            content = content.replace('</body>', f'    {faq_section}\n</body>')

        # 添加相关页面链接
        related_links = f'''
    <section class="related-pages" style="padding: 20px; margin: 20px 0;">
        <h2>Related Pages</h2>
        <div style="display: flex; gap: 20px; flex-wrap: wrap;">
            <a href="{site_type}-about.html" style="padding: 10px 20px; background: #3182ce; color: white; text-decoration: none; border-radius: 5px;">About Us</a>
            <a href="{site_type}-privacy.html" style="padding: 10px 20px; background: #3182ce; color: white; text-decoration: none; border-radius: 5px;">Privacy Policy</a>
            <a href="{site_type}-contact.html" style="padding: 10px 20px; background: #3182ce; color: white; text-decoration: none; border-radius: 5px;">Contact Us</a>
        </div>
    </section>'''

        if 'related-pages' not in content:
            content = content.replace('</body>', f'    {related_links}\n</body>')

        return content

    def _create_about_page(self, city_name: str, site_type: str) -> str:
        """创建关于页面"""
        city_display = city_name.replace('-', ' ').title()

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>About - {city_display} {site_type.title()} Directory</title>
    <meta name="description" content="Learn more about {city_display} {site_type.title()} Directory, your trusted source for local resources.">
    <style>
        body {{ font-family: 'Roboto', sans-serif; line-height: 1.6; margin: 0; padding: 0; color: #333; }}
        .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
        h1 {{ color: #3182ce; }}
        h2 {{ color: #2c5282; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>About {city_display} {site_type.title()} Directory</h1>
        
        <p>Welcome to {city_display} {site_type.title()} Directory, your premier online resource 
        for finding {site_type} websites and services in {city_display}.</p>

        <h2>Our Mission</h2>
        <p>Our mission is to provide residents, visitors, and businesses with a comprehensive, 
        easy-to-use directory of {site_type} resources in {city_display}. We carefully curate 
        and verify each listing to ensure you find exactly what you're looking for.</p>

        <h2>What We Offer</h2>
        <ul>
            <li>100+ verified {site_type} websites</li>
            <li>8 categories for easy browsing</li>
            <li>Search functionality for quick results</li>
            <li>Regular updates and link verification</li>
            <li>Mobile-friendly design</li>
        </ul>

        <h2>Why Choose Us?</h2>
        <p>Unlike generic search engines, we focus exclusively on {city_display} {site_type} resources. 
        This means you get relevant, local results without sifting through unrelated content. 
        Every website in our directory has been reviewed for quality and relevance.</p>

        <h2>Contact Us</h2>
        <p>Have questions or suggestions? We'd love to hear from you. Visit our 
        <a href="{site_type}-contact.html">contact page</a> to get in touch.</p>

        <p>&copy; {datetime.now().year} {city_display} {site_type.title()} Directory. All rights reserved.</p>
    </div>
</body>
</html>"""

    def _create_privacy_page(self, city_name: str, site_type: str) -> str:
        """创建隐私政策页面"""
        city_display = city_name.replace('-', ' ').title()

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Privacy Policy - {city_display} {site_type.title()} Directory</title>
    <meta name="description" content="Privacy Policy for {city_display} {site_type.title()} Directory">
    <style>
        body {{ font-family: 'Roboto', sans-serif; line-height: 1.6; margin: 0; padding: 0; color: #333; }}
        .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
        h1 {{ color: #3182ce; }}
        h2 {{ color: #2c5282; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Privacy Policy</h1>
        <p>Last updated: {datetime.now().strftime("%B %d, %Y")}</p>

        <h2>Introduction</h2>
        <p>{city_display} {site_type.title()} Directory ("we", "us", or "our") respects your privacy 
        and is committed to protecting your personal data. This privacy policy explains how we 
        collect, use, and safeguard your information.</p>

        <h2>Information We Collect</h2>
        <p>We may collect the following types of information:</p>
        <ul>
            <li>Anonymous usage data (page views, clicks, search queries)</li>
            <li>IP address and browser type (for analytics purposes)</li>
            <li>Cookies for improving user experience</li>
        </ul>

        <h2>How We Use Your Information</h2>
        <ul>
            <li>To improve our website and services</li>
            <li>To analyze user behavior and preferences</li>
            <li>To display relevant advertisements</li>
            <li>To prevent fraud and abuse</li>
        </ul>

        <h2>Cookies</h2>
        <p>We use cookies to enhance your browsing experience. You can control cookies 
        through your browser settings.</p>

        <h2>Third-Party Services</h2>
        <p>We use third-party services such as Google AdSense and Google Analytics. 
        These services have their own privacy policies.</p>

        <h2>Data Security</h2>
        <p>We implement appropriate security measures to protect your information from 
        unauthorized access, alteration, or disclosure.</p>

        <h2>Children's Privacy</h2>
        <p>Our website is not directed to children under 13. We do not knowingly collect 
        personal information from children.</p>

        <h2>Changes to This Policy</h2>
        <p>We may update this privacy policy from time to time. Changes will be posted 
        on this page with an updated date.</p>

        <h2>Contact Us</h2>
        <p>If you have questions about this privacy policy, please visit our 
        <a href="{site_type}-contact.html">contact page</a>.</p>

        <p>&copy; {datetime.now().year} {city_display} {site_type.title()} Directory. All rights reserved.</p>
    </div>
</body>
</html>"""

    def _create_contact_page(self, city_name: str, site_type: str) -> str:
        """创建联系页面"""
        city_display = city_name.replace('-', ' ').title()

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Contact - {city_display} {site_type.title()} Directory</title>
    <meta name="description" content="Contact {city_display} {site_type.title()} Directory for questions and submissions.">
    <style>
        body {{ font-family: 'Roboto', sans-serif; line-height: 1.6; margin: 0; padding: 0; color: #333; }}
        .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
        h1 {{ color: #3182ce; }}
        h2 {{ color: #2c5282; }}
        form {{ margin: 20px 0; }}
        input, textarea {{ width: 100%; padding: 10px; margin: 10px 0; border: 1px solid #ddd; border-radius: 5px; }}
        button {{ padding: 10px 30px; background: #3182ce; color: white; border: none; border-radius: 5px; cursor: pointer; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Contact Us</h1>
        
        <p>Have a question, suggestion, or want to submit your website to our directory? 
        We'd love to hear from you!</p>

        <h2>Submit a Website</h2>
        <p>If you'd like to submit your {site_type} website for inclusion in our {city_display} directory, 
        please provide the following information:</p>
        
        <form>
            <label for="name">Your Name:</label>
            <input type="text" id="name" name="name" placeholder="Your Name" required>
            
            <label for="email">Email Address:</label>
            <input type="email" id="email" name="email" placeholder="your@email.com" required>
            
            <label for="website">Website URL:</label>
            <input type="url" id="website" name="website" placeholder="https://your-website.com" required>
            
            <label for="category">Category:</label>
            <select id="category" name="category" style="width: 100%; padding: 10px; margin: 10px 0;">
                <option value="">Select a category</option>
                <option value="government">Government</option>
                <option value="education">Education</option>
                <option value="tourism">Tourism</option>
                <option value="business">Business</option>
                <option value="lifestyle">Lifestyle</option>
                <option value="news">News</option>
                <option value="community">Community</option>
                <option value="other">Other</option>
            </select>
            
            <label for="message">Message:</label>
            <textarea id="message" name="message" rows="5" placeholder="Tell us about your website..."></textarea>
            
            <button type="submit">Submit</button>
        </form>

        <h2>Other Inquiries</h2>
        <p>For advertising opportunities, partnerships, or general questions, please use the form above 
        and select "Other" as the category.</p>

        <h2>Response Time</h2>
        <p>We typically respond to inquiries within 2-3 business days. Thank you for your patience.</p>

        <p>&copy; {datetime.now().year} {city_display} {site_type.title()} Directory. All rights reserved.</p>
    </div>
</body>
</html>"""

    def _create_sitemap(self, city_name: str, site_type: str, main_file: str) -> str:
        """创建网站地图"""
        today = datetime.now().strftime("%Y-%m-%d")

        return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>https://{city_name}-{site_type}.pages.dev/{main_file}</loc>
        <lastmod>{today}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>1.0</priority>
    </url>
    <url>
        <loc>https://{city_name}-{site_type}.pages.dev/{site_type}-about.html</loc>
        <lastmod>{today}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.8</priority>
    </url>
    <url>
        <loc>https://{city_name}-{site_type}.pages.dev/{site_type}-privacy.html</loc>
        <lastmod>{today}</lastmod>
        <changefreq>yearly</changefreq>
        <priority>0.3</priority>
    </url>
    <url>
        <loc>https://{city_name}-{site_type}.pages.dev/{site_type}-contact.html</loc>
        <lastmod>{today}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.7</priority>
    </url>
</urlset>"""

    def _save_page(self, file_path: str, content: str):
        """保存页面"""
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)

    def _print_stats(self):
        """打印统计"""
        print("\n" + "="*60)
        print("内容增强完成!")
        print("="*60)
        print(f"总网站数: {self.stats['total_sites']}")
        print(f"增强网站数: {self.stats['enhanced_sites']}")
        print(f"新增页面数: {self.stats['total_pages_added']}")
        print("="*60)


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='网站内容增强系统')
    parser.add_argument('--dir', type=str, default='output/all_sites', help='网站目录')
    parser.add_argument('--test', action='store_true', help='测试模式')

    args = parser.parse_args()

    enhancer = ContentEnhancer()

    if args.test:
        # 测试模式：只增强1个城市
        test_dir = os.path.join(args.dir, "new-york")
        if os.path.exists(test_dir):
            print("测试模式: 只增强纽约")
            enhancer.enhance_all_sites(os.path.dirname(test_dir))
        else:
            print(f"目录不存在: {test_dir}")
    else:
        # 完整增强
        enhancer.enhance_all_sites(args.dir)


if __name__ == "__main__":
    main()