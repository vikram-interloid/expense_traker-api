
import os

# Test-only configuration for CI.
# These values must never be used in production.

os.environ.setdefault("APP_NAME", "Expense Tracker")
os.environ.setdefault("APP_VERSION", "0.1.0")
os.environ.setdefault("APP_ENV", "test")
os.environ.setdefault("DEBUG", "false")

os.environ.setdefault(
    "DATABASE_URL",
    "sqlite:///./ci-test.db",
)

os.environ.setdefault(
    "SECRET_KEY",
    "ci-only-secret-key-not-for-production",
)

os.environ.setdefault("ALGORITHM", "HS256")
os.environ.setdefault("ACCESS_TOKEN_EXPIRE_MINUTES", "30")
os.environ.setdefault("REFRESH_TOKEN_EXPIRE_DAYS", "7")
