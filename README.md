# calculator-app

A simple web calculator (Flask) packaged with Docker and deployable to OpenShift via Tekton.

## Run locally

```bash
python -m venv .venv && . .venv/Scripts/activate  # Windows
pip install -r requirements.txt
python app.py
# Visit http://localhost:8080
