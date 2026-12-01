import re

# SQL Injection detection patterns
SQL_PATTERNS = [
    r"\bOR\b\s+\d+\s*=\s*\d+",
    r"\bAND\b\s+\d+\s*=\s*\d+",
    r"UNION\s+SELECT",
    r"DROP\s+TABLE",
    r"DELETE\s+FROM",
    r"INSERT\s+INTO",
    r"UPDATE\s+\w+\s+SET",
    r"SELECT\s+\*\s+FROM",
    r"'\s*OR\s*'",
    r"--",
    r";\s*DROP",
    r"EXEC(\s|\()",
    r"xp_cmdshell",
    r"SLEEP\s*\(",
    r"BENCHMARK\s*\("
]


def detect_sql_injection(user_input):

    if not user_input:
        return {
            "is_attack": False,
            "reason": "Empty input",
            "risk": "LOW"
        }

    for pattern in SQL_PATTERNS:

        if re.search(pattern, user_input, re.IGNORECASE):

            return {
                "is_attack": True,
                "reason": f"Suspicious SQL pattern detected: {pattern}",
                "risk": "HIGH"
            }

    return {
        "is_attack": False,
        "reason": "Input is safe",
        "risk": "LOW"
    }


def validate_input(user_input):

    if not isinstance(user_input, str):
        return False

    if len(user_input) > 500:
        return False

    return True