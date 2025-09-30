import unittest

from text_to_textnodes import text_to_textnodes

class TestTextToTextNode(unittest.TestCase):
    def test_eq_one(self):
        node1 = text_to_textnodes("This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)")
        node2 = text_to_textnodes("")
        self.assertNotEqual(node1, node2)

if __name__ == "__main__":
    unittest.main()
