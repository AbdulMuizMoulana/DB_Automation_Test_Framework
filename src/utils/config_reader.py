import os
from dotenv import load_dotenv

# Load env from configuration/.env
load_dotenv("configurations/.env")



def load_config():
    """
    Loads DB config from configuration/.env file.
    Returns a dict used by DBClient.
    """
    db_config = {
        "host": os.getenv("DB_HOST"),
        "port": int(os.getenv("DB_PORT", 5432)),
        "database": os.getenv("DB_NAME"),   # ✅ use "database" key consistently
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
    }

    # Optional: Fail fast if anything missing
    missing = [k for k, v in db_config.items() if v in (None, "", "None")]
    if missing:
        raise ValueError(f"Missing DB config values in .env: {missing}")

    return db_config
