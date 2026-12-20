"""Preflight a Figma SVG logo, without rewriting or rendering the source file."""

import argparse
from pathlib import Path
import re
import xml.etree.ElementTree as ET

SHAPES = frozenset({"path", "rect", "circle", "ellipse", "polygon", "polyline", "line"})
DEFINITION_ONLY = frozenset({"defs", "symbol", "mask", "clippath", "pattern", "filter"})
NOT_VECTOR_ARTWORK = frozenset({"image", "feimage", "foreignobject", "text", "textpath", "tspan"})
XML_DECLARATIONS = re.compile(rb"<!\s*(?:doctype|entity)\b", re.IGNORECASE)
CSS_URL = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE | re.DOTALL)


def local_name(tag):
    return tag.rsplit("}", 1)[-1].lower()


def check_svg(raw):
    """Raise ValueError unless the source passes vector and self-containment checks."""
    try:
        xml = raw.decode("utf-8-sig")
    except UnicodeError as error:
        raise ValueError("Export the logo as a UTF-8 SVG.") from error
    if XML_DECLARATIONS.search(raw):
        raise ValueError("Export a standalone SVG without DTDs or entity declarations.")

    try:
        root = ET.fromstring(xml)
    except (ET.ParseError, ValueError) as error:
        raise ValueError("This is not SVG XML. Re-export the actual logo layer as SVG.") from error
    if root.tag not in {"svg", "{http://www.w3.org/2000/svg}svg"}:
        raise ValueError("The file does not have an SVG root.")

    def inspect(node, definition=False):
        name = local_name(node.tag)
        if name in NOT_VECTOR_ARTWORK:
            if name in {"text", "textpath", "tspan"}:
                raise ValueError("Export the wordmark with text converted to outlines.")
            raise ValueError(f"The SVG contains <{name}> artwork. Use pure vector layers.")
        for attr, value in node.attrib.items():
            if local_name(attr) in {"href", "src"} and not value.strip().startswith("#"):
                raise ValueError("The SVG references an outside asset. Export self-contained artwork.")
        values = [*node.attrib.values()]
        if name == "style":
            values.append(node.text or "")
        if any(not match[1].strip().startswith("#") for v in values for match in CSS_URL.findall(v)):
            raise ValueError("The SVG references an outside asset. Export self-contained artwork.")
        definition = definition or name in DEFINITION_ONLY
        draws = not definition and name in SHAPES | {"use"}
        for child in node:
            draws = inspect(child, definition) or draws
        return draws

    if not inspect(root) or not any(local_name(n.tag) in SHAPES for n in root.iter()):
        raise ValueError("No standalone vector artwork was found. Verify the Figma selection.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    args = parser.parse_args()
    try:
        check_svg(args.svg.read_bytes())
    except (OSError, ValueError) as error:
        parser.exit(1, f"Not ready to import: {error}\n")
    print("Vector SVG preflight passed. Compare its rendered appearance with Figma before upload.")


if __name__ == "__main__":
    main()
