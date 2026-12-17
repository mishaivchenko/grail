"""ASGI application factory for the Grail HTTP interface."""

from fastapi import FastAPI

from grail.interfaces.http.health import router as health_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    application = FastAPI(
        title="Grail",
        description=(
            "Personal, self-hosted, AI-powered product discovery "
            "and deal intelligence platform."
        ),
        version="0.1.0",
    )
    application.include_router(health_router)
    return application


app: FastAPI = create_app()
