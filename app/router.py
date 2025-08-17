from app.pages import (
    HomePage,
)
from app.layouts import BaseLayout

ROUTES = [{"path": "/", "component": HomePage, "label": "Home", "layout": BaseLayout}]
