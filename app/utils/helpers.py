def clean_text(text: str) -> str:

    text = text.replace("\n", " ")

    text = text.replace("\t", " ")

    return text.strip()