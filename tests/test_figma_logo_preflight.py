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


def flat_svg(body, width=b"50", height=b"25", viewbox=b"0 0 10 5"):
    return b'<svg width="' + width + b'" height="' + height + b'" viewBox="' + viewbox + b'">' + body + b'</svg>'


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

    def test_flat_fills_allow_path_groups_and_intentional_gradients(self):
        gradient = b'<defs><linearGradient id="g"><stop offset="1" stop-color="#abc"/></linearGradient></defs>'
        artwork = flat_svg(gradient + b'<g stroke="none"><path d="M0 0L5 5L0 5Z" fill="url(#g)"/></g>')
        self.assertEqual(preflight.check_svg(artwork, flat=True), (50, 25, 0, 0, 10, 5))

    def test_flat_rejects_unexpanded_art_and_live_paint(self):
        examples = [
            b'<rect x="0" y="0" width="5" height="5" rx="1"/>',
            b'<g stroke="#123456">' + VECTOR + b'</g>',
            b'<g style="fill:red;stroke:blue">' + VECTOR + b'</g>',
            b'<g clip-path="url(#m)">' + VECTOR + b'</g>',
            b'<g mask="url(#m)">' + VECTOR + b'</g>',
            b'<defs><clipPath id="m">' + VECTOR + b'</clipPath></defs>' + VECTOR,
            b'<defs><mask id="m">' + VECTOR + b'</mask></defs>' + VECTOR,
            b'<path fill="#abc"/>',
        ]
        for content in examples:
            with self.subTest(content=content), self.assertRaises(ValueError):
                preflight.check_svg(flat_svg(content), flat=True)

    def test_flat_checks_intrinsic_size_and_viewbox_against_base(self):
        base = preflight.check_svg(flat_svg(VECTOR), flat=True)
        self.assertEqual(preflight.check_svg(flat_svg(VECTOR, b"50px"), flat=True, match_size=base), base)
        for candidate in [
            flat_svg(VECTOR, b"100", b"50"),
            flat_svg(VECTOR, viewbox=b"1 0 10 5"),
            flat_svg(VECTOR, b"50", b"50"),
            flat_svg(VECTOR, b"100%"),
            svg(VECTOR),
        ]:
            with self.subTest(candidate=candidate), self.assertRaises(ValueError):
                preflight.check_svg(candidate, flat=True, match_size=base)


if __name__ == "__main__":
    unittest.main()
