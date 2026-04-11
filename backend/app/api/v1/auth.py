from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models.user import User, OAuthAccount, UserRole
from app.auth.jwt import create_access_token, create_refresh_token, verify_token
from app.auth.oauth import oauth

router = APIRouter()


@router.get("/login/{provider}")
async def login(provider: str, request: Request):
    """Redirect to OAuth provider login page."""
    client = oauth.create_client(provider)
    if not client:
        raise HTTPException(status_code=400, detail=f"Unsupported provider: {provider}")
    redirect_uri = request.url_for("auth_callback", provider=provider)
    return await client.authorize_redirect(request, redirect_uri)


@router.get("/callback/{provider}")
async def auth_callback(
    provider: str,
    request: Request,
    response: Response,
    db: AsyncSession = Depends(get_db),
):
    """Handle OAuth callback, create/find user, set JWT cookies."""
    client = oauth.create_client(provider)
    if not client:
        raise HTTPException(status_code=400, detail=f"Unsupported provider: {provider}")

    token = await client.authorize_access_token(request)

    # Extract user info based on provider
    if provider == "google":
        userinfo = token.get("userinfo", {})
    elif provider == "github":
        resp = await client.get("user", token=token)
        userinfo = resp.json()
        # GitHub doesn't always include email in profile
        if not userinfo.get("email"):
            resp = await client.get("user/emails", token=token)
            emails = resp.json()
            primary = next((e for e in emails if e.get("primary")), emails[0] if emails else None)
            if primary:
                userinfo["email"] = primary["email"]
    elif provider == "facebook":
        resp = await client.get("me?fields=id,name,email,picture", token=token)
        userinfo = resp.json()
    elif provider == "auth0":
        userinfo = token.get("userinfo", {})
    else:
        raise HTTPException(status_code=400, detail=f"Unsupported provider: {provider}")

    provider_user_id = str(userinfo.get("sub") or userinfo.get("id"))
    email = userinfo.get("email")
    name = userinfo.get("name", email)
    avatar = userinfo.get("picture") or userinfo.get("avatar_url")

    if not email:
        raise HTTPException(status_code=400, detail="Email not provided by OAuth provider")

    # Find existing OAuth link
    result = await db.execute(
        select(OAuthAccount).where(
            OAuthAccount.provider == provider,
            OAuthAccount.provider_user_id == provider_user_id,
        )
    )
    oauth_account = result.scalar_one_or_none()

    if oauth_account:
        user = oauth_account.user
    else:
        # Check if user with this email exists (link account)
        result = await db.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()

        if not user:
            user = User(email=email, name=name, avatar_url=avatar, role=UserRole.default)
            db.add(user)
            await db.flush()

        oauth_link = OAuthAccount(
            user_id=user.id, provider=provider, provider_user_id=provider_user_id
        )
        db.add(oauth_link)

    # Set JWT cookies
    access = create_access_token(user.id, user.role.value)
    refresh = create_refresh_token(user.id)

    response.set_cookie("access_token", access, httponly=True, secure=True, samesite="lax", max_age=900)
    response.set_cookie("refresh_token", refresh, httponly=True, secure=True, samesite="lax", max_age=604800)

    return {"message": "Login successful", "user": {"id": user.id, "name": user.name, "role": user.role.value}}


@router.post("/refresh")
async def refresh(
    response: Response,
    refresh_token: str | None = None,
    db: AsyncSession = Depends(get_db),
):
    """Exchange a refresh token for a new access token."""
    if not refresh_token:
        raise HTTPException(status_code=401, detail="No refresh token")

    payload = verify_token(refresh_token, expected_type="refresh")
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    user_id = int(payload["sub"])
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    access = create_access_token(user.id, user.role.value)
    response.set_cookie("access_token", access, httponly=True, secure=True, samesite="lax", max_age=900)

    return {"message": "Token refreshed"}


@router.post("/logout")
async def logout(response: Response):
    """Clear auth cookies."""
    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    return {"message": "Logged out"}
