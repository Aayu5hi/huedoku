
import os
import re
from pathlib import Path

# Configure Streamlit for Render
os.environ["STREAMLIT_SERVER_USESTARLETTE"] = "false"
os.environ["STREAMLIT_SERVER_ADDRESS"] = "0.0.0.0"
os.environ["STREAMLIT_SERVER_PORT"] = os.environ.get("PORT", "8501")
os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"

import tornado.web
from streamlit.web import bootstrap
from streamlit.web.server.server import Server

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent
APP_FILE = PROJECT_DIR / "app.py"

VERIFICATION_FILE = "googled9d4d055bb9aaf35.html"
VERIFICATION_PATH = PROJECT_DIR / VERIFICATION_FILE

if not VERIFICATION_PATH.is_file():
    raise FileNotFoundError(
        f"Google verification file not found: {VERIFICATION_PATH}"
    )


class HuedokuServer(Server):

    def _create_app(self):
        # Build the normal Streamlit application
        app = super()._create_app()

        # Register Google's verification file at the website root
        app.add_handlers(
            r"huedoku-infinity\.onrender\.com$",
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
            ],
        )

        return app


# Make Streamlit use our custom server
bootstrap.Server = HuedokuServer

# Start the original Streamlit application
bootstrap.run(
    str(APP_FILE),
    False,
    [],
    {},
)
