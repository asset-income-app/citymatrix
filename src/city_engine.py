#!/usr/bin/env python3
"""
城市引擎基类
负责管理单个城市的所有网站生成
"""

import json
import os
from typing import List, Dict, Any
from dataclasses import dataclass, asdict
from datetime import datetime

# 导入配置
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from src.config import *


@dataclass
class Link:
    """链接数据结构"""
    id: str
    url: str
    title: str
    description: str
    category: str
    subcategory: str
    city: str
    state: str
    priority: int
    is_active: bool
    last_checked: str
    source: str
    tags: List[str]


@dataclass
class Template:
    """模板数据结构"""
    id: int
    name: str
    color_scheme: Dict[str, str]
    layout_type: str
    font_family: str
    ad_positions: List[Dict[str, Any]]


@dataclass
class Website:
    """网站数据结构"""
    city: str
    state: str
    website_type: str
    template_id: int
    links: List[Link]
    url: str
    title: str
    description: str
    keywords: str
    created_at: str


class CityEngine:
    """
    城市引擎类
    负责管理单个城市的所有网站生成
    """

    def __init__(self, city_name: str, state: str):
        """
        初始化城市引擎

        Args:
            city_name: 城市名称
            state: 州名缩写
        """
        self.city_name = city_name
        self.state = state
        self.links_database: List[Link] = []
        self.templates: List[Template] = []
        self.websites: List[Website] = []

        # 初始化模板
        self._initialize_templates()

    def _initialize_templates(self):
        """初始化40个不同模板"""
        for i in range(1, TEMPLATE_COUNT + 1):
            # 确定配色方案
            color_idx = (i - 1) % len(COLOR_SCHEMES_LIST)
            color_scheme = COLOR_SCHEMES_LIST[color_idx]

            # 确定布局类型
            layout_idx = (i - 1) % len(LAYOUT_TYPES_LIST)
            layout_type = LAYOUT_TYPES_LIST[layout_idx]

            # 确定字体
            font_idx = (i - 1) % len(FONT_FAMILIES_LIST)
            font_family = FONT_FAMILIES_LIST[font_idx]

            # 创建模板
            template = Template(
                id=i,
                name=f"Template_{i}",
                color_scheme=color_scheme,
                layout_type=layout_type,
                font_family=font_family,
                ad_positions=self._get_ad_positions(layout_type)
            )

            self.templates.append(template)

    def _get_ad_positions(self, layout_type: str) -> List[Dict[str, Any]]:
        """根据布局类型获取广告位配置"""
        base_positions = [
            {"type": "top_banner", "width": 728, "height": 90},
            {"type": "bottom_banner", "width": 728, "height": 90},
            {"type": "in_content", "width": 336, "height": 280}
        ]

        if layout_type in ["two-column", "three-column"]:
            base_positions.append({"type": "sidebar", "width": 300, "height": 250})

        return base_positions

    def collect_links(self, links: List[Link]):
        """
        收集该城市的4000个链接

        Args:
            links: 链接列表
        """
        self.links_database = links
        print(f"[{self.city_name}] 已收集 {len(links)} 个链接")

    def load_links_from_file(self, file_path: str):
        """
        从文件加载链接数据

        Args:
            file_path: JSON文件路径
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            links = []
            for item in data:
                link = Link(**item)
                links.append(link)

            self.links_database = links
            print(f"[{self.city_name}] 从文件加载了 {len(links)} 个链接")

        except Exception as e:
            print(f"[{self.city_name}] 加载链接失败: {e}")

    def distribute_links(self) -> List[List[Link]]:
        """
        将4000个链接智能分配给40个网站

        Returns:
            分配后的链接列表
        """
        if len(self.links_database) < LINKS_PER_CITY:
            print(f"[{self.city_name}] 警告: 链接数量不足 ({len(self.links_database)}/{LINKS_PER_CITY})")
            return []

        websites_links = []

        for i in range(WEBSITES_PER_CITY):
            start_idx = i * LINKS_PER_WEBSITE
            end_idx = (i + 1) * LINKS_PER_WEBSITE

            website_links = self.links_database[start_idx:end_idx]
            websites_links.append(website_links)

        return websites_links

    def generate_websites(self) -> List[Website]:
        """
        生成40个网站

        Returns:
            生成的网站列表
        """
        print(f"[{self.city_name}] 开始生成 {WEBSITES_PER_CITY} 个网站...")

        # 分配链接
        websites_links = self.distribute_links()

        if not websites_links:
            print(f"[{self.city_name}] 链接分配失败，无法生成网站")
            return []

        websites = []

        for i, (links, template) in enumerate(zip(websites_links, self.templates)):
            # 生成网站类型名称
            website_type = self._get_website_type(i)

            # 生成网站URL
            url = self._generate_website_url(website_type)

            # 生成网站元数据
            title, description, keywords = self._generate_metadata(website_type, links)

            # 创建网站对象
            website = Website(
                city=self.city_name,
                state=self.state,
                website_type=website_type,
                template_id=template.id,
                links=links,
                url=url,
                title=title,
                description=description,
                keywords=keywords,
                created_at=datetime.now().isoformat()
            )

            websites.append(website)

            if (i + 1) % 10 == 0:
                print(f"[{self.city_name}] 已生成 {i + 1}/{WEBSITES_PER_CITY} 个网站")

        self.websites = websites
        print(f"[{self.city_name}] 完成！生成了 {len(websites)} 个网站")

        return websites

    def _get_website_type(self, index: int) -> str:
        """根据索引获取网站类型（40个唯一类型）"""
        # 40个不同的网站类型，确保文件名不重复
        types = [
            "government", "education", "tourism", "business", "lifestyle",
            "news", "community", "services", "transport", "health",
            "government-2", "education-2", "tourism-2", "business-2", "lifestyle-2",
            "news-2", "community-2", "services-2", "transport-2", "health-2",
            "government-3", "education-3", "tourism-3", "business-3", "lifestyle-3",
            "news-3", "community-3", "services-3", "transport-3", "health-3",
            "government-4", "education-4", "tourism-4", "business-4", "lifestyle-4",
            "news-4", "community-4", "services-4", "transport-4", "health-4"
        ]
        return types[index % len(types)]

    def _generate_website_url(self, website_type: str) -> str:
        """生成网站URL"""
        slug = f"{self.city_name.lower().replace(' ', '-')}-{website_type}"
        return f"https://{slug}.pages.dev"

    def _generate_metadata(self, website_type: str, links: List[Link]) -> tuple:
        """生成网站元数据"""
        title = f"{self.city_name} {website_type.title()} Directory"

        description = f"Complete directory of {website_type} in {self.city_name}, {self.state}. "
        description += f"Find {len(links)} official websites and resources."

        keywords = f"{self.city_name} {website_type}, {self.city_name} directory, {self.city_name} websites"

        return title, description, keywords

    def save_websites_to_json(self, output_dir: str):
        """
        将网站数据保存为JSON

        Args:
            output_dir: 输出目录
        """
        os.makedirs(output_dir, exist_ok=True)

        for website in self.websites:
            file_name = f"{self.city_name.lower().replace(' ', '-')}-{website.website_type}.json"
            file_path = os.path.join(output_dir, file_name)

            # 转换为字典
            website_dict = asdict(website)
            website_dict['links'] = [asdict(link) for link in website.links]

            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(website_dict, f, indent=2, ensure_ascii=False)

        print(f"[{self.city_name}] 已保存 {len(self.websites)} 个网站配置")

    def get_engine_stats(self) -> Dict[str, Any]:
        """获取引擎统计信息"""
        return {
            "city": self.city_name,
            "state": self.state,
            "total_links": len(self.links_database),
            "total_templates": len(self.templates),
            "total_websites": len(self.websites),
            "links_per_website": LINKS_PER_WEBSITE,
            "status": "ready" if len(self.links_database) >= LINKS_PER_CITY else "insufficient_links"
        }


def main():
    """测试城市引擎"""
    # 创建纽约城市引擎
    engine = CityEngine("New York", "NY")

    # 模拟收集4000个链接
    test_links = []
    for i in range(4000):
        link = Link(
            id=f"link_{i}",
            url=f"https://example{i}.com",
            title=f"Website {i}",
            description=f"This is website {i} description",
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

    # 收集链接
    engine.collect_links(test_links)

    # 生成网站
    websites = engine.generate_websites()

    # 获取统计信息
    stats = engine.get_engine_stats()
    print("\n引擎统计信息:")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()