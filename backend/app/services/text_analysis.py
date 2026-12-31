import re


WARNING_PATTERNS = {
    "Urgent payment pressure": [
        r"act immediately",
        r"limited time offer",
        r"pay immediately",
        r"urgent payment"
    ],

    "Guaranteed financial returns": [
        r"guaranteed returns",
        r"risk.free investment",
        r"100% profit",
        r"double your money"
    ],

    "Sensitive information requests": [
        r"share your otp",
        r"send your password",
        r"share your pin",
        r"provide your banking details"
    ],

    "Unusual payment requests": [
        r"pay registration fee",
        r"pay processing fee",
        r"transfer money to personal account"
    ]
}


def detect_warning_signs(text: str) -> list[str]:
    """
    Identify common financial scam warning signs.

    This is a basic keyword-based screening system.
    It does not verify whether a claim is true or false.
    """

    if not isinstance(text, str) or not text.strip():
        return []

    normalized_text = text.lower()

    detected_signs = []

    for category, patterns in WARNING_PATTERNS.items():

        for pattern in patterns:

            if re.search(pattern, normalized_text):

                detected_signs.append(category)
                break

    return detected_signs
