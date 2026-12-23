#!/usr/bin/env python3
"""
质量检查系统
检查网站质量和SEO配置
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


class QualityChecker:
    """质量检查器"""

    def __init__(self):
        self.results = {
            "total_files": 0,
            "passed_files": 0,
            "failed_files": 0,
            "warnings": [],
            "errors": [],
            "quality_scores": []
        }

    def check_all_sites(self, base_dir: str):
        """
        检查所有网站质量

        Args:
            base_dir: 网站根目录
        """
        print("\n" + "="*60)
        print("网站质量检查系统")
        print("="*60)

        # 遍历所有城市
        for city_name in os.listdir(base_dir):
            city_dir = os.path.join(base_dir, city_name)

            if not os.path.isdir(city_dir):
                continue

            html_files = [f for f in os.listdir(city_dir) if f.endswith('.html')]

            for html_file in html_files:
                file_path = os.path.join(city_dir, html_file)
                self._check_single_file(file_path, city_name, html_file)

        self._generate_report()

    def _check_single_file(self, file_path: str, city_name: str, html_file: str):
        """检查单个文件"""
        self.results["total_files"] += 1

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            score = 0
            max_score = 10
            issues = []

            # 1. 检查DOCTYPE
            if content.startswith('<!DOCTYPE html>'):
                score += 1
            else:
                issues.append("Missing DOCTYPE")

            # 2. 检查meta charset
            if 'charset="UTF-8"' in content or "charset='UTF-8'" in content:
                score += 1
            else:
                issues.append("Missing charset meta")

            # 3. 检查viewport
            if 'viewport' in content:
                score += 1
            else:
                issues.append("Missing viewport meta")

            # 4. 检查title标签
            if '<title>' in content and '</title>' in content:
                score += 1
            else:
                issues.append("Missing title tag")

            # 5. 检查meta description
            if 'name="description"' in content:
                score += 1
            else:
                issues.append("Missing meta description")

            # 6. 检查meta keywords
            if 'name="keywords"' in content:
                score += 1
            else:
                issues.append("Missing meta keywords")

            # 7. 检查Open Graph标签
            if 'og:title' in content:
                score += 1
            else:
                issues.append("Missing Open Graph tags")

            # 8. 检查结构化数据
            if 'application/ld+json' in content:
                score += 1
            else:
                issues.append("Missing structured data")

            # 9. 检查响应式设计
            if '@media' in content:
                score += 1
            else:
                issues.append("Missing responsive CSS")

            # 10. 检查AdSense配置
            if 'adsbygoogle' in content:
                score += 1
            else:
                issues.append("Missing AdSense code")

            # 记录结果
            quality_score = (score / max_score) * 100

            self.results["quality_scores"].append({
                "file": f"{city_name}/{html_file}",
                "score": quality_score,
                "issues": issues
            })

            if quality_score >= 80:
                self.results["passed_files"] += 1
            else:
                self.results["failed_files"] += 1
                if issues:
                    self.results["warnings"].append({
                        "file": f"{city_name}/{html_file}",
                        "issues": issues
                    })

        except Exception as e:
            self.results["failed_files"] += 1
            self.results["errors"].append({
                "file": f"{city_name}/{html_file}",
                "error": str(e)
            })

    def _generate_report(self):
        """生成质量报告"""
        # 计算平均分
        if self.results["quality_scores"]:
            avg_score = sum(q["score"] for q in self.results["quality_scores"]) / len(self.results["quality_scores"])
        else:
            avg_score = 0

        # 按分数排序
        sorted_scores = sorted(self.results["quality_scores"], key=lambda x: x["score"])

        # 统计问题
        issue_counts = {}
        for q in self.results["quality_scores"]:
            for issue in q["issues"]:
                if issue not in issue_counts:
                    issue_counts[issue] = 0
                issue_counts[issue] += 1

        report = {
            "project": PROJECT_NAME,
            "version": VERSION,
            "check_date": datetime.now().isoformat(),
            "summary": {
                "total_files": self.results["total_files"],
                "passed_files": self.results["passed_files"],
                "failed_files": self.results["failed_files"],
                "pass_rate": f"{(self.results['passed_files'] / self.results['total_files']) * 100:.1f}%" if self.results["total_files"] > 0 else "0%",
                "average_score": f"{avg_score:.1f}%"
            },
            "common_issues": issue_counts,
            "lowest_scores": sorted_scores[:10],
            "highest_scores": sorted_scores[-10:][::-1]
        }

        # 保存报告
        report_path = os.path.join(OUTPUT_DIR, "quality_report.json")
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        # 打印报告
        print("\n" + "="*60)
        print("质量检查报告")
        print("="*60)
        print(f"总文件数: {self.results['total_files']}")
        print(f"通过文件数: {self.results['passed_files']}")
        print(f"失败文件数: {self.results['failed_files']}")
        print(f"通过率: {report['summary']['pass_rate']}")
        print(f"平均质量分: {report['summary']['average_score']}")
        print("\n常见问题:")
        for issue, count in sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  - {issue}: {count} 个文件")
        print("="*60)
        print(f"\n详细报告已保存: {report_path}")


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='网站质量检查系统')
    parser.add_argument('--dir', type=str, default='output/all_sites', help='网站目录')
    parser.add_argument('--test', action='store_true', help='测试模式')

    args = parser.parse_args()

    checker = QualityChecker()

    if args.test:
        # 测试模式：只检查1个城市
        test_dir = os.path.join(args.dir, "new-york")
        if os.path.exists(test_dir):
            print("测试模式: 只检查纽约")
            # 创建临时目录结构
            import tempfile
            import shutil
            temp_dir = tempfile.mkdtemp()
            temp_city = os.path.join(temp_dir, "new-york")
            shutil.copytree(test_dir, temp_city)

            checker.check_all_sites(temp_dir)

            # 清理
            shutil.rmtree(temp_dir)
        else:
            print(f"目录不存在: {test_dir}")
    else:
        checker.check_all_sites(args.dir)


if __name__ == "__main__":
    main()