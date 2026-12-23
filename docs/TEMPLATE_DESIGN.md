# 模板设计规范文档

**版本**: v1.0  
**更新日期**: 2026-07-23

---

## 🎨 模板设计目标

### 核心目标

- ✅ **40个不同模板** - 视觉风格完全不同
- ✅ **响应式设计** - 适配桌面和移动端
- ✅ **SEO友好** - 符合搜索引擎规范
- ✅ **变现优化** - 预留广告位
- ✅ **高性能** - 快速加载

---

## 📐 模板结构设计

### 通用结构

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <!-- SEO Meta -->
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{description}">
    <meta name="keywords" content="{keywords}">
    
    <!-- Fonts -->
    <link href="https://fonts.googleapis.com/css2?family={font_family}" rel="stylesheet">
    
    <!-- Styles -->
    <style>
        /* 配色方案 */
        /* 布局样式 */
        /* 响应式样式 */
        /* 广告位样式 */
    </style>
</head>
<body>
    <!-- Header -->
    <header>
        <h1>{city_name} {website_type} Directory</h1>
        <p>{description}</p>
        <div class="stats">
            <div class="stat">
                <span class="number">{total_links}</span>
                <span class="label">Websites Listed</span>
            </div>
        </div>
    </header>
    
    <!-- Search Bar -->
    <div class="search-container">
        <input type="text" placeholder="Search websites...">
    </div>
    
    <!-- Categories -->
    <div class="categories">
        {categories_html}
    </div>
    
    <!-- Links List -->
    <div class="links-container">
        {links_list}
    </div>
    
    <!-- Sidebar Ads -->
    <aside class="sidebar">
        <!-- AdSense Ad -->
        <div class="ad-slot" data-ad-slot="{ad_slot_id}"></div>
    </aside>
    
    <!-- Footer -->
    <footer>
        <p>&copy; 2026 {city_name} Directory</p>
        <nav>
            <a href="#">Privacy Policy</a>
            <a href="#">Terms of Use</a>
            <a href="#">Contact</a>
        </nav>
    </footer>
    
    <!-- Scripts -->
    <script>
        // 搜索功能
        // 广告加载
        // 统计跟踪
    </script>
    
    <!-- AdSense -->
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"></script>
</body>
</html>
```

---

## 🎨 配色方案设计

### 10种配色方案

```css
/* 1. 蓝色系 */
.color-blue {
    --primary: #3182ce;
    --secondary: #2c5282;
    --accent: #4299e1;
    --background: #ebf8ff;
    --text: #2a4365;
    --card-bg: #ffffff;
}

/* 2. 绿色系 */
.color-green {
    --primary: #38a169;
    --secondary: #276749;
    --accent: #48bb78;
    --background: #f0fff4;
    --text: #22543d;
    --card-bg: #ffffff;
}

/* 3. 紫色系 */
.color-purple {
    --primary: #805ad5;
    --secondary: #6b46c1;
    --accent: #9f7aea;
    --background: #faf5ff;
    --text: #553c9a;
    --card-bg: #ffffff;
}

/* 4. 橙色系 */
.color-orange {
    --primary: #dd6b20;
    --secondary: #c05621;
    --accent: #ed8936;
    --background: #fffaf0;
    --text: #7b341e;
    --card-bg: #ffffff;
}

/* 5. 红色系 */
.color-red {
    --primary: #e53e3e;
    --secondary: #c53030;
    --accent: #fc8181;
    --background: #fff5f5;
    --text: #742a2a;
    --card-bg: #ffffff;
}

/* 6. 灰色系 */
.color-gray {
    --primary: #2d3748;
    --secondary: #1a202c;
    --accent: #4a5568;
    --background: #edf2f7;
    --text: #2d3748;
    --card-bg: #ffffff;
}

/* 7. 金色系 */
.color-gold {
    --primary: #d69e2e;
    --secondary: #b7791f;
    --accent: #ecc94b;
    --background: #fffff0;
    --text: #744210;
    --card-bg: #ffffff;
}

/* 8. 青色系 */
.color-teal {
    --primary: #319795;
    --secondary: #2c7a7b;
    --accent: #4fd1c5;
    --background: #e6fffa;
    --text: #234e52;
    --card-bg: #ffffff;
}

/* 9. 粉色系 */
.color-pink {
    --primary: #d53f8c;
    --secondary: #b83280;
    --accent: #ed64a6;
    --background: #fff5f7;
    --text: #97266d;
    --card-bg: #ffffff;
}

