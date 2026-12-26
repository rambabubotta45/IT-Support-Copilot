import importlib

if __name__ == "__main__":
    try:
        uvicorn = importlib.import_module("uvicorn")
    except ModuleNotFoundError as exc:
        if exc.name != "uvicorn":
            raise
        raise SystemExit("uvicorn is not installed in the active Python environment.") from exc

    uvicorn.run("app.main:app", host="127.0.0.1", port=8080, reload=True)
