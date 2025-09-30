import unittest

from blocktype import BlockType, block_to_block_type

class TestBlockType(unittest.TestCase):
    def test_eq_ome(self):
        block = block_to_block_type("text")
        self.assertEqual(block, BlockType.PARAGRAPH)
