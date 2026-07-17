from app.services.parser import parse_markdown


def test_parser():
    nodes = parse_markdown("data/ct200_manual.md")
    assert len(nodes) > 0