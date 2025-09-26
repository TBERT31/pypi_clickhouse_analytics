## Install Poetry
```
pip install poetry
```

> In order poetry is well installed run the folowing command `poetry --version`

## Install needed packages
```
poetry install
poetry add fastapi uvicorn clickhouse-connect pydantic-settings httpx redis cachetools pre-commit
```

## Launch the app.
```
poetry run uvicorn pypi_clickhouse_analytics.main:app --reload
```
> The app should start on : `http://127.0.0.1:8000`


