import os
import re
from pathlib import Path

# Configure Streamlit for Render
os.environ["STREAMLIT_SERVER_USESTARLETTE"] = "false"
os.environ["STREAMLIT_SERVER_ADDRESS"] = "0.0.0.0"
os.environ["STREAMLIT_SERVER_PORT"] = os.environ.get("PORT", "8501")
os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"

import streamlit
import tornado.web

from streamlit.web import bootstrap
from streamlit.web.server.server import Server

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent
APP_FILE = PROJECT_DIR / "app.py"

VERIFICATION_FILE = "googled9d4d055bb9aaf35.html"
VERIFICATION_PATH = PROJECT_DIR / VERIFICATION_FILE

# Streamlit's existing HTML template
STREAMLIT_INDEX = (
    Path(streamlit.__file__).resolve().parent
    / "static"
    / "index.html"
)

if not VERIFICATION_PATH.is_file():
    raise FileNotFoundError(
        f"Google verification file not found: {VERIFICATION_PATH}"
    )


#SEO METADATA

SEO_METADATA = """
<!-- HUEDOKU SEO METADATA -->

<meta name="description"
content="Play Huedoku, a free online color Sudoku game. Solve unlimited colorful logic puzzles, explore different difficulty levels, and challenge your logical thinking.">

<link rel="canonical"
href="https://huedoku-infinity.onrender.com/">

<meta name="robots" content="index, follow">

<meta name="theme-color" content="#20221F">


<link rel="icon"
      type="image/png"
      href="https://huedoku-infinity.onrender.com/backgrounds/logo.png">

<link rel="shortcut icon"
      href="https://huedoku-infinity.onrender.com/backgrounds/logo.png">


<meta property="og:type" content="website">

<meta property="og:title"
content="Huedoku - Unlimited Free Online Color Sudoku">

<meta property="og:description"
content="Play free online color Sudoku puzzles on Huedoku. Explore unlimited puzzles and challenge your logic.">

<meta property="og:url"
content="https://huedoku-infinity.onrender.com/">

<meta property="og:image"
content="https://huedoku-infinity.onrender.com/backgrounds/og-image.png">


<!-- Huedoku website identity -->
<meta property="og:site_name" content="Huedoku Infinity">

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "Huedoku Infinity",
  "alternateName": ["Huedoku", "Huedoku Unlimited", "Unlimited Huedoku"],
  "url": "https://huedoku-infinity.onrender.com/"
}
</script>


<meta property="og:image:width" content="1440">
<meta property="og:image:height" content="761">
<meta property="og:image:alt"
content="Huedoku - Unlimited Free Online Color Sudoku Puzzle Game">

<meta name="twitter:image"
content="https://huedoku-infinity.onrender.com/backgrounds/og-image.png">

<meta name="twitter:card" content="summary">

<meta name="twitter:title"
content="Huedoku - Unlimited Free Online Color Sudoku">

<meta name="twitter:description"
content="Play unlimited colorful Sudoku puzzles for free on Huedoku.">

<!-- END HUEDOKU SEO METADATA -->
"""

SEO_BODY_CONTENT = """
<div id="seo-static-content" style="background:#20221F; color:#d0d0d0; font-family:sans-serif; padding:16px; max-width:800px; margin:0 auto; font-size:14px; line-height:1.6;">
    <h1 style="font-size:20px; color:#ffffff; margin-bottom:8px;">Huedoku Infinity – Unlimited Free Online Color Sudoku</h1>
    <p>
        Play <strong>Huedoku Infinity</strong> (also known as <strong>Huedoku Unlimited</strong>), a free online color Sudoku puzzle game. 
        Enjoy <strong>unlimited Huedoku</strong> boards generated on demand—replace traditional numbers with vibrant colors, 
        choose multiple difficulty levels, use smart hints, and challenge your visual logic.
    </p>
</div>
"""

def inject_seo_metadata():
    if not STREAMLIT_INDEX.is_file():
        raise FileNotFoundError(f"Streamlit HTML template not found: {STREAMLIT_INDEX}")

    html = STREAMLIT_INDEX.read_text(encoding="utf-8")

    if "HUEDOKU SEO METADATA" in html:
        print("Huedoku SEO metadata already present.")
        return

    # 1. Title optimized for "Huedoku Infinity", "Huedoku Unlimited", and "Unlimited Huedoku"
    html, title_count = re.subn(
        r"<title>.*?</title>",
        "<title>Huedoku Infinity | Unlimited Huedoku – Free Online Color Sudoku</title>",
        html,
        count=1,
        flags=re.IGNORECASE | re.DOTALL
    )
    if title_count == 0:
        raise RuntimeError("Could not find the existing HTML title.")

    # 2. Inject metadata into <head>
    if "<head>" not in html:
        raise RuntimeError("Could not find HTML head element.")
    html = html.replace("<head>", "<head>\n" + SEO_METADATA, 1)

    # 3. Replace Streamlit's default noscript message as a non-JS fallback
    html, noscript_count = re.subn(
        r"<noscript>.*?</noscript>",
        """<noscript>
        <div>
            <h1>Huedoku Infinity | Unlimited Huedoku – Free Online Color Sudoku</h1>
            <p>
                Play Huedoku Infinity (Huedoku Unlimited), a free online color Sudoku puzzle game.
                Generate unlimited Huedoku puzzles, choose colors, use hints,
                and challenge your logical thinking.
            </p>
        </div>
        </noscript>""",
        html,
        count=1,
        flags=re.IGNORECASE | re.DOTALL
    )
    if noscript_count == 0:
        print("Warning: Could not find the noscript element.")


    html, body_count = re.subn(
        r"(<body[^>]*>)",
        r"\1\n" + SEO_BODY_CONTENT,
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    if body_count == 0:
        raise RuntimeError("Could not find HTML body element.")


    STREAMLIT_INDEX.write_text(html, encoding="utf-8")
    print("Huedoku SEO metadata and static body content injected successfully.")


inject_seo_metadata()


# CUSTOM STREAMLIT SERVER

class HuedokuServer(Server):

    def _create_app(self):
        app = super()._create_app()

        app.add_handlers(
            r".*",
            [
                (
                    rf"/({re.escape(VERIFICATION_FILE)})",
                    tornado.web.StaticFileHandler,
                    {"path": str(PROJECT_DIR)},
                ),
                (
                    r"/(sitemap\.xml)",
                    tornado.web.StaticFileHandler,
                    {"path": str(PROJECT_DIR)},
                ),
                (
                    r"/(robots\.txt)",
                    tornado.web.StaticFileHandler,
                    {"path": str(PROJECT_DIR)},
                ),
                (
                    r"/backgrounds/(.*)",
                    tornado.web.StaticFileHandler,
                    {"path": str(PROJECT_DIR / "backgrounds")},
                ),
            ],
        )

        return app


# Make Streamlit use our custom server
bootstrap.Server = HuedokuServer

# Start Streamlit
bootstrap.run(
    str(APP_FILE),
    False,
    [],
    {},
)