import re


def extract_title(markdown: str) -> str:
    title_match = re.search(r"^# (.+)$", markdown, re.MULTILINE)

    if not title_match:
        raise ValueError("No h1 header (a line starting with '# ') found in the markdown.")

    return title_match.group(1).strip()
