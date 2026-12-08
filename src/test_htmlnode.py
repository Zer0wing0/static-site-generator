import unittest
from htmlnode import *

class TestHTMLNode(unittest.TestCase):
    def test_node(self):
        node = HTMLNode(tag="The Tag", value="The value", props={"href": "https://www.google.com", "target": "_blank"})
        self.assertIsNotNone(node, HTMLNode)

    def test_empty_node(self):
        node = HTMLNode()

        self.assertIsNone(node.tag)
        self.assertIsNone(node.value)
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_props_to_html(self):
        node = HTMLNode(tag="The Tag", value="The value", props={"href": "https://www.google.com", "target": "_blank"})
        props = node.props_to_html()
        self.assertEqual(' href="https://www.google.com" target="_blank"', props)

class TestLeafNodes(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_b(self):
            node = LeafNode("b", "Hello, world!")
            self.assertEqual(node.to_html(), "<b>Hello, world!</b>")

    def test_leaf_to_html_h2(self):
                node = LeafNode("h2", "Hello, world!")
                self.assertEqual(node.to_html(), "<h2>Hello, world!</h2>")