# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## Dev setup

```bash
uv venv || python -m venv .venv
# Windows: .\.venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

uv pip install -e .[dev] || pip install -e .[dev]
pre-commit install
