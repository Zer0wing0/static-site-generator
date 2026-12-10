import unittest
from textnode import *
from main import *

class TestMainFunctions(unittest.TestCase):
    def test_split_nodes_delimiter_bold(self):
        node = TextNode("This is text with a **bold** word", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(split_nodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" word", TextType.TEXT),
            ])

    def test_split_nodes_delimiter_bold_first(self):
        node = TextNode("**bold** This is text with a bold word", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(split_nodes, [
                TextNode("bold", TextType.BOLD),
            TextNode(" This is text with a bold word", TextType.TEXT),
            ])

    def test_split_nodes_delimiter_italic(self):
        node = TextNode("This is text with a _italic_ word", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(split_nodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word", TextType.TEXT),
            ])

    def test_split_nodes_delimiter_italic_double(self):
        node = TextNode("This is text with 2 _italic_ _italic_ words", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(split_nodes, [
            TextNode("This is text with 2 ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" words", TextType.TEXT),
            ])

    def test_split_nodes_delimiter_code(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(split_nodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
            ])

    def test_split_nodes_delimiter_code_multiple(self):
        node = TextNode("This is text with a `code block` word, and another `code block` word. Fuck it, let's do 1 more `code block` word.", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(split_nodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word, and another ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word. Fuck it, let's do 1 more ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word.", TextType.TEXT),
            ])

    def test_split_nodes_delimiter_invalid_markdown(self):
        node = TextNode("This is text with a **bold word", TextType.TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_split_nodes_delimiter_empty(self):
        node = TextNode("", TextType.TEXT)
        split_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(split_nodes, [])
        """with self.assertRaises(Exception):
                    split_nodes_delimiter([node], "**", TextType.BOLD)"""

    def test_split_nodes_delimiter_multiple(self):
        nodes = [TextNode("This is text with a **bold word** and a ", TextType.TEXT), TextNode("code block", TextType.CODE), TextNode(" word.", TextType.TEXT),]
        split_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        self.assertEqual(split_nodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bold word", TextType.BOLD),
            TextNode(" and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word.", TextType.TEXT),
        ])

    def test_split_nodes_delimiter_multiple_passes(self):
        nodes = [TextNode("This is text with a **bold word** and a `code block` word.", TextType.TEXT)]
        split_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        split_nodes = split_nodes_delimiter(split_nodes, "`", TextType.CODE)
        self.assertEqual(split_nodes, [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bold word", TextType.BOLD),
            TextNode(" and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word.", TextType.TEXT),
        ])

    # Image/Link tests
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev")], matches)

    def test_extract_markdown_images_with_links(self):
        matches = extract_markdown_images(
                    "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and a [to youtube](https://www.youtube.com/@bootdotdev)"
                )
        self.assertListEqual([("rick roll", "https://i.imgur.com/aKaOqIh.gif")], matches)

    def test_extract_markdown_links_with_images(self):
        matches = extract_markdown_links(
                    "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and a [to youtube](https://www.youtube.com/@bootdotdev)"
                )
        self.assertListEqual([("to youtube", "https://www.youtube.com/@bootdotdev")], matches)