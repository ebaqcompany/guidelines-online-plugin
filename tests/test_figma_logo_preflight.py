import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/figma-to-guidelines/scripts/check_svg.py"
spec = importlib.util.spec_from_file_location("check_svg", SCRIPT)
preflight = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preflight)

VECTOR = b'<path d="M0 0L5 5L0 5Z" fill="#123456"/>'


def svg(body):
    return b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5 5">' + body + b'</svg>'


class PreflightTest(unittest.TestCase):
    def test_vector_artwork(self):
        preflight.check_svg(svg(VECTOR))
        preflight.check_svg(svg(b'<defs><mask id="m">' + VECTOR + b'</mask></defs><g mask="url(#m)">' + VECTOR + b'</g>'))
        preflight.check_svg(svg(b'<defs><g id="p">' + VECTOR + b'</g></defs><use href="#p"/>'))

    def test_refuses_raster_even_with_vector_shape(self):
        for content in [b"\x89PNG\r\n", b"\xff\xd8\xff", svg(VECTOR + b'<image href="data:image/png;base64,eA=="/>'), svg(VECTOR + b'<feImage href="#asset"/>')]:
            with self.subTest(content=content), self.assertRaises(ValueError):
                preflight.check_svg(content)

    def test_refuses_live_text_non_artwork_and_external_assets(self):
        examples = [
            svg(VECTOR + b'<text>Logo</text>'),
            svg(VECTOR + b'<foreignObject/>'),
            svg(b'<defs>' + VECTOR + b'</defs>'),
            svg(VECTOR + b'<use href="other.svg#p"/>'),
            svg(b'<path d="M0 0L5 5" fill="url(https://example.invalid/paint.svg)"/>'),
            b'<svg><defs></svg>',
        ]
        for content in examples:
            with self.subTest(content=content), self.assertRaises(ValueError):
                preflight.check_svg(content)


if __name__ == "__main__":
    unittest.main()
