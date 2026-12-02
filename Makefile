# TanRain Studio. `make setup` once, then `make dev`.
PY := backend/.venv/bin/python

setup:
	python3 -m venv backend/.venv
	backend/.venv/bin/pip install -q -r backend/requirements-dev.txt
	cd frontend && npm install

setup-checks:   ## the face, text and colour check tools (large)
	backend/.venv/bin/pip install -q -r backend/requirements-checks.txt

dev:            ## backend on :8000, frontend on :5173 (open http://localhost:5173)
	$(PY) -m uvicorn backend.app:app --reload --port 8000 & cd frontend && npm run dev

test:
	cd backend && .venv/bin/pytest -q
	cd frontend && npm test

.PHONY: setup setup-checks dev test
