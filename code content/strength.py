import math
import re

SPECIALS = "!@#$%^&*()-_=+[]{};:,.<>?/"

def entropy(password: str) -> float:
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(rf"[{re.escape(SPECIALS)}]", password):
        pool += len(SPECIALS)

    if pool == 0:
        return 0

    return round(len(password) * math.log2(pool), 2)


def has_patterns(pw: str) -> bool:
    return bool(
        re.search(r"(.)\1{2,}", pw) or
        re.search(r"123|abc|qwerty|password", pw.lower())
    )


def analyze(password: str, words: list[str]) -> dict:
    e = entropy(password)
    issues = []

    if len(password) < 8:
        issues.append("Too short (< 8 characters)")
    if not re.search(r"[A-Z]", password):
        issues.append("No uppercase letters")
    if not re.search(r"[a-z]", password):
        issues.append("No lowercase letters")
    if not re.search(r"[0-9]", password):
        issues.append("No digits")
    if not re.search(rf"[{re.escape(SPECIALS)}]", password):
        issues.append("No special characters")
    if has_patterns(password):
        issues.append("Contains common pattern / repeated chars")

    for w in words:
        if w and w in password.lower():
            issues.append(f"Contains dictionary word: '{w}'")
            break

    if e >= 80:
        label = "Very Strong"
        score = 10
    elif e >= 60:
        label = "Strong"
        score = 8
    elif e >= 40:
        label = "Medium"
        score = 6
    else:
        label = "Weak"
        score = 3

    return {
        "entropy": e,
        "score": score,
        "label": label,
        "issues": issues,
        "feedback": "Good password!" if not issues else " | ".join(issues)
    }
