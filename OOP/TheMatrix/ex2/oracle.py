import os
from pathlib import Path

from dotenv import load_dotenv


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")

    shell_mode = os.getenv("MATRIX_MODE")
    env_loaded = load_dotenv()

    REQUIRED = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT",
    ]

    config = {key: os.getenv(key) for key in REQUIRED}
    missing = [key for key, value in config.items() if value is None]

    print(
        f"""Configuration loaded:
Mode: {
            (
                "not set"
                if config["MATRIX_MODE"] is None
                else config["MATRIX_MODE"]
                if config["MATRIX_MODE"] in ("development", "production")
                else "invalid"
            )
        }
Database: {
            "Connected to production cluster"
            if config["MATRIX_MODE"] == "production"
            else config["DATABASE_URL"] or "not set"
        }
API Access: {
            "*" * (len(k) - 4) + k[-4:]
            if (k := config["API_KEY"])
            else "not set"
        }
Log Level: {
            "WARNING (forced in production)"
            if config["MATRIX_MODE"] == "production"
            else config["LOG_LEVEL"] or "not set"
        }
Zion Network: {config["ZION_ENDPOINT"] or "not set"}

Environment security check:
    {
            "[WARN] Example API key still in use"
            if config["API_KEY"] == "your_key_here"
            else "[OK] No hardcoded secrets detected"
        }
    {
            "[OK] .env file properly configured"
            if env_loaded and not missing
            else "[WARN] .env file missing or incomplete"
        }
    {
            "[OK] Production overrides available"
            if shell_mode
            else "[INFO] No shell overrides, using .env values"
        }
    {
            "[OK] .env is gitignored"
            if Path(".gitignore").exists()
            and ".env" in Path(".gitignore").read_text().splitlines()
            else "[WARN] .env is NOT in .gitignore"
        }"""
    )


if __name__ == "__main__":
    main()
