"""Create a private draft or prepare a local, public-ready copy. No Git/network calls."""
import argparse
import datetime as dt
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT / "_drafts"
PUBLIC = ROOT / "posts"
TEMPLATE = ROOT / "_templates" / "post.qmd"
RESERVED = ("con", "prn", "aux", "nul", *(f"{s}{i}" for s in ("com", "lpt") for i in range(1, 10)))
SETTINGS = """project:
  type: default
  render: [index.qmd]
  output-dir: _preview
format:
  html:
    toc: true
    html-math-method: mathml
execute:
  enabled: false
"""


def unique_folder(parent, slug):
    if parent.is_symlink() or parent.resolve().parent != ROOT:
        raise SystemExit("目录不是本项目的普通子目录。")
    folder = parent / slug
    if folder.exists() or folder.is_symlink():
        raise SystemExit(f"已存在，未覆盖 {folder}")
    return folder


def new(slug):
    unique_folder(PUBLIC, slug)
    folder = unique_folder(PRIVATE, slug)
    text = TEMPLATE.read_text(encoding="utf-8")
    text = text.replace("date: today", "date: " + dt.date.today().isoformat(), 1)
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "_quarto.yml").write_text(SETTINGS, encoding="utf-8")
    (folder / "index.qmd").write_text(text, encoding="utf-8")
    print("私人草稿已创建", folder / "index.qmd")


def prepare(slug):
    """Copy only a reviewed document and optional publishable figures, never private notes."""
    source = PRIVATE / slug
    dest = unique_folder(PUBLIC, slug)
    doc = source / "index.qmd"
    if not doc.is_file() or doc.is_symlink() or doc.resolve().parent != source or source.resolve() != source:
        raise SystemExit("未找到该草稿或路径包含链接。")
    title = doc.read_text(encoding="utf-8-sig")
    head = re.match(r"\A---\n(.*?)\n---\s*\n(.*)", title, re.S)
    if not head:
        raise SystemExit("请检查开头的 YAML 及两条 --- 分隔行。")
    meta, body = head.groups()
    values = {}
    for key in ("title", "description", "date", "categories", "draft"):
        matches = re.findall(rf"^{key}:[ \t]*([^\n]*)$", meta, re.M)
        if len(matches) != 1 or not matches[0].strip():
            raise SystemExit(f"请在元数据中单独填写一行 {key}。")
        values[key] = matches[0].strip()
    if values["draft"] != "false":
        raise SystemExit("草稿保持私密。完成检查后才可将 draft 改为 false。")
    if any(not values[k].strip("\"' ") or "待填写" in values[k] for k in ("title", "description")):
        raise SystemExit("请填写标题和摘要。")
    try:
        dt.date.fromisoformat(values["date"].strip("'\""))
    except ValueError:
        raise SystemExit("请使用真实日期 YYYY-MM-DD。")
    if not re.fullmatch(r"\[.+\]", values["categories"]) or not values["categories"].strip("[] ,\"'"):
        raise SystemExit("请在一行内填写分类列表，例如 [图机器学习]。")
    clean = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    if not re.sub(r"^#+\s+.*$", "", clean, flags=re.M).strip():
        raise SystemExit("请填写正文。")
    figures = source / "images"
    images = []
    if figures.exists() or figures.is_symlink():
        if figures.resolve() != figures or not figures.is_dir():
            raise SystemExit("images 必须是普通文件夹。")
        for image in figures.iterdir():
            if not image.is_file() or image.resolve() != image or image.name.startswith(".") or image.suffix.lower() not in {".png",".jpg",".jpeg",".webp",".avif"}:
                raise SystemExit(f"images 只接收准备公开的图片，请移出 {image.name}。")
            images.append(image)
    dest.mkdir(exist_ok=False)
    # The template's author notes are omitted from the copy. The source stays unchanged.
    (dest / "index.qmd").write_text("---\n"+meta+"\n---\n\n"+clean.strip()+"\n", encoding="utf-8")
    for image in images:
        (dest / "images").mkdir(exist_ok=True)
        shutil.copyfile(image, dest / "images" / image.name)
    print("仅生成本地公开候选稿，未提交、未联网。后续修改请编辑", dest / "index.qmd")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["new", "prepare"])
    parser.add_argument("slug")
    args = parser.parse_args()
    if args.slug in RESERVED or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",args.slug):
        parser.error("请使用小写英文、数字及单个连字符，不能使用系统保留名称。")
    (new if args.action == "new" else prepare)(args.slug)
