# 数据收集规范文档

**版本**: v1.0  
**更新日期**: 2026-07-23

---

## 🎯 数据收集目标

### 总体目标

```
300个城市 × 4000个链接 = 1,200,000个链接
```

### 单个城市目标

```
每个城市收集4000个网站链接：
├── 政府机构 (200个)
├── 新闻媒体 (300个)
├── 教育机构 (400个)
├── 旅游出行 (500个)
├── 商业服务 (600个)
├── 生活服务 (500个)
├── 社区服务 (300个)
└── 其他 (1600个)
```

---

## 📊 数据结构规范

### 链接数据结构

```python
{
    "id": "unique_id",
    "url": "https://example.com",
    "title": "网站标题",
    "description": "网站描述（50-100字）",
    "category": "government",
    "subcategory": "city_hall",
    "city": "New York",
    "state": "NY",
    "priority": 8,
    "is_active": true,
    "last_checked": "2026-07-23",
    "source": "official_website",
    "tags": ["政府", "官方", "公共服务"]
}
```

### 必填字段

- ✅ url (必须有效)
- ✅ title (5-50字)
- ✅ description (50-100字)
- ✅ category (预定义分类)
- ✅ city (城市名)
- ✅ state (州缩写)

---

## 🔍 数据收集方法

### 方法1: API调用

**适用场景**: 政府机构、教育机构

**API列表**:
```
政府API:
├── USA.gov API
├── City Government API
└── State Government API

教育API:
├── Department of Education API
├── University API
└── School District API
```

**示例代码**:
```python
import requests

def collect_government_links(city_name, state):
    """使用API收集政府网站链接"""
    api_url = f"https://api.usa.gov/government?city={city_name}&state={state}"
    response = requests.get(api_url)
    data = response.json()
    
    links = []
    for item in data['results']:
        link = {
            "url": item['url'],
            "title": item['name'],
            "description": item['description'],
            "category": "government",
            "city": city_name,
            "state": state
        }
        links.append(link)
    
    return links
```

---

### 方法2: 网页爬取

**适用场景**: 新闻媒体、旅游出行、商业服务

**爬取源**:
```
新闻媒体:
├── 当地报纸网站
├── 电视台官网
└── 新闻聚合平台

旅游出行:
├── TripAdvisor
├── Yelp
├── Google Maps
└── 官方旅游局网站
```

**示例代码**:
```python
from bs4 import BeautifulSoup
import requests

def scrape_local_news(city_name):
    """爬取当地新闻网站"""
    url = f"https://www.{city_name.lower()}.news"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    links = []
    for item in soup.find_all('a', class_='news-item'):
        link = {
            "url": item['href'],
            "title": item.text,
            "description": f"Local news from {city_name}",
            "category": "news",
            "city": city_name
        }
        links.append(link)
    
    return links
```

---

### 方法3: AI辅助生成

**适用场景**: 快速收集大量链接

**AI工具**:
- ChatGPT / Claude
- Google Gemini
- Perplexity AI

**提示词模板**:
```
请列出{city_name}, {state}最重要的100个网站，包括：
- 政府机构（20个）
- 教育机构（20个）
- 新闻媒体（20个）
- 旅游景点（20个）
- 商业服务（20个）

请以JSON格式输出，包含：
url, title, description, category
```

---

### 方法4: 人工收集

**适用场景**: 验证和补充

**人工收集流程**:
1. 搜索 "{city_name} official websites"
2. 访问政府官网找到相关链接
3. 记录网站信息
4. 验证链接有效性
5. 补充到数据库

---

## ✅ 数据验证规范

### 自动验证

```python
def validate_link(link):
    """验证链接数据"""
    
    # 1. URL有效性检查
    if not is_valid_url(link['url']):
        return False, "无效URL"
    
    # 2. 标题长度检查
    if len(link['title']) < 5 or len(link['title']) > 50:
        return False, "标题长度不符合要求"
    
    # 3. 描述长度检查
    if len(link['description']) < 50 or len(link['description']) > 100:
        return False, "描述长度不符合要求"
    
    # 4. 分类检查
    if link['category'] not in VALID_CATEGORIES:
        return False, "无效分类"
    
    # 5. 网站可访问性检查
    if not is_website_accessible(link['url']):
        return False, "网站不可访问"
    
    return True, "验证通过"
```

