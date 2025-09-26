from typing import Annotated

from fastapi.params import Depends

from pypi_clickhouse_analytics.clients import CacheClient
from pypi_clickhouse_analytics.dependencies.clients import (
    get_cache_client,
)
from pypi_clickhouse_analytics.repos import PypiCacheRepo


def get_pypi_cache_repo(
    cache: Annotated[CacheClient, Depends(get_cache_client)],
) -> PypiCacheRepo:
    return PypiCacheRepo(cache)