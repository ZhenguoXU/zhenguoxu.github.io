# 个人主页与技术博客

用 Quarto 编辑和预览，用 GitHub Pages 托管。中文与英文首页共用研究方向、论文和最近文章。导航保留 Home、Research、Projects、Publications、Blog、CV、Contact 七个栏目。英文首页有独立的简介和代表项目文字，其他栏目与文章默认使用中文。

## 1. 先在本机查看

打开新的 PowerShell，进入本项目根目录。以下命令只处理本机文件。

```powershell
Set-Location -LiteralPath "$HOME\Documents\Skydive\zhenguoxu.github.io"
$Python = Join-Path $HOME 'anaconda3\python.exe'
quarto --version
quarto preview --host 127.0.0.1
```

- 浏览器会打开本地网址。修改源文件后保存即可查看结果。按 **Ctrl+C** 停止预览。
- 也可以直接打开 `_site/index.html` 查看上次生成的页面。浏览器以本地文件方式打开时会限制部分脚本，正式检查时建议使用上面的预览命令。
- 右上角 **EN** 与 **中文** 进入对应的首页，月亮按钮切换明暗主题。大屏右侧图标可直接跳至本页段落。窄屏使用菜单按钮。
- “填写提示”在本机浏览时显示。尚未填写的页面显示空状态。正式构建前不要把私人信息放到源文件的注释里。
- 站点使用 Quarto **1.11.10**。辅助脚本只用 Python 3.9 以上的标准库。当前示例使用本机已有的 Anaconda Python，无须切换研究项目的环境。每个新终端都要先设置 `$Python`。如已激活可用的 Python，也可将 `& $Python` 写成 `python`。

## 2. 填写页面

优先修改 `_content` 里的 Markdown 文件。用真实内容替换整段注释，去掉 `<!--` 和 `-->`，保存为 UTF-8。可先只写一句话。文件中没有可显示的内容时会保留简短提示。

| 想改的内容 | 源文件 |
|---|---|
| 中文和英文首页简介 | `_content/about.md`、`_content/about-en.md` |
| 中文和英文首页代表项目 | `_content/selected.md`、`_content/selected-en.md` |
| 研究方向的三个分区 | `_content/graph.md`、`_content/knowledge.md`、`_content/quant.md` |
| 项目页 | 先显示中文代表项目，再显示 `_content/projects.md` |
| 精选论文与其他论文 | 两个首页共用 `_content/papers.md`，论文页另外读取 `_content/publications.md` |
| 简历和联系方式 | `_content/cv.md`、`_content/contact.md` |
| 页面布局、导航、主题 | 根目录对应的 `.qmd` 文件、`_includes/header.html`、`_includes/footer.html`、`assets/site.css`、`assets/site.js` |
| 站点地址、输出目录、渲染范围 | `_quarto.yml` |

**首页头像**使用自制的 ZX 字母图案。准备好公开照片后，把裁好的正方形照片放到 `assets/profile.webp`，将 `index.qmd` 和 `en.qmd` 的 `assets/profile.svg` 改成新路径。需要头像说明时同时填写 `alt`。换头像前请移除照片的定位信息。

**项目**建议写明问题、个人贡献、实现方法、验证结果及局限。代表项目使用三级标题，其他项目使用二级标题。先核实代码或演示地址，再加 Markdown 链接。已在代表项目中填写的内容不必在其他项目中重复。

**简历与联系**按需填写。只有公开版 PDF 确实放在 `assets/cv.pdf` 后，才添加 `[下载简历](assets/cv.pdf)`。所有 `assets` 文件都会进入网站，请只放可公开的材料。

## 3. 新建第一篇私密草稿

在项目根目录运行。将 `my-first-note` 换成固定的英文短名。只用小写字母、数字和连字符。短名决定将来的网址。

```powershell
& $Python .\_tools\post.py new my-first-note
```

脚本从 `_templates/post.qmd` 复制一份文章到 `_drafts/my-first-note/index.qmd`，写入当天日期并保留 `draft: true`。重名时停止，不会覆盖已有稿件。每篇私密草稿都有独立的本地预览配置。

### 填写文章开头的元数据

```yaml
---
title: "待填写标题"
description: "待填写摘要"
date: today
categories: [图机器学习, AI 工程]
draft: true
---
```

| 字段 | 填写方法 |
|---|---|
| `title` | 具体问题或结论，保留双引号。 |
| `description` | 用一句话写清读者能学到什么，作为列表摘要。 |
| `date` | 建稿脚本已把 `today` 换成建稿日期。整理公开版时改成实际发布日期，格式为 `YYYY-MM-DD`。日期只决定排序，不负责定时发布。 |
| `categories` | 保持单行方括号格式。建议统一使用“图机器学习”“知识工程”“金融量化”“AI 工程”，可多选。文章使用新分类后会自动产生筛选按钮。 |
| `draft` | 写作期间保持 `true`。准备复制到公开目录时才改为 `false`。 |

小节可增删。行内公式使用 `$x_i$`，独立公式使用 `$$` 包围。普通代码块用三个反引号加语言名。全站默认只展示代码，不会执行代码块。需要附图时，将可公开的 PNG、JPG、JPEG、WebP 或 AVIF 图片直接放入该稿件的 `images` 文件夹，使用 `![图的简要说明](images/文件名.png)` 引用。

### 单独预览草稿

