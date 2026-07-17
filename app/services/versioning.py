from app.services.parser import parse_markdown


def compare_documents(old_file, new_file):
    old_nodes = parse_markdown(old_file)
    new_nodes = parse_markdown(new_file)

    old_map = {node["heading"]: node for node in old_nodes}
    new_map = {node["heading"]: node for node in new_nodes}

    changes = []

    # New and modified
    for heading, node in new_map.items():

        if heading not in old_map:
            changes.append({
                "heading": heading,
                "status": "NEW"
            })

        elif node["hash"] != old_map[heading]["hash"]:
            changes.append({
                "heading": heading,
                "status": "MODIFIED",
                "old": old_map[heading]["body"],
                "new": node["body"]
            })

    # Deleted
    for heading in old_map:
        if heading not in new_map:
            changes.append({
                "heading": heading,
                "status": "DELETED"
            })

    return changes