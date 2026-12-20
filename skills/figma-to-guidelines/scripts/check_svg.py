"""Preflight a Figma SVG logo, without rewriting or rendering the source file."""

import argparse
from math import isclose, isfinite
from pathlib import Path
import re
import xml.etree.ElementTree as ET

SHAPES = frozenset({"path", "rect", "circle", "ellipse", "polygon", "polyline", "line"})
DEFINITION_ONLY = frozenset({"defs", "symbol", "mask", "clippath", "pattern", "filter"})
NOT_VECTOR_ARTWORK = frozenset({"image", "feimage", "foreignobject", "text", "textpath", "tspan"})
FLAT_ELEMENTS = frozenset({
    "svg", "g", "path", "defs", "lineargradient", "radialgradient", "stop", "title", "desc", "metadata",
})
FLAT_PAINT_PROPERTIES = frozenset({"stroke", "mask", "clip-path"})
PIXEL_LENGTH = re.compile(r"([+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:e[+-]?[0-9]+)?)(?:px)?", re.I)
XML_DECLARATIONS = re.compile(rb"<!\s*(?:doctype|entity)\b", re.IGNORECASE)
CSS_URL = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE | re.DOTALL)


def local_name(tag):
    return tag.rsplit("}", 1)[-1].lower()


def svg_dimensions(root):
    """Return intrinsic dimensions and viewBox; reject relative or missing sizes."""
    def length(value):
        match = PIXEL_LENGTH.fullmatch(value.strip())
        return float(match[1]) if match else 0

    wh = tuple(length(root.get(axis, "")) for axis in ("width", "height"))
    try:
        vb = tuple(float(v) for v in re.split(r"[\s,]+", root.get("viewBox", "").strip()))
    except ValueError:
        vb = ()
    if len(vb) != 4 or not all(isfinite(v) for v in (*wh, *vb)) or min(*wh, *vb[2:]) <= 0:
        raise ValueError("Flat exports require positive intrinsic width, height, and viewBox dimensions.")
    if not isclose(wh[0] / wh[1], vb[2] / vb[3], rel_tol=0.001):
        raise ValueError("The intrinsic and viewBox aspect ratios differ. Do not stretch the mark.")
    return (*wh, *vb)


def check_svg(raw, *, flat=False, match_size=None):
    """Check self-contained vectors and, optionally, flattened fills and variant sizing."""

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
        if flat and name not in FLAT_ELEMENTS:
            raise ValueError(f"The SVG contains <{name}>. Flatten the export to grouped filled paths.")
        for attr, value in node.attrib.items():
            key = local_name(attr)
            if flat and key in FLAT_PAINT_PROPERTIES and value.strip().lower() != "none":
                raise ValueError(f"The SVG uses live {key}. Resolve it to filled paths on the export copy.")
            if flat and key == "style":
                for declaration in value.lower().split(";"):
                    prop, sep, paint = declaration.partition(":")
                    if sep and prop.strip() in FLAT_PAINT_PROPERTIES and paint.strip() != "none":
                        raise ValueError(f"The SVG uses live {prop.strip()}. Resolve it to filled paths on the export copy.")
            if key in {"href", "src"} and not value.strip().startswith("#"):
                raise ValueError("The SVG references an outside asset. Export self-contained artwork.")
        values = [*node.attrib.values()]
        if name == "style":
            values.append(node.text or "")
        if any(not match[1].strip().startswith("#") for v in values for match in CSS_URL.findall(v)):
            raise ValueError("The SVG references an outside asset. Export self-contained artwork.")
        definition = definition or name in DEFINITION_ONLY
        draws = not definition and (
            name == "path" and bool(node.get("d", "").strip()) if flat else name in SHAPES | {"use"}
        )
        for child in node:
            draws = inspect(child, definition) or draws
        return draws

    if not inspect(root) or not any(local_name(n.tag) in SHAPES for n in root.iter()):
        raise ValueError("No standalone vector artwork was found. Verify the Figma selection.")
    if flat or match_size is not None:
        size = svg_dimensions(root)
        if match_size is not None and not all(isclose(a, b, abs_tol=1e-6) for a, b in zip(size, match_size)):
            raise ValueError("The intrinsic dimensions or viewBox differ from the approved base lockup.")
        return size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    parser.add_argument("--flat", action="store_true", help="Require grouped filled paths and explicit SVG dimensions.")
    parser.add_argument("--match-size", type=Path, help="Match width, height and viewBox of this flat base SVG.")
    args = parser.parse_args()
    try:
        base = check_svg(args.match_size.read_bytes(), flat=True) if args.match_size else None
        check_svg(args.svg.read_bytes(), flat=args.flat or base is not None, match_size=base)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Not ready to import: {error}\n")
    print("Vector SVG preflight passed. Compare its rendered appearance with Figma before upload.")


if __name__ == "__main__":
    main()
