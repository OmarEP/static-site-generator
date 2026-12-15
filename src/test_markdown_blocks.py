import unittest

from markdown_blocks import markdown_to_blocks
from blocktype import BlockType, block_to_block_type


class TestMarkdownToHTML(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_newlines(self):
        md = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_heading_block(self):
        block = "# This is a heading"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.HEADING
        )

    def test_heading_block2(self):
        block = "#### This is a heading"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.HEADING
        )
    
    def test_heading_block3(self):
        block = "This is not a heading"
        self.assertNotEqual(
            block_to_block_type(block),
            BlockType.HEADING
        )
    
    def test_code_block(self):
        block = '''```\nThis is some random code \n```'''
        self.assertEqual(
            block_to_block_type(block),
            BlockType.CODE
        )
    
    def test_code_block2(self):
        block = '''```\n
            def main():
                return 0\n```'''
        self.assertEqual(
            block_to_block_type(block),
            BlockType.CODE
        )
    
    def test_code_block3(self):
        block = "##### Heading"
        self.assertNotEqual(
            block_to_block_type(block),
            BlockType.CODE
        )
    
    def test_quote_block(self):
        block = "> top\n> kek\n> mate"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.QUOTE
        )
    
    def test_unordered_list_block(self):
        block = "- top\n- kek\n- mate"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.UNORDERED_LIST
        )
    
    def test_ordered_list_block(self):
        block = "1. top\n2. kek\n3. mate"
        self.assertEqual(
            block_to_block_type(block),
            BlockType.ORDERED_LIST
        )
    
    def test_block_to_block_types(self):
        block = "# heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "```\ncode\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)
        block = "> quote\n> more quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)
        block = "- list\n- items"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)
        block = "1. list\n2. items"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)
        block = "paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

if __name__ == "__main__":
    unittest.main()