```powershell
Push-Location -LiteralPath .\_drafts\my-first-note
quarto render --no-execute
if ($LASTEXITCODE -eq 0) { Invoke-Item -LiteralPath .\_preview\index.html }
Pop-Location
```

这是只看正文的预览，修改后重新运行即可。它不会接入公开博客或首页。请保留草稿目录内的 `_quarto.yml`。草稿及其预览位于 `_drafts`，由 Git 忽略，也不在站点的渲染范围内。它们仅存本机，请自行保留私人备份。

## 4. 生成本地公开候选稿

检查全文、标题、摘要、日期、分类、图片和数据授权。准备好后将文章开头改为 `draft: false`，然后回到项目根目录。

```powershell
& $Python .\_tools\post.py prepare my-first-note
```

该命令只在本机生成 `posts/my-first-note/index.qmd` 和对应的 `images`。它不提交任何文件。已有同名公开候选稿时会停止。私人原稿保留不动，此后请直接修改 `posts` 中的公开稿。草稿中的 HTML 注释会从首次复制出的正文中移除。

**公开边界**　公开 GitHub 仓库中的源文件也能被阅读。将未发布工作留在 `_drafts`，禁止强制添加这个目录。不要把草稿、私人简历或未获公开许可的数据放到 `posts`、`assets` 或 `_content`。即使一篇文章用了 `draft: true`，该标记也无法保护已经提交的源文件。

## 5. 本地验收

停止先前的预览，在根目录运行以下命令。

```powershell
& $Python .\_tools\check_site.py --source-only
if ($LASTEXITCODE -ne 0) { throw '请先检查文章元数据' }
quarto render --no-execute
if ($LASTEXITCODE -ne 0) { throw '渲染失败，请查看上面的提示' }
& $Python .\_tools\check_site.py
```

检查脚本核对七栏导航、两种首页语言、内部链接、锚点、静态资源和文章列表，检查正式输出中是否出现草稿目录及源文件。它不会访问外部网址。目视复核时，确认中英文首页最多展示最新三篇，博客页按日期倒序展示全部文章，分类、搜索和“清除筛选”均可用。英文首页保留文章的原始语言。

`_site` 是生成目录，`.quarto` 是缓存。直接修改它们的内容会在下次构建时丢失。添加图片或修改分类后若预览陈旧，请停止预览，重新运行完整渲染。

## 6. 日后决定上线时再做

目前配置只在本地。工作流 `.github/workflows/pages.yml` 在收到 main 分支推送或手动触发时构建和检查。只有 main 分支且仓库变量 `PUBLISH_PAGES` 等于小写 `true` 才会上传 `_site` 并部署。默认关闭发布。

1. 在自己的 GitHub 账号下创建空的 `zhenguoxu.github.io` 仓库。已有同名仓库时，先核对归属和历史。以下首次关联步骤只适用于新建的空仓库。
2. 在本地项目根目录先检查是否已有 Git 仓库。全新目录可运行 `git init -b main`。已有仓库请核对 `git remote -v` 和当前分支，避免错误关联。
3. 初次提交只选公开源文件，逐项检查暂存区。辅助脚本、模板和使用说明也属于仓库的公开内容。

   ```powershell
   git add -- .github .gitattributes .gitignore _quarto.yml _content _includes _templates _tools assets posts *.qmd README.md
   git status --short
   git diff --cached --stat
   git diff --cached
   ```

4. 确认所有暂存内容可公开后再提交、关联和推送。核对下一段中的账号和地址与新仓库页面一致。首次推送将公开仓库内已提交的文件，即使网站发布仍处于关闭状态。

   ```powershell
   git commit -m "Build personal website and technical blog"
   git remote add origin https://github.com/ZhenguoXU/zhenguoxu.github.io.git
   git push -u origin main
   ```

5. 进入仓库 **Settings → Pages → Build and deployment → Source**，选择 **GitHub Actions**。在 **Actions** 查看首次构建的检查结果。
6. 确认可以发布时，到 **Settings → Secrets and variables → Actions → Variables** 添加仓库变量 `PUBLISH_PAGES`，值为 `true`。然后在 **Actions → Verify and publish Quarto site → Run workflow** 手动选择 main 运行一次。部署完成后查看运行记录提供的网址，并检查手机和桌面访问。
7. 后续更新先本地渲染并检查，仅暂存变更文章或页面，核对差异，再提交和推送 main。若只想暂停后续部署，将变量改为 `false`，已上线内容仍会保留。

## 7. 写作参考

以下网站仅作写作参考，不会显示在博客列表里。

- [阮一峰的网络日志](https://www.ruanyifeng.com/blog/)　用固定栏目和连续编号组织长期更新。
- [Distill 图神经网络专题](https://distill.pub/2021/gnn-intro/)　用小图展示邻居信息如何逐层传递，再解释数学操作。
- [Eugene Yan](https://eugeneyan.com/writing/llm-patterns/)　把大模型系统设计、检索和评估放在同一个问题中讨论。
- [Lil’Log](https://lilianweng.github.io/)　适合学习长文的目录设计、论文对照和引用组织。
- [QuantInsti](https://blog.quantinsti.com/)　把量化问题、计算方法、Python 实现和回测偏差放在一起讲。

## 8. 官方资料

[Quarto 博客](https://quarto.org/docs/websites/website-blog.html) · [草稿的渲染与预览规则](https://quarto.org/docs/websites/website-drafts.html) · [GitHub Pages 自定义工作流](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
