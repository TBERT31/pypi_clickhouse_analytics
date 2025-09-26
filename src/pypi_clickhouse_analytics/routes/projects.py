from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends
from starlette import status

from pypi_clickhouse_analytics.dependencies.services import get_pypi_analytics_service
from pypi_clickhouse_analytics.entities.projects import (
    ProjectMeta,
)
from pypi_clickhouse_analytics.services import PyPiAnalyticsService

router = APIRouter()


@router.get(
    "/{project_name}",
    response_model=ProjectMeta,
    status_code=status.HTTP_200_OK,
)
async def get_project(
    project_name: str,
    *,
    analytics_service: Annotated[
        PyPiAnalyticsService, Depends(get_pypi_analytics_service)
    ],
) -> ProjectMeta:
    return await analytics_service.get_project_meta(project_name)