EXPLANATIONS = {
    "Urgent payment pressure": (
        "The message uses urgency to encourage quick financial "
        "decisions. Take time to verify the request independently."
    ),

    "Guaranteed financial returns": (
        "The message promises guaranteed financial gains. "
        "Investment returns involve uncertainty and require "
        "independent verification."
    ),

    "Sensitive information requests": (
        "The message requests sensitive information. Never share "
        "OTPs, passwords or banking PINs with unknown parties."
    ),

    "Unusual payment requests": (
        "The message mentions an unusual payment request. "
        "Verify the recipient and purpose through official channels."
    )
}


def explain_warning_signs(warning_signs: list[str]) -> list[dict]:
    """
    Explain each detected warning sign.

    Explanations describe potential concerns.
    They do not establish that fraud has occurred.
    """

    explanations = []

    for sign in warning_signs:

        explanation = EXPLANATIONS.get(
            sign,
            "This warning sign requires further investigation."
        )

        explanations.append({
            "warning_sign": sign,
            "explanation": explanation,
            "status": "Requires further verification"
        })

    return explanations
