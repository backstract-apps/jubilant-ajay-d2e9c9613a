"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""

import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from textwrap import dedent


# Middleware: CORS Middleware
# Slug: cors_middleware
async def cors_middleware(request: Request) -> Dict[str, Any]:
    """
    CORS Middleware
    Generated from middleware ID: mid_0350c46fda1c4c63bbc0a1df0484eb05
    """
    try:

        def setup_cors_middleware(app: FastAPI):
            """
            Setup CORS middleware with configuration from environment variables
            """

            # Get CORS configuration from environment variables
            origins = os.getenv("CORS_ORIGIN", "*").split(",")
            methods = os.getenv("CORS_METHOD", "GET,POST,PUT,DELETE,OPTIONS").split(",")
            allowed_headers = os.getenv("CORS_HEADERS", "*").split(",")
            exposed_headers = (
                os.getenv("CORS_EXPOSED_HEADERS", "").split(",")
                if os.getenv("CORS_EXPOSED_HEADERS")
                else []
            )
            credentials = os.getenv("CORS_CREDENTIALS", "false").lower() == "true"
            max_age = int(os.getenv("CORS_MAX_AGE", "3600"))

            # Add CORS middleware
            app.add_middleware(
                CORSMiddleware,
                allow_origins=origins,
                allow_credentials=credentials,
                allow_methods=methods,
                allow_headers=allowed_headers,
                expose_headers=exposed_headers,
                max_age=max_age,
            )

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: Auth Package Middleware
# Slug: auth_package_middleware
async def auth_package_middleware(request: Request) -> Dict[str, Any]:
    """
    Auth Package Middleware
    Generated from middleware ID: mid_a640d70a3b1640408b71895e167511be
    """
    try:
        # Authorization:Bearer {{token}} = request.headers.get('Authorization')

        import logging
        import os
        import jwt
        from fastapi import HTTPException
        from sqlalchemy import text
        from database import SessionLocal

        # Configure logging
        logger = logging.getLogger(__name__)

        # Define public paths that don't require authentication
        public_paths = [
            "/mayson/auth/user/register",
            "/mayson/auth/user/login",
            "/docs",
            "/openapi.json",
            "/redoc",
            "/metrics",
            "/health",
            "/healthz",
            "/favicon.ico",
        ]

        # Get the request path
        request_path = request.url.path

        # Check if any public path is in the request path
        if any(public_path in request_path for public_path in public_paths):
            logger.debug(f"Skipping authentication for public path: {request_path}")
            return {}

        # Get configuration from environment variables
        auth_package_secret_key = dedent(
            """-----BEGIN PRIVATE KEY-----
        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
        YaWcIH0KgeHsVDT+8XPWHu3abQCgYCA=
        -----END PRIVATE KEY-----
        """
        ).strip()
        auth_package_encryption = os.getenv("AUTH_P_ENCRYPTION", "HS256")
        auth_package_existing_db = (
            os.getenv("AUTH_P_EXISTING_DB", "true").lower() == "true"
        )
        auth_package_table_name = os.getenv("AUTH_P_TABLE_NAME", "mayson_platform_auth")
        auth_package_identity_key = os.getenv("AUTH_P_IDENTITY_KEY", "email")

        # Extract JWT token from Authorization header
        auth_header = request.headers.get("Authorization") or request.headers.get(
            "authorization"
        )

        if not auth_header:
            logger.warning(f"No Authorization header found for {request.url.path}")
            raise HTTPException(status_code=401, detail="Authorization header missing")

        # Extract token from "Bearer <token>" format
        token = None
        if auth_header.startswith("Bearer ") or auth_header.startswith("bearer "):
            token = auth_header[7:]
        else:
            token = auth_header

        try:
            # Decode and verify JWT token
            decoded_token = jwt.decode(
                token, auth_package_secret_key, algorithms=[auth_package_encryption]
            )

            logger.debug(
                f"JWT decoded successfully. Token contains: {list(decoded_token.keys())}"
            )

            # Extract user data from the 'data' field (as per your login service structure)
            if "data" not in decoded_token:
                raise HTTPException(
                    status_code=401,
                    detail="Invalid token structure: 'data' field not found",
                )

            user_data = decoded_token["data"]

            # Validate against database if enabled
            if auth_package_existing_db:
                if auth_package_identity_key not in user_data:
                    raise HTTPException(
                        status_code=401,
                        detail=f"Invalid token: required field '{auth_package_identity_key}' not found in token data",
                    )

                token_value = user_data[auth_package_identity_key]

                # Validate user exists in database
                db = SessionLocal()
                try:
                    query = text(
                        f"SELECT COUNT(*) FROM {auth_package_table_name} WHERE {auth_package_identity_key} = :value"
                    )
                    result = db.execute(query, {"value": token_value})
                    count = result.scalar()

                    if count == 0:
                        logger.warning(f"User {token_value} not found in database")
                        raise HTTPException(
                            status_code=401,
                            detail="Invalid token: user not found or inactive",
                        )

                    logger.debug(f"User {token_value} validated successfully")
                except Exception as e:
                    logger.error(f"Database validation error: {str(e)}")
                    raise HTTPException(
                        status_code=500,
                        detail="Error validating token against database",
                    )
                finally:
                    db.close()

            # Store decoded token in request state for use in route handlers
            request.state.decoded_token = decoded_token
            request.state.token_user_data = user_data
            request.state.token_user = user_data.get(auth_package_identity_key)

            logger.debug(
                f"Token validated successfully for user: {user_data.get(auth_package_identity_key)}"
            )

            return {"user_data": user_data, "decoded_token": decoded_token}

        except jwt.ExpiredSignatureError:
            logger.warning(f"JWT token has expired for {request.url.path}")
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError as e:
            logger.warning(f"Invalid JWT token for {request.url.path}: {str(e)}")
            raise HTTPException(status_code=401, detail="Invalid token")
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Token validation error: {str(e)}", exc_info=True)
            raise HTTPException(
                status_code=500, detail="Internal server error during authentication"
            )

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware Group Dependency Functions


async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute cors_middleware
    middleware_result = await cors_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result


async def platform_auth_authentication_middleware_group_dependency(
    request: Request,
) -> Dict[str, Any]:
    """
    Dependency function for middleware group: platform_auth_authentication_middleware_group
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute auth_package_middleware
    middleware_result = await auth_package_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result
