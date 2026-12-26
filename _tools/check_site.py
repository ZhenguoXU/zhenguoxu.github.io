"""Offline preflight for publication. Requires only Python 3.9+."""
from html.parser import HTMLParser
from pathlib import Path
import argparse
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "_site"
PAGES = ["index", "research", "projects", "publications", "blog", "cv", "contact"]
REQUIRED = [name + ".html" for name in PAGES + ["en"]]


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.nav, self.entries = set(), [], [], []
        self.lang, self.h1 = None, 0
        self.feed(text)
        self.close()

    def handle_starttag(self, kind, attrs):
        attrs = dict(attrs)
        if kind == "html":
            self.lang = attrs.get("lang")
        if kind == "h1":
            self.h1 += 1
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if "data-page" in attrs:
            self.nav.append(attrs["data-page"])
        if kind == "article" and "zx-entry" in attrs.get("class", "").split():
            self.entries.append(None)
        for k in ("href", "src", "poster"):
            if k in attrs:
                self.links.append(attrs[k] or "")
                if kind == "a" and self.entries and self.entries[-1] is None:
                    self.entries[-1] = attrs[k]


def check_sources():
    errors = []
    for source in sorted((ROOT / "posts").glob("*/index.qmd")):
        meta = re.match(r"\A---\s*\n(.*?)\n---(?:\n|$)", source.read_text(encoding="utf-8-sig"), re.S)
        if not meta or not re.search(r"^draft:[ \t]+false[ \t]*$", meta[1], re.M):
            errors.append(f"{source.relative_to(ROOT)} 需要显式设置 draft: false。未公开稿请保存在 _drafts。")
        elif "待填写" in meta[1]:
            errors.append(f"{source.relative_to(ROOT)} 的元数据仍有模板占位。")
    return errors


def check_output():
    errors, pages, checked = [], {}, 0
    files = {f.relative_to(OUTPUT).as_posix(): f for f in OUTPUT.rglob("*") if f.is_file()}
    for name, file in files.items():
        if set(file.relative_to(OUTPUT).parts) & {"_templates", "_drafts", "_preview", "_tools", ".git", ".github", "_content"} or file.suffix.lower() in {".qmd", ".ipynb", ".py", ".env"}:
            errors.append(f"产物包含内部文件 {name}")
        if name.endswith(".html"):
            pages[name] = Document(file.read_text(encoding="utf-8"))
    for name in REQUIRED:
        if name not in pages:
            errors.append(f"缺少 {name}")
    for name, doc in pages.items():
        if doc.nav != PAGES or doc.h1 != 1:
            errors.append(f"{name} 导航或主标题不完整。请使用正式渲染结果。")
        if name in REQUIRED and doc.lang != ("en" if name == "en.html" else "zh-CN"):
            errors.append(f"{name} 语言标记有误。")
        for ref in doc.links:
            u = urlsplit(ref)
            if u.scheme or u.netloc:
                continue
            if not ref.strip() or ref == "#":
                errors.append(f"{name} 存在空链接。")
                continue
            checked += 1
            path = unquote(u.path)
            dest = OUTPUT / name
            if path:
                base = OUTPUT if path.startswith("/") else dest.parent
                dest = base / path.lstrip("/")
                if dest.is_dir():
                    dest = dest / "index.html"
            try:
                key = dest.resolve().relative_to(OUTPUT.resolve()).as_posix()
            except ValueError:
                errors.append(f"{name} 路径超出站点 {ref}")
                continue
            if key not in files:
                errors.append(f"{name} 找不到 {ref}")
            elif u.fragment and key in pages and unquote(u.fragment) not in pages[key].ids:
                errors.append(f"{name} 找不到页内位置 {ref}")
    if "blog.html" in pages:
        entries = pages["blog.html"].entries
        for lang in ("index.html", "en.html"):
            if lang in pages and pages[lang].entries != entries[:3]:
                errors.append(f"{lang} 最近文章与博客列表不一致。")
        expected = {str(f.relative_to(ROOT).with_suffix(".html").as_posix()) for f in (ROOT/"posts").glob("*/index.qmd")}
        if {unquote((p or "").removeprefix("./").lstrip("/")) for p in entries} != expected:
            errors.append("博客列表与 posts 中的文章不一致。")
        print(f"HTML {len(pages)} | 站内链接、锚点及资源 {checked} | 博客文章 {len(entries)}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-only", action="store_true")
    args = parser.parse_args()
    problems = check_sources()
    if not args.source_only:
        problems.extend(check_output())
    if problems:
        raise SystemExit("\n".join(problems))
    print("检查通过。")
