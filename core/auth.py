"""Role-Based Access Control (RBAC) authentication and permission checks."""

import hmac
from dataclasses import dataclass
from typing import Any, Dict, Optional

from config.settings import DEFAULT_USERS, ROLES, hash_passcode


@dataclass(frozen=True)
class UserSession:
    """Authenticated node operator session."""

    username: str
    display_name: str
    role: str


def authenticate(username: str, passcode: str) -> Optional[UserSession]:
    """Validate credentials against configured RBAC accounts."""
    normalized_user = username.strip().lower()
    record = DEFAULT_USERS.get(normalized_user)
    if record is None:
        return None

    candidate_hash = hash_passcode(passcode)
    if not hmac.compare_digest(candidate_hash, record["passcode_hash"]):
        return None

    return UserSession(
        username=normalized_user,
        display_name=record["display_name"],
        role=record["role"],
    )


def get_role_info(role: str) -> Dict[str, Any]:
    """Return capability metadata for an RBAC role."""
    return ROLES.get(role.upper(), ROLES["AUDITOR"])


def has_permission(role: str, permission: str) -> bool:
    """Return True if the specified role grants the requested capability flag."""
    role_data = get_role_info(role)
    return bool(role_data.get(permission, False))
