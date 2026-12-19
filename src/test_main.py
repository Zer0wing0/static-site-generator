import unittest
from textnode import *
from main import *

class TestMainFunctions(unittest.TestCase):
    maxDiff = None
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

    # Markdown to HTML tests
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text</p></div>",
        )

    def test_heading1(self):
        md = "# This is **bolded** header!"

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>This is <b>bolded</b> header!</h1></div>",
        )

    def test_heading6(self):
        md = "###### This is **bolded** header!"

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h6>This is <b>bolded</b> header!</h6></div>",
        )

    def test_quote_nospace(self):
        md = """
>This is **bolded** quote!
>With a _italic_ section on line 2!
"""
        expected_html = (
            "<div><blockquote>This is <b>bolded</b> quote!\n"
            "With a <i>italic</i> section on line 2!</blockquote></div>"
        )

        node = markdown_to_html_node(md)
        html = node.to_html()
        #print("\n# ACTUAL:", repr(html))
        #print("\n# EXPECTED:", repr(expected_html))
        self.assertEqual(html, expected_html)

    def test_quote_space(self):
        md = "> This is **bolded** quote!"

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is <b>bolded</b> quote!</blockquote></div>",
        )

    def test_unordered_list(self):
        markdown = """
- Apple
- Banana
- Orange
"""
        html = markdown_to_html_node(markdown).to_html()

        self.assertEqual(
            html,
            "<div><ul><li>Apple</li><li>Banana</li><li>Orange</li></ul></div>",
        )

    def test_ordered_list(self):
        markdown = """
1. Apple
2. Banana
3. Orange
"""
        html = markdown_to_html_node(markdown).to_html()

        self.assertEqual(
            html,
            "<div><ol><li>Apple</li><li>Banana</li><li>Orange</li></ol></div>",
        )

    def test_code_block(self):
        markdown = """```
print("Hello, world!")
print("This is a code block.")
```"""

        html = markdown_to_html_node(markdown).to_html()

        self.assertEqual(
            html,
            '<div><pre><code>print("Hello, world!")\nprint("This is a code block.")\n</code></pre></div>',
        )

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_mixed_block_types(self):
        markdown = """# My Favorite Things

Here are some things I enjoy.

- Apples
- Bananas
- Oranges

## Steps to Make a Fruit Salad

1. Wash the fruit.
2. Cut it into pieces.
3. Mix everything together.

```
fruit = ["apple", "banana", "orange"]
print(", ".join(fruit))
```
"""

        expected = (
            "<div>"
            "<h1>My Favorite Things</h1>"
            "<p>Here are some things I enjoy.</p>"
            "<ul><li>Apples</li><li>Bananas</li><li>Oranges</li></ul>"
            "<h2>Steps to Make a Fruit Salad</h2>"
            "<ol><li>Wash the fruit.</li><li>Cut it into pieces.</li>"
            "<li>Mix everything together.</li></ol>"
            "<pre><code>fruit = [\"apple\", \"banana\", \"orange\"]\n"
            "print(\", \".join(fruit))\n"
            "</code></pre>"
            "</div>"
        )
        
        actual = markdown_to_html_node(markdown).to_html()
        self.assertEqual(expected, actual)