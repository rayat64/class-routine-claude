# Class Routine API

FastAPI backend serving a weekly class routine from in-memory mock data
(`app/data.py`). No database or external services required.

## Install

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Interactive docs: http://127.0.0.1:8000/docs

## Try it

```bash
curl "http://127.0.0.1:8000/routine?day=monday"    # class day
curl "http://127.0.0.1:8000/routine?day=friday"    # no-class day
curl "http://127.0.0.1:8000/routine?day=funday"    # 400 error
curl "http://127.0.0.1:8000/health"                # {"status":"ok"}
```

Classes run Saturday–Wednesday; Thursday and Friday return
`"No classes today! Enjoy"`.
