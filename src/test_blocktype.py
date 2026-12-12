import unittest
from blocktype import *

class TestTextNode(unittest.TestCase):
    def test_paragraph_block_type(self):
        block = "this is a paragraph"
        type = block_to_blocktype(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_heading_block_type(self):
        block = "# This is a heading"
        type = block_to_blocktype(block)
        self.assertEqual(type, BlockType.HEADING)

    def test_code_block_type(self):
        block = "```python\nprint('Hello World')\n```"
        type = block_to_blocktype(block)
        self.assertEqual(type, BlockType.CODE)

    def test_quote_block_type(self):
        block = "> This is a quote\n>that continues here"
        type = block_to_blocktype(block)
        self.assertEqual(type, BlockType.QUOTE)

    def test_unordered_list_block_type(self):
        block = "- First item\n- Second item\n- Third item"
        type = block_to_blocktype(block)
        self.assertEqual(type, BlockType.LIST_U)

    def test_ordered_list_block_type(self):
        block = "1. First item\n2. Second item\n3. Third item"
        type = block_to_blocktype(block)
        self.assertEqual(type, BlockType.LIST_O)

    def test_heading_levels(self):
        for i in range(1, 7):
            block = f"{'#' * i} Heading level {i}"
            type = block_to_blocktype(block)
            self.assertEqual(type, BlockType.HEADING)

    def test_code_block_multiline(self):
        block = "```\nline 1\nline 2\nline 3\n```"
        type = block_to_blocktype(block)
        self.assertEqual(type, BlockType.CODE)
