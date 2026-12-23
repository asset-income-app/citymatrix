#!/usr/bin/env python3
"""
Cloudflare Pages 部署系统
批量部署网站到Cloudflare Pages
"""

import os
import sys
import json
import shutil
from datetime import datetime
from typing import List, Dict, Any

# 添加项目路径
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.config import *


class CloudflareDeployer:
    """Cloudflare Pages 部署器"""

    def __init__(self):
        self.deployment_stats = {
            "total_sites": 0,
            "deployed_sites": 0,
            "failed_sites": 0,
            "manifest": []
        }

    def prepare_deployment(self, source_dir: str, output_dir: str):
        """
        准备部署文件

        Args:
            source_dir: 源网站目录
            output_dir: 部署输出目录
        """
        print("\n" + "="*60)
        print("Cloudflare Pages 部署准备")
        print("="*60)

        # 清理输出目录
        if os.path.exists(output_dir):
            shutil.rmtree(output_dir)
        os.makedirs(output_dir)

        # 遍历所有城市
        cities = [d for d in os.listdir(source_dir) if os.path.isdir(os.path.join(source_dir, d))]

        print(f"发现 {len(cities)} 个城市目录")

        for i, city in enumerate(cities):
            city_dir = os.path.join(source_dir, city)

            # 获取该城市的所有网站
            websites = [f for f in os.listdir(city_dir) if f.endswith('.html')]

            print(f"[{i+1}/{len(cities)}] {city}: {len(websites)} 个网站")

            for website in websites:
                # 创建部署目录结构
                deploy_name = website.replace('.html', '')
                deploy_dir = os.path.join(output_dir, deploy_name)

                os.makedirs(deploy_dir, exist_ok=True)

                # 复制HTML文件
                src_file = os.path.join(city_dir, website)
                dst_file = os.path.join(deploy_dir, "index.html")
                shutil.copy2(src_file, dst_file)

                # 创建配置文件
                self._create_deployment_config(deploy_dir, deploy_name, city)

                # 更新统计
                self.deployment_stats["total_sites"] += 1
                self.deployment_stats["manifest"].append({
                    "name": deploy_name,
                    "city": city,
                    "file": website,
                    "deploy_url": f"https://{deploy_name}.pages.dev",
                    "created_at": datetime.now().isoformat()
                })

        # 保存部署清单
        self._save_manifest(output_dir)

        # 输出统计
        self._print_stats()

    def _create_deployment_config(self, deploy_dir: str, name: str, city: str):
        """创建部署配置文件"""
        config = {
            "name": name,
            "city": city,
            "build_command": None,
            "output_directory": ".",
            "root_directory": None,
            "environment_variables": {
                "CITY": city,
                "SITE_NAME": name
            }
        }

        config_path = os.path.join(deploy_dir, "wrangler.toml")
        with open(config_path, 'w', encoding='utf-8') as f:
            f.write(f'''name = "{name}"
type = "static"
compatibility_date = "2024-01-01"

[site]
bucket = "."
''')

        # 创建README
        readme_path = os.path.join(deploy_dir, "README.md")
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(f'''# {name}

City: {city}
Deployment: Cloudflare Pages
URL: https://{name}.pages.dev

## Deployment Steps

1. Go to Cloudflare Dashboard
2. Create new Pages project
3. Connect this directory
4. Deploy

## Files

- `index.html` - Main website file
- `wrangler.toml` - Cloudflare configuration
''')

    def _save_manifest(self, output_dir: str):
        """保存部署清单"""
        manifest_path = os.path.join(output_dir, "deployment_manifest.json")

        manifest = {
            "project": PROJECT_NAME,
            "version": VERSION,
            "generated_at": datetime.now().isoformat(),
            "total_sites": self.deployment_stats["total_sites"],
            "sites": self.deployment_stats["manifest"]
        }

        with open(manifest_path, 'w', encoding='utf-8') as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)

        print(f"\n部署清单已保存: {manifest_path}")

    def _print_stats(self):
        """打印统计信息"""
        print("\n" + "="*60)
        print("部署准备完成!")
        print("="*60)
        print(f"总网站数: {self.deployment_stats['total_sites']}")
        print("="*60)

    def generate_deployment_script(self, output_dir: str):
        """生成批量部署脚本"""
        script_path = os.path.join(output_dir, "deploy_all.sh")

        script_content = '''#!/bin/bash

# Cloudflare Pages 批量部署脚本
# 使用前请确保已安装 wrangler CLI 并登录

echo "Starting batch deployment..."

# 检查 wrangler 是否安装
if ! command -v wrangler &> /dev/null; then
    echo "Error: wrangler is not installed"
    echo "Install with: npm install -g wrangler"
    exit 1
fi

# 检查是否已登录
if ! wrangler whoami &> /dev/null; then
    echo "Please login first: wrangler login"
    exit 1
fi

# 获取所有部署目录
DEPLOY_DIRS=$(find . -maxdepth 1 -type d -not -name "." -not -name ".*" | sort)

COUNT=0
SUCCESS=0
FAILED=0

for dir in $DEPLOY_DIRS; do
    if [ -f "$dir/index.html" ]; then
        COUNT=$((COUNT + 1))
        echo "[$COUNT] Deploying: $dir"

        cd "$dir"

        if wrangler pages deploy . --project-name="$(basename $dir)" 2>&1; then
            echo "  ✓ Success"
            SUCCESS=$((SUCCESS + 1))
        else
            echo "  ✗ Failed"
            FAILED=$((FAILED + 1))
        fi

        cd ..
    fi
done

echo ""
echo "====================================="
echo "Deployment Complete!"
echo "====================================="
echo "Total: $COUNT"
echo "Success: $SUCCESS"
echo "Failed: $FAILED"
echo "====================================="
'''

        with open(script_path, 'w', encoding='utf-8') as f:
            f.write(script_content)

        print(f"部署脚本已生成: {script_path}")

    def generate_github_workflow(self, output_dir: str):
        """生成GitHub Actions工作流"""
        workflow_dir = os.path.join(output_dir, ".github", "workflows")
        os.makedirs(workflow_dir, exist_ok=True)

        workflow_content = '''name: Deploy to Cloudflare Pages

on:
  push:
    branches: [ main ]
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'

      - name: Install Wrangler
        run: npm install -g wrangler

      - name: Deploy to Cloudflare Pages
        env:
          CLOUDFLARE_API_TOKEN: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          CLOUDFLARE_ACCOUNT_ID: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
        run: |
          for dir in */; do
            if [ -f "$dir/index.html" ]; then
              echo "Deploying $dir"
              cd "$dir"
              wrangler pages deploy . --project-name="$(basename $dir)" || true
              cd ..
            fi
          done
'''

        workflow_path = os.path.join(workflow_dir, "deploy.yml")
        with open(workflow_path, 'w', encoding='utf-8') as f:
            f.write(workflow_content)

        print(f"GitHub Actions工作流已生成: {workflow_path}")


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description='Cloudflare Pages 部署系统')
    parser.add_argument('--source', type=str, default='output/all_sites', help='源网站目录')
    parser.add_argument('--output', type=str, default='output/deployment', help='部署输出目录')
    parser.add_argument('--test', action='store_true', help='测试模式（只准备1个城市）')

    args = parser.parse_args()

    deployer = CloudflareDeployer()

    if args.test:
        # 测试模式：只准备纽约
        test_source = os.path.join(args.source, "new-york")
        test_output = os.path.join(args.output, "test")

        if os.path.exists(test_source):
            print("测试模式: 只准备纽约")
            # 创建临时目录结构
            temp_dir = os.path.join(args.output, "temp_test")
            os.makedirs(temp_dir, exist_ok=True)

            # 复制纽约目录
            shutil.copytree(test_source, os.path.join(temp_dir, "new-york"))

            deployer.prepare_deployment(temp_dir, test_output)

            # 清理临时目录
            shutil.rmtree(temp_dir)
        else:
            print(f"目录不存在: {test_source}")
    else:
        # 完整部署准备
        deployer.prepare_deployment(args.source, args.output)

        # 生成部署脚本
        deployer.generate_deployment_script(args.output)

        # 生成GitHub工作流
        deployer.generate_github_workflow(args.output)


if __name__ == "__main__":
    main()