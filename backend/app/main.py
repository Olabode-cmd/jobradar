"""ASGI entry point: `uvicorn app.main:app`."""

from .api.app import create_app

import utils.transport
import utils.session
app = create_app()
