from fastapi import APIRouter

from app.schemas.content import HomeResponse, PublicItem, ResourceRead
from app.services.content_service import INDUSTRIES, RESOURCES, SERVICES, SOLUTIONS

router = APIRouter(prefix="/api/v1", tags=["public"])


@router.get("/home", response_model=HomeResponse)
async def home() -> HomeResponse:
    return HomeResponse(
        hero={
            "headline": "Enterprise cloud engineering for modern platforms.",
            "subheadline": "Cloud, DevOps, DevSecOps, platform engineering, observability, and AI-ready architecture.",
            "cta": "Start a conversation",
        },
        services=SERVICES[:6],
        solutions=SOLUTIONS,
        industries=INDUSTRIES,
        metrics=[
            {"label": "Cloud domains", "value": "12+"},
            {"label": "Future-ready modules", "value": "8"},
            {"label": "Security-first delivery", "value": "100%"},
        ],
    )


@router.get("/services", response_model=list[PublicItem])
async def services() -> list[PublicItem]:
    return SERVICES


@router.get("/solutions", response_model=list[PublicItem])
async def solutions() -> list[PublicItem]:
    return SOLUTIONS


@router.get("/industries", response_model=list[PublicItem])
async def industries() -> list[PublicItem]:
    return INDUSTRIES


@router.get("/resources", response_model=list[ResourceRead])
async def resources() -> list[ResourceRead]:
    return RESOURCES


@router.get("/company")
async def company() -> dict[str, str | list[str]]:
    return {
        "name": "VALP SYSTEMS",
        "website": "https://www.valpsystems.com",
        "domains": ["Cloud Engineering", "DevOps", "DevSecOps", "Platform Engineering", "AI Consulting"],
    }
