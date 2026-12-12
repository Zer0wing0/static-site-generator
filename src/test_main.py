import unittest
from textnode import *
from main import *

class TestMainFunctions(unittest.TestCase):
    # TextNode spliting tests (Style)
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

    # TextNode spliting tests (image/link)
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )

    def test_split_images_and_links(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) "
            "and a [link to boot dev](https://www.boot.dev) "
            "and another ![second image](https://i.imgur.com/3elNhQu.png) "
            "and [a link to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])
        new_nodes = split_nodes_link(new_nodes)

        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("a link to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )

    def test_split_images_no_images(self):
        node = TextNode("Just regular text.", TextType.TEXT)
        self.assertEqual(split_nodes_image([node]), [node])

    def test_split_images_at_start(self):
        node = TextNode("![cat](cat.png) Hello!", TextType.TEXT)

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" Hello!", TextType.TEXT),
            ],
        )

    def test_split_images_at_end(self):
        node = TextNode("Hello! ![cat](cat.png)", TextType.TEXT)

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("Hello! ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "cat.png"),
            ],
        )

    def test_split_consecutive_images(self):
        node = TextNode(
            "![cat](cat.png)![dog](dog.png)",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode("dog", TextType.IMAGE, "dog.png"),
            ],
        )

    def test_split_duplicate_images(self):
        node = TextNode(
            "![cat](cat.png) and ![cat](cat.png)",
            TextType.TEXT,
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("cat", TextType.IMAGE, "cat.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("cat", TextType.IMAGE, "cat.png"),
            ],
        )

    def test_split_preserves_existing_image_nodes(self):
        node = TextNode("cat", TextType.IMAGE, "cat.png")
        self.assertEqual(split_nodes_link([node]), [node])

    def test_split_images_empty_input(self):
        with self.assertRaises(ValueError):
            split_nodes_image([])

    # Image/Link extraction tests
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

    # Text to TextNodes tests
    def test_text_to_textnode_1(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        self.assertEqual(nodes, [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ])

    def test_text_to_textnode_2(self):
        text = "This is [link](https://boot.dev) with an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a `code block` and an _italic_ word and a **text**"
        nodes = text_to_textnodes(text)
        self.assertEqual(nodes, [
            TextNode("This is ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
            TextNode(" with an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
        ])

    def test_text_to_textnode_empty(self):
        text = ""
        with self.assertRaises(ValueError):
            text_to_textnodes(text)

    def test_text_to_textnode_wrong_link_syntax(self):
        text = "This is link](https://boot.dev) with a `code block`"
        nodes = text_to_textnodes(text)
        self.assertEqual(nodes, [
            TextNode("This is link](https://boot.dev) with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
        ])

    # Split blocks tests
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

    def test_markdown_to_blocks_empty(self):
        md = ""
        with self.assertRaises(ValueError):
            markdown_to_blocks(md)
