
import os
import secrets
import hmac

CAPABILITY_FILE = "capability.key"


def load_or_create_capability():

    # Use environment variable on cloud deployment
    env_code = os.environ.get("CAPABILITY_CODE", "").strip()

    if env_code:
        return env_code

    # Use local key file during development
    if os.path.exists(CAPABILITY_FILE):
        with open(CAPABILITY_FILE, "r") as file:
            return file.read().strip()

    code = secrets.token_urlsafe(32)

    with open(CAPABILITY_FILE, "w") as file:
        file.write(code)

    return code


CAPABILITY_CODE = load_or_create_capability()


def verify_capability(user_code):

    if not user_code:
        return False

    return hmac.compare_digest(
        CAPABILITY_CODE,
        user_code
    )
