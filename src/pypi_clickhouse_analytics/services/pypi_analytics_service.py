from typing import Any

from pypi_clickhouse_analytics.clients import PyPiAPIClient
from pypi_clickhouse_analytics.entities.projects import (
    ProjectMeta,
)
from pypi_clickhouse_analytics.repos import PypiCacheRepo


class PyPiAnalyticsService:
    def __init__(
        self,
        pypi_api_client: PyPiAPIClient,
        pypi_cache_repo: PypiCacheRepo,
    ) -> None:
        self.__pypi_api_client = pypi_api_client
        self.__pypi_cache_repo = pypi_cache_repo

    async def get_project_meta(self, project_name: str) -> ProjectMeta:
        cached: ProjectMeta | None = await self.__pypi_cache_repo.get_project_meta(
            project_name
        )
        if cached:
            return cached

        project_meta: dict[str, Any] = await self.__pypi_api_client.get_project_meta(
            project_name
        )
        project_meta_serialized: ProjectMeta = ProjectMeta(
            **project_meta.get("info", {})
        )
        await self.__pypi_cache_repo.set_project_meta(
            project_name, project_meta_serialized
        )

        return project_meta_serialized