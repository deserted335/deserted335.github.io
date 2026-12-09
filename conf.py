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
html_context = {"blog_sections": blog_sections}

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
