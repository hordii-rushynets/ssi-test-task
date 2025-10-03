import random
import string


def random_string(prefix: str = "text", length: int = 8) -> str:
    body = "".join(random.choices(string.ascii_letters + string.digits, k=length))
    return f"{prefix}-{body}"


