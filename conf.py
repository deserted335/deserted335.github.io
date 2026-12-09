# Sphinx + ABlog + Alabaster blog configuration
import datetime

project = "deserted335"
author = "deserted335"
copyright = f"{datetime.date.today().year}, {author}"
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
    "description": "",
    "github_user": "deserted335",
    "github_repo": "deserted335.github.io",
    "github_button": False,
    "fixed_sidebar": False,
    "show_powered_by": False,
}

html_sidebars = {
    "**": [
        "about.html",
        "ablog/postcard.html",
        "ablog/recentposts.html",
        "ablog/tagcloud.html",
        "ablog/categories.html",
        "ablog/archives.html",
        "searchbox.html",
    ]
}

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
