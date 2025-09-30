import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_eq_one(self):
        node = HTMLNode(tag="a", value="Boot.dev", props=None)
        self.assertEqual(node.props_to_html(), "")

    def test_props_multiple(self):
        node = HTMLNode(tag="a", value="Boot.dev", props={"href":"https://www.boot.dev", "target":"_blank"})
        self.assertEqual(node.props_to_html(), ' href="https://www.boot.dev" target="_blank"')

    def test_repr_contains_fields(self):
        node = HTMLNode(tag="p", value="hi", props={"class": "intro"})
        r = repr(node)
        self.assertIn("tag=", r)
        self.assertIn("value=", r)
        self.assertIn("props=", r)

if __name__ == "__main__":
    unittest.main()
