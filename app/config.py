import os
from typing import Dict, Any

def _bool(name: str, default: bool = False) -> bool:
    val = os.getenv(name)
    if val is None:
        return default
    return val.lower() in {"1", "true", "yes", "y"}

def load_config(env_name: str) -> Dict[str, Any]:
    """
    Loads configuration from environment variables.
    Optional: integrate AWS SSM/Secrets by setting:
      - CONFIG_SSM_PATH (Parameter Store path) and/or
      - CONFIG_SECRETS_ARN (Secrets Manager secret ARN)
    For now this is env-first to keep cold start minimal.
    """
    cfg: Dict[str, Any] = {
        "ENV": env_name,
        "DEBUG": _bool("FLASK_DEBUG", False),
        "CORS_ORIGINS": os.getenv("CORS_ORIGINS", "*"),
        "DATABASE_URL": os.getenv("DATABASE_URL", ""),  # e.g., postgres://...
        "DB_USE_NULLPOOL": _bool("DB_USE_NULLPOOL", True),  # good with RDS Proxy
        "DB_POOL_SIZE": int(os.getenv("DB_POOL_SIZE", "3")),
        "DB_MAX_OVERFLOW": int(os.getenv("DB_MAX_OVERFLOW", "5")),
        "APP_VERSION": os.getenv("APP_VERSION", "dev"),
    }

    return cfg