/* 10. 黑白系 */
.color-minimal {
    --primary: #000000;
    --secondary: #333333;
    --accent: #666666;
    --background: #ffffff;
    --text: #000000;
    --card-bg: #f7f7f7;
}
```

---

## 📏 布局样式设计

### 4种布局样式

```css
/* 1. 单栏布局 */
.layout-single-column {
    .container {
        max-width: 800px;
        margin: 0 auto;
        padding: 20px;
    }
    
    .links-container {
        display: flex;
        flex-direction: column;
        gap: 15px;
    }
    
    .link-item {
        padding: 15px;
        border-bottom: 1px solid #e0e0e0;
    }
}

/* 2. 两栏布局 */
.layout-two-column {
    .container {
        max-width: 1200px;
        margin: 0 auto;
        padding: 20px;
    }
    
    .links-container {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 20px;
    }
    
    .link-item {
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
}

/* 3. 三栏布局 */
.layout-three-column {
    .container {
        max-width: 1400px;
        margin: 0 auto;
        padding: 20px;
    }
    
    .links-container {
        display: grid;
        grid-template-columns: 1fr 1fr 1fr;
        gap: 20px;
    }
    
    .link-item {
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
}

/* 4. 网格布局 */
.layout-grid {
    .container {
        max-width: 1600px;
        margin: 0 auto;
        padding: 20px;
    }
    
    .links-container {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
        gap: 20px;
    }
    
    .link-item {
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        transition: transform 0.2s;
    }
    
    .link-item:hover {
        transform: translateY(-2px);
    }
}
```

---

## 🔤 字体设计

### 10种字体组合

```css
/* 1. Roboto */
.font-roboto {
    font-family: 'Roboto', sans-serif;
    h1 { font-weight: 700; }
    h2 { font-weight: 600; }
    p { font-weight: 400; }
}

/* 2. Open Sans */
.font-open-sans {
    font-family: 'Open Sans', sans-serif;
    h1 { font-weight: 700; }
    h2 { font-weight: 600; }
    p { font-weight: 400; }
}

/* 3. Lato */
.font-lato {
    font-family: 'Lato', sans-serif;
    h1 { font-weight: 700; }
    h2 { font-weight: 600; }
    p { font-weight: 400; }
}

/* 4. Montserrat */
.font-montserrat {
    font-family: 'Montserrat', sans-serif;
    h1 { font-weight: 800; }
    h2 { font-weight: 700; }
    p { font-weight: 400; }
}

/* 5. Poppins */
.font-poppins {
    font-family: 'Poppins', sans-serif;
    h1 { font-weight: 700; }
    h2 { font-weight: 600; }
    p { font-weight: 400; }
}

/* 6. Nunito */
.font-nunito {
    font-family: 'Nunito', sans-serif;
    h1 { font-weight: 700; }
    h2 { font-weight: 600; }
    p { font-weight: 400; }
}

/* 7. Source Sans Pro */
.font-source-sans {
    font-family: 'Source Sans Pro', sans-serif;
    h1 { font-weight: 700; }
    h2 { font-weight: 600; }
    p { font-weight: 400; }
}

/* 8. Rubik */
.font-rubik {
    font-family: 'Rubik', sans-serif;
    h1 { font-weight: 700; }
    h2 { font-weight: 600; }
    p { font-weight: 400; }
}

/* 9. Karla */
.font-karla {
    font-family: 'Karla', sans-serif;
    h1 { font-weight: 700; }
    h2 { font-weight: 600; }
    p { font-weight: 400; }
}

/* 10. Work Sans */
.font-work-sans {
    font-family: 'Work Sans', sans-serif;
    h1 { font-weight: 800; }
    h2 { font-weight: 700; }
    p { font-weight: 400; }
}
```

---

## 📱 响应式设计

### 移动端适配

```css
/* 响应式样式 */
@media (max-width: 768px) {
    .container {
        padding: 15px;
    }
    
    .links-container {
        grid-template-columns: 1fr;
        gap: 15px;
    }
    
    .link-item {
        padding: 15px;
    }
    
    h1 {
        font-size: 1.8rem;
    }
    
    h2 {
        font-size: 1.3rem;
    }
    
    .sidebar {
        display: none;
    }
}

@media (max-width: 480px) {
    .container {
        padding: 10px;
    }
    
    h1 {
        font-size: 1.5rem;
    }
    
    .search-container input {
        font-size: 14px;
    }
}
```

---

## 💰 广告位设计

### 广告位布局

```html
<!-- 顶部横幅广告 -->
<div class="ad-top-banner">
    <ins class="adsbygoogle"
         style="display:block"
         data-ad-client="ca-pub-xxxxx"
         data-ad-slot="xxxxx"
         data-ad-format="horizontal"
         data-full-width-responsive="true"></ins>
</div>

<!-- 侧边栏广告 -->
<aside class="sidebar">
    <div class="ad-sidebar">
        <ins class="adsbygoogle"
             style="display:block"
             data-ad-client="ca-pub-xxxxx"
             data-ad-slot="xxxxx"
             data-ad-format="vertical"></ins>
    </div>
</aside>

<!-- 内容中广告 -->
<div class="ad-in-content">
    <ins class="adsbygoogle"
         style="display:block"
         data-ad-client="ca-pub-xxxxx"
         data-ad-slot="xxxxx"
         data-ad-format="auto"
         data-full-width-responsive="true"></ins>
</div>

<!-- 底部广告 -->
<div class="ad-bottom">
    <ins class="adsbygoogle"
         style="display:block"
         data-ad-client="ca-pub-xxxxx"
         data-ad-slot="xxxxx"
         data-ad-format="horizontal"></ins>
</div>
```

### 广告位样式

```css
.ad-top-banner {
    width: 100%;
    max-width: 728px;
    height: 90px;
    margin: 20px auto;
}

.ad-sidebar {
    width: 300px;
    height: 250px;
    margin: 20px 0;
}

.ad-in-content {
    width: 100%;
    max-width: 336px;
    height: 280px;
    margin: 30px auto;
}

.ad-bottom {
    width: 100%;
    max-width: 728px;
    height: 90px;
    margin: 20px auto;
}
```

---

## 🔧 SEO优化设计

### Meta标签规范

```html
<!-- 基础Meta -->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="{city_name} {website_type} directory with {total_links} websites. Find official government, education, tourism, and business websites.">
<meta name="keywords" content="{city_name} {website_type}, {city_name} directory, {city_name} websites">

<!-- Open Graph -->
<meta property="og:title" content="{city_name} {website_type} Directory">
<meta property="og:description" content="Complete directory of {website_type} in {city_name}, {state}">
<meta property="og:type" content="website">
<meta property="og:url" content="{website_url}">
<meta property="og:image" content="{website_image}">

<!-- Twitter Card -->
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{city_name} {website_type} Directory">
<meta name="twitter:description" content="Complete directory of {website_type} in {city_name}">
<meta name="twitter:image" content="{website_image}">

<!-- Canonical -->
<link rel="canonical" href="{website_url}">
```

### 结构化数据

```html
<script type="application/ld+json">
{
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "{city_name} {website_type} Directory",
    "description": "Complete directory of {website_type} in {city_name}, {state}",
    "url": "{website_url}",
    "potentialAction": {
        "@type": "SearchAction",
        "target": "{website_url}/search?q={search_term_string}",
        "query-input": "required name=search_term_string"
    }
}
</script>
```

---

## 📋 模板清单

### 40个模板组合

```
模板ID | 配色 | 布局 | 字体
-------|------|------|------
1      | 蓝   | 单栏 | Roboto
2      | 蓝   | 两栏 | Roboto
3      | 蓝   | 三栏 | Roboto
4      | 蓝   | 网格 | Roboto
5      | 绿   | 单栏 | Open Sans
6      | 绿   | 两栏 | Open Sans
7      | 绿   | 三栏 | Open Sans
8      | 绿   | 网格 | Open Sans
9      | 紫   | 单栏 | Lato
10     | 紫   | 两栏 | Lato
...    | ...  | ...  | ...
37     | 黑白 | 单栏 | Work Sans
38     | 黑白 | 两栏 | Work Sans
39     | 黑白 | 三栏 | Work Sans
40     | 黑白 | 网格 | Work Sans
```

---

## ✅ 模板质量标准

### 视觉标准

- ✅ 配色协调美观
- ✅ 字体清晰易读
- ✅ 布局整齐美观
- ✅ 留白合理

### 功能标准

- ✅ 移动端完美适配
- ✅ 广告位合理分布
- ✅ 搜索功能正常
- ✅ 链接点击正常

### 性能标准

- ✅ 页面加载<3秒
- ✅ 文件大小<100KB
- ✅ 无JavaScript错误
- ✅ 浏览器兼容

---

## 🎯 模板生成流程

### 生成脚本

```python
def generate_template(template_id):
    """生成单个模板"""
    
    # 1. 确定配色
    color_scheme = COLOR_SCHEMES[(template_id - 1) % 10]
    
    # 2. 确定布局
    layout_type = LAYOUTS[(template_id - 1) % 4]
    
    # 3. 确定字体
    font_family = FONTS[(template_id - 1) % 10]
    
    # 4. 组合生成
    template = combine_template(
        color_scheme=color_scheme,
        layout_type=layout_type,
        font_family=font_family
    )
    
    return template
```

---

**文档状态**: ✅ 已完成  
**下一步**: 开始模板系统开发