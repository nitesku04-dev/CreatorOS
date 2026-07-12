# Troubleshooting

## Pipeline cannot generate images

Check

lsof -iTCP:8188 -sTCP:LISTEN

If nothing is listening:

Start ComfyUI.

---

## FastAPI not responding

Run

uvicorn app.main:app --reload

---

## Connection refused to 8188

ComfyUI is not running.

---

## Manifest KeyError

Manifest service should always use

project.get(...)

instead of

project["..."]

---

## Wrong prompt node

Always inspect exported workflow JSON.

Node ids can change after exporting.

---

## Before debugging code

Verify

✓ FastAPI running

✓ Ollama running

✓ ComfyUI running

✓ Correct workflow selected

✓ Correct checkpoint installed

✓ Correct node ids
