import unittest

from blocktype import BlockType, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
    def test_heading_1(self):
        self.assertEqual(block_to_block_type("# Heading 1"), BlockType.HEADING_1)

    def test_heading_2(self):
        self.assertEqual(block_to_block_type("## Heading 2"), BlockType.HEADING_2)

    def test_heading_3(self):
        self.assertEqual(block_to_block_type("### Heading 3"), BlockType.HEADING_3)

    def test_heading_4(self):
        self.assertEqual(block_to_block_type("#### Heading 4"), BlockType.HEADING_4)

    def test_heading_5(self):
        self.assertEqual(block_to_block_type("##### Heading 5"), BlockType.HEADING_5)

    def test_heading_6(self):
        self.assertEqual(block_to_block_type("###### Heading 6"), BlockType.HEADING_6)

    def test_quote_block(self):
        self.assertEqual(block_to_block_type("> Quote block"), BlockType.QUOTE_BLOCK)

    def test_unordered_list(self):
        self.assertEqual(
            block_to_block_type("- Unordered list item"), BlockType.UNORDERED_LIST
        )
        self.assertEqual(
            block_to_block_type("* Unordered list item"), BlockType.UNORDERED_LIST
        )
        self.assertEqual(
            block_to_block_type("+ Unordered list item"), BlockType.UNORDERED_LIST
        )

    def test_ordered_list(self):
        self.assertEqual(
            block_to_block_type("1. Ordered list item"), BlockType.ORDERED_LIST
        )
        self.assertEqual(
            block_to_block_type("2. Ordered list item"), BlockType.ORDERED_LIST
        )

    def test_normal(self):
        self.assertEqual(block_to_block_type("Normal text block"), BlockType.NORMAL)
