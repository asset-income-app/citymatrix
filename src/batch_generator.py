#!/usr/bin/env python3
"""
批量生成所有城市网站
"""

import os
import sys
import json
import time
from datetime import datetime

# 添加项目路径
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.config import *
from src.city_engine import CityEngine, Link
from src.template_renderer import TemplateRenderer
from data.us_cities import US_CITIES_300


class BatchGenerator:
    """批量生成器"""

    def __init__(self, max_cities=None):
        """
        初始化批量生成器

        Args:
            max_cities: 最大生成城市数（None表示全部）
        """
        self.renderer = TemplateRenderer()
        self.cities = US_CITIES_300[:max_cities] if max_cities else US_CITIES_300
        self.stats = {
            "total_cities": 0,
            "success_cities": 0,
            "failed_cities": 0,
            "total_websites": 0,
            "total_links": 0,
            "start_time": None,
            "end_time": None
        }

    def generate_all(self):
        """生成所有城市网站"""
        print("\n" + "="*60)
        print("CityMatrix 批量生成系统")
        print("="*60)
        print(f"目标城市数: {len(self.cities)}")
        print(f"每个城市网站数: {WEBSITES_PER_CITY}")
        print(f"预计总网站数: {len(self.cities) * WEBSITES_PER_CITY}")
        print("="*60)

        self.stats["start_time"] = datetime.now()
        self.stats["total_cities"] = len(self.cities)

        for i, city_data in enumerate(self.cities):
            city_name = city_data["name"]
            state = city_data["state"]

            print(f"\n[{i+1}/{len(self.cities)}] 处理: {city_name}, {state}")

            try:
                success = self._generate_city_websites(city_name, state)

                if success:
                    self.stats["success_cities"] += 1
                else:
                    self.stats["failed_cities"] += 1

            except Exception as e:
                print(f"失败: {e}")
                self.stats["failed_cities"] += 1

            # 每10个城市输出一次进度
            if (i + 1) % 10 == 0:
                elapsed = datetime.now() - self.stats["start_time"]
                print(f"\n--- 进度: {i+1}/{len(self.cities)} | 耗时: {elapsed} ---")

        self.stats["end_time"] = datetime.now()

        # 生成报告
        self._generate_report()

    def _generate_city_websites(self, city_name: str, state: str) -> bool:
        """生成单个城市的网站"""
        try:
            # 创建城市引擎
            engine = CityEngine(city_name, state)

            # 生成测试链接数据（后续替换为真实数据）
            test_links = self._generate_test_links(city_name, state)
            engine.collect_links(test_links)

            # 生成网站
            websites = engine.generate_websites()

            if not websites:
                return False

            # 渲染并保存网站
            self._render_and_save_websites(engine, websites)

            # 更新统计
            self.stats["total_websites"] += len(websites)
            self.stats["total_links"] += len(engine.links_database)

            return True

        except Exception as e:
            print(f"生成失败: {e}")
            return False

    def _generate_test_links(self, city_name: str, state: str):
        """生成测试链接数据"""
        test_links = []

        categories = list(CATEGORIES.keys())

        for i in range(LINKS_PER_CITY):
            category = categories[i % len(categories)]
            subcategories = CATEGORIES[category]['subcategories']
            subcategory = subcategories[i % len(subcategories)]

            link = Link(
                id=f"{city_name.lower().replace(' ', '-')}-link-{i}",
                url=f"https://example{i}.com",
                title=f"{city_name} Website {i}",
                description=f"Official website for {city_name}, {state} - Resource {i}",
                category=category,
                subcategory=subcategory,
                city=city_name,
                state=state,
                priority=i % 10,
                is_active=True,
                last_checked=datetime.now().strftime("%Y-%m-%d"),
                source="test",
                tags=[category, city_name]
            )

            test_links.append(link)

        return test_links

    def _render_and_save_websites(self, engine: CityEngine, websites: list):
        """渲染并保存网站"""
        output_dir = os.path.join(OUTPUT_DIR, "all_sites", engine.city_name.lower().replace(' ', '-'))

        for website in websites:
            # 获取对应模板
            template = engine.templates[website.template_id - 1]

            # 渲染HTML
            html = self.renderer.render_website(website, template)

            # 保存HTML文件
            self.renderer.save_website(website, html, output_dir)

    def _generate_report(self):
        """生成报告"""
        duration = self.stats["end_time"] - self.stats["start_time"]

        report = {
            "project": PROJECT_NAME,
            "version": VERSION,
            "generated_at": datetime.now().isoformat(),
            "duration": str(duration),
            "statistics": {
                "total_cities": self.stats["total_cities"],
                "success_cities": self.stats["success_cities"],
                "failed_cities": self.stats["failed_cities"],
                "total_websites": self.stats["total_websites"],
                "total_links": self.stats["total_links"],
                "websites_per_city": WEBSITES_PER_CITY,
                "links_per_website": LINKS_PER_WEBSITE
            },
            "success_rate": f"{(self.stats['success_cities'] / self.stats['total_cities']) * 100:.1f}%"
        }

        report_file = os.path.join(OUTPUT_DIR, "batch_report.json")

        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        # 输出总结
        print("\n" + "="*60)
        print("批量生成完成!")
        print("="*60)
        print(f"总城市数: {self.stats['total_cities']}")
        print(f"成功生成: {self.stats['success_cities']}")
        print(f"失败数量: {self.stats['failed_cities']}")
        print(f"总网站数: {self.stats['total_websites']}")
        print(f"总链接数: {self.stats['total_links']}")
        print(f"成功率: {report['success_rate']}")
        print(f"总耗时: {duration}")
        print("="*60)
        print(f"\n报告已保存: {report_file}")


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='批量生成所有城市网站')
    parser.add_argument('--max-cities', type=int, help='最大生成城市数（默认全部）')
    parser.add_argument('--test', action='store_true', help='测试模式（只生成5个城市）')

    args = parser.parse_args()

    # 创建生成器
    if args.test:
        print("测试模式: 只生成5个城市")
        generator = BatchGenerator(max_cities=5)
    elif args.max_cities:
        print(f"限制模式: 只生成 {args.max_cities} 个城市")
        generator = BatchGenerator(max_cities=args.max_cities)
    else:
        print("完整模式: 生成所有城市")
        generator = BatchGenerator()

    # 开始生成
    generator.generate_all()


if __name__ == "__main__":
    main()