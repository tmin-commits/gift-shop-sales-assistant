from pathlib import Path


def retrieve_policy(question):
    q = question.lower()
    if "gift hamper" in q:
        filename = "hamper.txt"
    elif "photo magazine" in q or "printed album" in q:
        filename = "magazine.txt"
    else:
        return None

    path = Path(__file__).parent / "policies" / filename
    return filename, path.read_text(encoding="utf-8")