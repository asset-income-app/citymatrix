#!/usr/bin/env python3
"""
CityMatrix 主程序
城市网站矩阵生成系统
"""

import os
import sys
import json
import argparse
from datetime import datetime
from typing import List

# 添加项目路径
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.config import *
from src.city_engine import CityEngine, Link
from src.template_renderer import TemplateRenderer


class CityMatrixSystem:
    """CityMatrix 系统"""

    def __init__(self):
        self.renderer = TemplateRenderer()
        self.engines: List[CityEngine] = []

    def generate_city(self, city_name: str, state: str, links: List[Link] = None) -> bool:
        """
        为单个城市生成网站矩阵

        Args:
            city_name: 城市名称
            state: 州名
            links: 链接列表（可选）

        Returns:
            是否成功
        """
        print(f"\n{'='*60}")
        print(f"开始为 {city_name}, {state} 生成网站矩阵")
        print(f"{'='*60}")

        try:
            # 创建城市引擎
            engine = CityEngine(city_name, state)

            # 如果提供了链接，使用提供的链接
            if links:
                engine.collect_links(links)
            else:
                # 否则生成测试数据
                print(f"警告: 未提供链接数据，使用测试数据")
                test_links = self._generate_test_links(city_name, state)
                engine.collect_links(test_links)

            # 生成网站
            websites = engine.generate_websites()

            if not websites:
                print(f"失败: 无法生成网站")
                return False

            # 渲染并保存网站
            self._render_and_save_websites(engine, websites)

            # 保存引擎到列表
            self.engines.append(engine)

            print(f"\n成功! {city_name} 生成了 {len(websites)} 个网站")

            return True

        except Exception as e:
            print(f"失败: {e}")
            return False

    def _generate_test_links(self, city_name: str, state: str) -> List[Link]:
        """生成测试链接数据"""
        test_links = []

        categories = list(CATEGORIES.keys())

        for i in range(LINKS_PER_CITY):
            category = categories[i % len(categories)]

            link = Link(
                id=f"{city_name.lower().replace(' ', '-')}-link-{i}",
                url=f"https://example{i}.com",
                title=f"{city_name} Website {i}",
                description=f"Official website for {city_name}, {state} - Resource {i}",
                category=category,
                subcategory=CATEGORIES[category]['subcategories'][0],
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
        print(f"\n开始渲染和保存网站...")

        output_dir = os.path.join(OUTPUT_DIR, engine.city_name.lower().replace(' ', '-'))

        for i, website in enumerate(websites):
            # 获取对应模板
            template = engine.templates[website.template_id - 1]

            # 渲染HTML
            html = self.renderer.render_website(website, template)

            # 保存HTML文件
            self.renderer.save_website(website, html, output_dir)

            # 每生成10个网站输出一次进度
            if (i + 1) % 10 == 0:
                print(f"已渲染和保存 {i + 1}/{len(websites)} 个网站")

        print(f"\n完成! 所有网站已保存到: {output_dir}")

    def batch_generate(self, cities_file: str = None):
        """
        批量生成多个城市的网站

        Args:
            cities_file: 城市列表文件（JSON）
        """
        print("\n" + "="*60)
        print("CityMatrix 批量生成系统启动")
        print("="*60)

        # 加载城市列表
        if cities_file and os.path.exists(cities_file):
            with open(cities_file, 'r', encoding='utf-8') as f:
                cities = json.load(f)
        else:
            # 使用测试城市列表
            print("使用测试城市列表（前10个美国城市）")
            cities = [
                {"name": "New York", "state": "NY"},
                {"name": "Los Angeles", "state": "CA"},
                {"name": "Chicago", "state": "IL"},
                {"name": "Houston", "state": "TX"},
                {"name": "Phoenix", "state": "AZ"},
                {"name": "Philadelphia", "state": "PA"},
                {"name": "San Antonio", "state": "TX"},
                {"name": "San Diego", "state": "CA"},
                {"name": "Dallas", "state": "TX"},
                {"name": "San Jose", "state": "CA"}
            ]

        print(f"\n准备为 {len(cities)} 个城市生成网站矩阵")

        success_count = 0

        for i, city_data in enumerate(cities):
            print(f"\n[{i+1}/{len(cities)}] 处理: {city_data['name']}, {city_data['state']}")

            success = self.generate_city(
                city_name=city_data['name'],
                state=city_data['state']
            )

            if success:
                success_count += 1

        # 输出总结
        print("\n" + "="*60)
        print("批量生成完成!")
        print("="*60)
        print(f"总城市数: {len(cities)}")
        print(f"成功生成: {success_count}")
        print(f"失败数量: {len(cities) - success_count}")
        print(f"总网站数: {success_count * WEBSITES_PER_CITY}")
        print("="*60)

    def generate_report(self):
        """生成项目报告"""
        report = {
            "project": PROJECT_NAME,
            "version": VERSION,
            "generated_at": datetime.now().isoformat(),
            "total_cities": len(self.engines),
            "total_websites": sum(len(engine.websites) for engine in self.engines),
            "total_links": sum(len(engine.links_database) for engine in self.engines),
            "cities": [engine.get_engine_stats() for engine in self.engines]
        }

        report_file = os.path.join(OUTPUT_DIR, "project_report.json")

        with open(report_file, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        print(f"\n项目报告已生成: {report_file}")

        return report


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='CityMatrix 城市网站矩阵生成系统')
    parser.add_argument('--city', type=str, help='单个城市名称')
    parser.add_argument('--state', type=str, help='州名缩写')
    parser.add_argument('--batch', action='store_true', help='批量生成模式')
    parser.add_argument('--cities-file', type=str, help='城市列表文件路径')

    args = parser.parse_args()

    # 创建系统实例
    system = CityMatrixSystem()

    # 根据参数执行不同操作
    if args.city and args.state:
        # 单城市生成
        system.generate_city(args.city, args.state)
        system.generate_report()

    elif args.batch:
        # 批量生成
        system.batch_generate(args.cities_file)
        system.generate_report()

    else:
        # 默认：生成单个测试城市
        print("提示: 使用 --city 和 --state 参数指定城市")
        print("或者使用 --batch 参数批量生成")
        print("\n示例:")
        print("  python main.py --city \"New York\" --state NY")
        print("  python main.py --batch --cities-file cities.json")
        print("\n现在运行测试模式...")

        system.generate_city("New York", "NY")
        system.generate_report()


if __name__ == "__main__":
    main()