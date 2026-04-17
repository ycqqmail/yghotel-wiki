#!/usr/bin/env python3
"""
Simple static site generator for Obsidian wiki
Converts markdown files with wikilinks to HTML static site
"""

import os
import re
import shutil
import sys
from pathlib import Path

try:
    import markdown
except ImportError:
    print("错误：缺少 markdown 模块。")
    print("请安装依赖：pip install markdown")
    print("或者使用系统Python运行：")
    print('  "C:\\Users\\Administrator\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" generate_site.py')
    print("或者双击运行 generate_site.bat")
    sys.exit(1)

def convert_wikilinks_to_markdown(content):
    """
    Convert Obsidian wikilinks [[page]] to markdown links [page](page.html)
    Also handle images ![[image.png]] to ![](image.png)
    """
    # Convert ![[image]] to ![](image)
    content = re.sub(r'!\[\[([^\]\[]+?)\]\]', r'![](\1)', content)

    # Convert [[page]] to [page](page.html)
    # Handle nested paths like [[folder/page]]
    def replace_wikilink(match):
        link_text = match.group(1)
        # Check if it's a wiki/ link
        if link_text.startswith('wiki/'):
            # Remove wiki/ prefix for cleaner URLs
            clean_link = link_text.replace('wiki/', '', 1)
            return f'[{clean_link}]({clean_link}.html)'
        elif '/' in link_text:
            # Has path separator, keep as-is but add .html
            return f'[{link_text}]({link_text}.html)'
        else:
            # Simple page name
            return f'[{link_text}]({link_text}.html)'

    content = re.sub(r'\[\[([^\]\[]+?)\]\]', replace_wikilink, content)
    return content

def markdown_to_html(md_content, title=None):
    """Convert markdown to HTML with basic styling"""
    # Convert wikilinks first
    md_content = convert_wikilinks_to_markdown(md_content)

    # Convert markdown to HTML
    html = markdown.markdown(md_content, extensions=['fenced_code', 'tables'])

    # Create full HTML page
    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title if title else 'Wiki'}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }}
        header {{
            border-bottom: 2px solid #f0f0f0;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        h1 {{ color: #2c3e50; margin-bottom: 10px; }}
        h2 {{ color: #34495e; margin-top: 30px; margin-bottom: 15px; }}
        h3 {{ color: #7f8c8d; margin-top: 20px; margin-bottom: 10px; }}
        a {{ color: #3498db; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        ul, ol {{ margin-left: 20px; margin-bottom: 15px; }}
        li {{ margin-bottom: 5px; }}
        code {{
            background: #f8f9fa;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
        }}
        pre {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            margin: 15px 0;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 15px 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }}
        th {{ background: #f2f2f2; }}
        .nav {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
        }}
        .nav a {{ margin-right: 15px; }}
        .footer {{
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #f0f0f0;
            color: #7f8c8d;
            font-size: 0.9em;
        }}
        .back-to-index {{
            display: inline-block;
            margin-bottom: 20px;
            padding: 5px 10px;
            background: #f8f9fa;
            border-radius: 3px;
        }}
    </style>
</head>
<body>
    <header>
        <h1><a href="index.html">YGHotel知识库</a></h1>
        <div class="nav">
            <a href="index.html">首页</a>
            <a href="overview.html">概览</a>
            <a href="来源-index.html">来源</a>
            <a href="实体-index.html">实体</a>
        </div>
    </header>

    <main>
        {html}
    </main>

    <footer class="footer">
        <p>由Obsidian知识库生成 | 最后更新: 2026-04-16</p>
        <p>使用Claudian AI助手维护 | <a href="log.html">查看更新日志</a></p>
    </footer>
</body>
</html>"""
    return full_html

def create_category_index(pages, category, output_dir):
    """Create index page for a category (实体, 来源, etc.)"""
    html_content = f"""<h1>{category}目录</h1>
<ul>
"""

    for page in sorted(pages):
        # Get relative path
        rel_path = page.replace('wiki/', '').replace('.md', '.html')
        page_name = os.path.basename(page).replace('.md', '')
        html_content += f'<li><a href="{rel_path}">{page_name}</a></li>\n'

    html_content += "</ul>"

    # Add back link
    html_content = '<p class="back-to-index"><a href="index.html">← 返回首页</a></p>\n' + html_content

    return markdown_to_html(html_content, f"{category}目录")

def main():
    base_dir = Path(__file__).parent
    wiki_dir = base_dir / "wiki"
    output_dir = base_dir / "docs"

    # Clean output directory
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)

    # Collect all markdown files
    md_files = []
    for root, dirs, files in os.walk(wiki_dir):
        for file in files:
            if file.endswith('.md'):
                full_path = os.path.join(root, file)
                md_files.append(full_path)

    print(f"找到 {len(md_files)} 个markdown文件")

    # Process each markdown file
    for md_file in md_files:
        # Read markdown content
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Extract title from first heading or filename
        title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
        if title_match:
            title = title_match.group(1)
        else:
            title = os.path.basename(md_file).replace('.md', '')

        # Convert to HTML
        html = markdown_to_html(content, title)

        # Determine output path
        rel_path = os.path.relpath(md_file, wiki_dir)
        output_path = output_dir / rel_path.replace('.md', '.html')
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Write HTML file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)

        print(f"已转换: {rel_path} → {output_path.relative_to(output_dir)}")

    # Create category indices
    entity_files = [f for f in md_files if '实体' in f and 'wiki' in f]
    source_files = [f for f in md_files if '来源' in f and 'wiki' in f]

    # Entity index
    if entity_files:
        entity_index = create_category_index(entity_files, "实体", output_dir)
        with open(output_dir / "实体-index.html", 'w', encoding='utf-8') as f:
            f.write(entity_index)
        print(f"已创建实体索引: 实体-index.html")

    # Source index
    if source_files:
        source_index = create_category_index(source_files, "来源", output_dir)
        with open(output_dir / "来源-index.html", 'w', encoding='utf-8') as f:
            f.write(source_index)
        print(f"已创建来源索引: 来源-index.html")

    # Create main index from wiki/index.md
    index_md = wiki_dir / "index.md"
    if index_md.exists():
        with open(index_md, 'r', encoding='utf-8') as f:
            content = f.read()
        html = markdown_to_html(content, "YGHotel知识库索引")
        with open(output_dir / "index.html", 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"已创建首页: index.html")
    else:
        # Create basic index
        html = markdown_to_html("# YGHotel知识库\n\n这是一个关于平潭金永雅阁度假酒店的知识库。", "YGHotel知识库")
        with open(output_dir / "index.html", 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"已创建默认首页: index.html")

    # Copy any images from wiki directory
    for root, dirs, files in os.walk(wiki_dir):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.svg')):
                src_path = os.path.join(root, file)
                rel_path = os.path.relpath(src_path, wiki_dir)
                dst_path = output_dir / rel_path
                dst_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_path, dst_path)
                print(f"已复制图片: {rel_path}")

    print(f"\n静态网站已生成到: {output_dir}")
    print(f"要查看网站，请用浏览器打开: {output_dir / 'index.html'}")

if __name__ == "__main__":
    main()