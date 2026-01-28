# FastAPI headers logger

Run locally:

```bash
python -m pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Test with curl:

```bash
curl -v -H "X-Test: hello" http://127.0.0.1:8000/headers
```

You will see header lines printed to stdout (where the server runs) via the Python `logging` output.