### 人工验证

**抽样验证**:
- 每100个链接抽样10个
- 验证链接有效性
- 验证内容相关性
- 验证分类准确性

---

## 📋 分类规范

### 主要分类

```
1. government (政府机构)
   ├── city_hall (市政府)
   ├── police (警察局)
   ├── fire (消防局)
   ├── court (法院)
   ├── library (图书馆)
   └── schools (学校系统)

2. news (新闻媒体)
   ├── newspaper (报纸)
   ├── tv (电视台)
   ├── radio (电台)
   └── online (在线新闻)

3. education (教育机构)
   ├── public_schools (公立学校)
   ├── private_schools (私立学校)
   ├── universities (大学)
   └── training (培训机构)

4. tourism (旅游出行)
   ├── attractions (景点)
   ├── hotels (酒店)
   ├── restaurants (餐厅)
   └── transport (交通)

5. business (商业服务)
   ├── shopping (购物)
   ├── automotive (汽车)
   ├── realestate (房地产)
   ├── finance (金融)
   └── legal (法律)

6. lifestyle (生活服务)
   ├── healthcare (医疗)
   ├── food (美食)
   ├── entertainment (娱乐)
   └── sports (运动)

7. community (社区服务)
   ├── community_center (社区中心)
   ├── volunteer (志愿组织)
   ├── religious (宗教机构)
   └── nonprofit (非营利组织)

8. other (其他)
   └── various (各类网站)
```

---

## 🔄 数据更新机制

### 定期更新

```
每周更新:
├── 检查链接有效性
├── 更新网站信息
└── 补充新链接

每月更新:
├── 全面数据验证
├── 清理失效链接
└── 优化分类
```

### 更新流程

```python
def update_link_database():
    """更新链接数据库"""
    
    # 1. 检查所有链接
    for link in all_links:
        if not is_website_accessible(link['url']):
            link['is_active'] = False
    
    # 2. 清理失效链接
    inactive_links = [l for l in all_links if not l['is_active']]
    remove_links(inactive_links)
    
    # 3. 补充新链接
    new_links = collect_new_links()
    add_links(new_links)
    
    # 4. 保存更新记录
    save_update_log()
```

---

## 📊 数据质量指标

### 质量目标

```
链接有效性: >95%
标题完整性: 100%
描述完整性: >95%
分类准确性: >98%
网站可访问性: >90%
```

### 质量报告

```python
def generate_quality_report(city_name):
    """生成数据质量报告"""
    
    total_links = count_links(city_name)
    valid_links = count_valid_links(city_name)
    
    report = {
        "city": city_name,
        "total_links": total_links,
        "valid_links": valid_links,
        "validity_rate": valid_links / total_links,
        "categories": count_by_category(city_name),
        "quality_score": calculate_quality_score(city_name)
    }
    
    return report
```

---

## 🚀 数据收集工具

### 推荐工具

```
API工具:
├── Postman
├── Insomnia
└── curl

爬虫工具:
├── Scrapy
├── BeautifulSoup
├── Selenium
└── Puppeteer

AI工具:
├── ChatGPT
├── Claude
├── Perplexity
└── Google Gemini

验证工具:
├── HTTP Client
├── Link Checker
└── Custom Scripts
```

---

## 📝 数据收集日志模板

### 每日日志

```markdown
## 2026-07-23 数据收集日志

### 完成情况
- 收集城市: New York, Los Angeles, Chicago
- 收集链接: 12,000个
- 验证通过: 11,400个
- 失效链接: 600个

### 问题记录
- 问题1: 某些政府网站需要VPN
- 问题2: 部分链接描述不完整

### 明日计划
- 继续收集剩余城市
- 补充描述信息
- 验证已收集链接
```

---

## 🎯 数据收集完成标准

### 单城市完成标准

- [ ] 链接数量达到4000个
- [ ] 链接有效性>95%
- [ ] 描述完整性>95%
- [ ] 分类准确性>98%
- [ ] 质量报告通过

### 整体完成标准

- [ ] 300个城市数据收集完成
- [ ] 总链接数达到1,200,000个
- [ ] 整体质量达标
- [ ] 数据验证完成

---

**文档状态**: ✅ 已完成  
**下一步**: 开始数据收集工作