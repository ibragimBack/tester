from datetime import datetime, timedelta
from uuid import uuid4
from typing import Union

from sqladmin.authentication import AuthenticationBackend
from starlette.requests import Request
from starlette.responses import Response, RedirectResponse

from core.config import settings


class AdminAuth(AuthenticationBackend):
    async def login(self, request: Request) -> bool:
        form = await request.form()
        email, password = form["username"], form["password"]

        if email == settings.ADMIN_USERNAME and password == settings.ADMIN_PASSWORD:
            request.session["admin_session"] = str(uuid4())
            request.session["expire_time"] = (
                datetime.utcnow() + timedelta(days=7)
            ).isoformat()
            return True

        return RedirectResponse(
            request.url_for("admin:login"), status_code=302
        )

    async def logout(self, request: Request) -> Response:
        request.session.clear()
        return True

    async def authenticate(self, request: Request) -> Union[Response, bool]:
        session_id = request.session.get("admin_session")
        expire_time = request.session.get("expire_time")

        if not session_id or not expire_time:
            return RedirectResponse(
                request.url_for("admin:login"), status_code=302
            )
        return True

        expire_time = datetime.fromisoformat(expire_time)

        if datetime.utcnow() > expire_time:
            request.session.clear()
            return RedirectResponse(
                request.url_for("admin:login"), status_code=302
            )
        return True


authentication_backend = AdminAuth(secret_key=settings.SECRET_KEY)
