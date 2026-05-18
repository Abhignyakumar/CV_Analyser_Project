import re


def extract_experience(text: str) -> int:
    """
    Extracts years of experience from resume text.
    """

    patterns = [
        r'(\d+)\+?\s+years',
        r'(\d+)\+?\s+yrs',
        r'Experience\s*:\s*(\d+)'
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return int(match.group(1))

    return 0