import re

from app.services.hashing import generate_hash


def parse_markdown(filepath):

    with open(filepath, "r", encoding="utf-8") as file:
        lines = file.readlines()

    nodes = []

    stack = []

    current = None

    for line in lines:

        if line.startswith("#"):

            if current:

                current["body"] = current["body"].strip()

                current["hash"] = generate_hash(current["body"])

                while stack and stack[-1]["level"] >= current["level"]:
                    stack.pop()

                current["parent"] = (
                    stack[-1]["heading"] if stack else None
                )

                nodes.append(current)

                stack.append(current)

            level = len(re.match(r"^#+", line).group())

            heading = line.replace("#", "").strip()

            current = {
                "heading": heading,
                "level": level,
                "body": ""
            }

        else:

            if current:
                current["body"] += line

    if current:

        current["body"] = current["body"].strip()

        current["hash"] = generate_hash(current["body"])

        while stack and stack[-1]["level"] >= current["level"]:
            stack.pop()

        current["parent"] = (
            stack[-1]["heading"] if stack else None
        )

        nodes.append(current)

    return nodes