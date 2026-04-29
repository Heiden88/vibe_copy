import os
from typing import Any, Dict

from fastapi import Request
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader, select_autoescape

TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")

env = Environment(
    loader=FileSystemLoader(TEMPLATES_DIR),
    autoescape=select_autoescape(["html", "xml"]),
)


def render_template(request: Request, template_name: str, context: Dict[str, Any], status_code: int = 200) -> HTMLResponse:
    """Render a Jinja2 template and return an HTMLResponse."""
    context = dict(context)
    context["request"] = request
    context["url_for"] = request.url_for
    template = env.get_template(template_name)
    return HTMLResponse(content=template.render(**context), status_code=status_code)
