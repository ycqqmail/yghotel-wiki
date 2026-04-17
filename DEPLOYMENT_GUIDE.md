# YGHotel知识库静态网站部署指南

静态网站已生成在 `docs/` 目录中。您可以通过以下方式分享给第三方查看：

## 1. 本地测试（立即查看）

用浏览器直接打开文件：
- 双击 `docs/index.html` 文件
- 或在浏览器地址栏输入：`file:///C:/cxxwiki/yghotel/docs/index.html`

所有链接和导航应该都能正常工作。

## 2. 部署到 GitHub Pages（推荐，免费）

如果您有GitHub账户，这是最简单的方式：

### 步骤：
1. **创建GitHub仓库**
   - 访问 https://github.com/new
   - 仓库名：`yghotel-wiki`（或您喜欢的名字）
   - 设为Public（免费）
   - 不初始化README（我们将推送现有文件）

2. **初始化本地Git仓库**
   ```bash
   cd C:\cxxwiki\yghotel
   git init
   git add .
   git commit -m "Initial commit: YGHotel知识库"
   ```

3. **连接到GitHub仓库**
   ```bash
   git remote add origin https://github.com/您的用户名/yghotel-wiki.git
   git branch -M main
   git push -u origin main
   ```

4. **启用GitHub Pages**
   - 在GitHub仓库页面，点击 Settings → Pages
   - Source: 选择 `main` 分支，文件夹选择 `/docs`
   - 点击 Save
   - 等待几分钟，网站将在 `https://您的用户名.github.io/yghotel-wiki/` 上线

## 3. 使用其他静态托管服务

### Netlify（免费，简单）
1. 访问 https://app.netlify.com/drop
2. 将 `docs/` 文件夹拖放到网页上
3. 获得 `xxxxxx.netlify.app` 网址

### Vercel（免费，快速）
1. 访问 https://vercel.com/new
2. 导入GitHub仓库，或直接上传 `docs/` 文件夹
3. 获得 `xxxxxx.vercel.app` 网址

## 4. 传统Web主机

如果您有自己的网站空间：
1. 将 `docs/` 目录下的所有文件上传到您的Web主机根目录
2. 确保目录结构保持不变
3. 通过您的域名访问

## 5. 直接分享文件夹

如果您只需要与少数人分享：
1. 压缩 `docs/` 文件夹为 `yghotel-wiki.zip`
2. 发送给需要查看的人
3. 对方解压后双击 `index.html` 即可查看

## 网站特点

✅ **完全静态**：纯HTML/CSS，无需服务器
✅ **响应式设计**：在手机和电脑上都能良好显示
✅ **完整导航**：首页、概览、实体目录、来源目录
✅ **链接正常**：所有wikilinks已转换为HTML链接
✅ **中文支持**：UTF-8编码，正确显示中文

## 维护与更新

当您更新wiki后，重新生成网站：

### 方法1：使用批处理文件（推荐）
```bash
cd C:\cxxwiki\yghotel
双击运行 generate_site.bat
```

### 方法2：使用系统Python（如果方法1失败）
```bash
cd C:\cxxwiki\yghotel
"C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe" generate_site.py
```

### 方法3：安装依赖后使用默认Python
```bash
cd C:\cxxwiki\yghotel
pip install -r requirements.txt
python generate_site.py
```

然后重新部署更新的 `docs/` 文件夹。

## 生成的文件说明

- `docs/index.html` - 知识库首页（来自wiki/index.md）
- `docs/overview.html` - 概览页（来自wiki/overview.md）
- `docs/log.html` - 更新日志（来自wiki/log.md）
- `docs/实体-index.html` - 实体目录页
- `docs/来源-index.html` - 来源目录页
- `docs/实体/` - 所有实体页面（15个）
- `docs/来源/` - 所有来源页面（6个）

## 问题排查

**Python模块错误**：如果出现"ModuleNotFoundError: No module named 'markdown'"
- 方法1：双击运行 `generate_site.bat`
- 方法2：使用系统Python：`"C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe" generate_site.py`
- 方法3：安装依赖：`pip install markdown` 或 `pip install -r requirements.txt`

**链接404错误**：确保文件路径正确，中文文件名可能在某些服务器上有编码问题
**样式丢失**：确保所有文件在同一目录下，CSS是内联的
**中文显示乱码**：确保浏览器使用UTF-8编码

---

现在您的知识库已经可以分享了！推荐使用 **GitHub Pages**，因为它免费、可靠，且生成的是永久网址。