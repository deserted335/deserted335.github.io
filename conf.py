# Sphinx + ABlog + Alabaster blog configuration

project = "deserted335"
author = "deserted335"
html_show_copyright = False  # no "©year, author" in the footer
html_show_sourcelink = False  # no "Page source" link in the footer
language = "ko"

extensions = ["ablog", "myst_parser"]

source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
exclude_patterns = ["_build", ".venv", "templates", "README.md", "Thumbs.db", ".DS_Store"]

myst_enable_extensions = ["colon_fence", "deflist", "linkify", "substitution", "dollarmath", "amsmath", "strikethrough"]
myst_heading_anchors = 3
suppress_warnings = ["myst.strikethrough"]  # HTML-only blog, so this is fine

# --- Theme -----------------------------------------------------------------
html_theme = "alabaster"
html_title = project
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_baseurl = "https://deserted335.github.io/"

html_theme_options = {
    "description": "시스템 공부, 번역, 커널 기여, 그리고 잡다한 글",
    "github_user": "deserted335",
    "github_repo": "deserted335.github.io",
    "github_button": False,
    "fixed_sidebar": False,
    "show_powered_by": False,
}

templates_path = ["_templates"]

# Sidebar (top to bottom). Templates live in _templates/.
html_sidebars = {
    "**": [
        "about.html",      # blog name + one-line description
        "postinfo.html",   # on a post page only: date · category · tags
        "sections.html",   # categories with descriptions
        "recent.html",     # 5 most recent posts
        "searchbox.html",
    ]
}

# Categories shown in the sidebar, in this order: (name, description).
# Use exactly one of these names in each post's `category:` front matter.
blog_sections = [
    ("공부", "시스템 공부 노트, 개발 문서 번역"),
    ("기록", "커널 기여, 패치와 리뷰 기록"),
    ("글", "미니 에세이, 좋은 글 읽고 쓴 후기"),
]

# URL slugs for categories/tags. ABlog's own slugify uses NFKD, which splits
# Korean syllables into jamo (e.g. blog/category/글/ is written in decomposed
# form) and GitHub Pages then answers 404. Categories get fixed English slugs;
# anything else keeps Korean in composed (NFC) form.
import re
import unicodedata

import ablog.blog
import ablog.post

blog_slugs = {"공부": "study", "기록": "log", "글": "writing"}


def _slugify(string):
    string = str(string)
    if string in blog_slugs:
        return blog_slugs[string]
    string = unicodedata.normalize("NFC", string)
    string = re.sub(r"[^\w\s-]", "", string).strip().lower()
    return re.sub(r"[-\s]+", "-", string)


ablog.blog.slugify = _slugify
ablog.post.slugify = _slugify


# Korean titles for ABlog's list pages (ABlog has no Korean translation).
def ko_collection_title(header, collection):
    header, name = str(header or ""), str(collection)
    return {
        "All": "모든 글",
        "Posts tagged": f"#{name}",
        "Posts in": f"분류: {name}",
        "Posted in": f"{name}년",
        "Posts by": f"{name}의 글",
    }.get(header, "초안" if not header else f"{header} {name}")


def ko_catalog_title(title):
    return {
        "Tags": "태그",
        "Categories": "분류",
        "All posts": "연도별",
        "Authors": "글쓴이",
    }.get(str(title), str(title))


def ko_group_label(title, collection):
    name = str(collection)
    return {"Tags": f"#{name}", "All posts": f"{name}년"}.get(str(title), name)


html_context = {"blog_sections": blog_sections}


def _add_template_helpers(app, pagename, templatename, context, doctree):
    context["ko_collection_title"] = ko_collection_title
    context["ko_catalog_title"] = ko_catalog_title
    context["ko_group_label"] = ko_group_label


def setup(app):
    app.connect("html-page-context", _add_template_helpers)

# --- ABlog -----------------------------------------------------------------
blog_title = project
blog_baseurl = "https://deserted335.github.io/"
blog_path = "blog"
blog_post_pattern = ["posts/*.md", "posts/*.rst"]
blog_authors = {"deserted335": ("deserted335", "https://github.com/deserted335")}
blog_default_author = "deserted335"
post_date_format = "%Y-%m-%d"
post_date_format_short = "%Y-%m-%d"
post_auto_excerpt = 1

# Atom/RSS feed: /blog/atom.xml
blog_feed_archives = True
blog_feed_fulltext = True
blog_feed_length = 20
