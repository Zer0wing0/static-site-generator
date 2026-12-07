import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_node(self):
        node = HTMLNode(tag="The Tag", value="The value", props={"href": "https://www.google.com", "target": "_blank"})
        self.assertIsNotNone(node, HTMLNode)

    def test_empty_node(self):
        node = HTMLNode()
        self.assertIsNone

    def test_props_to_html(self):
        node = HTMLNode(tag="The Tag", value="The value", props={"href": "https://www.google.com", "target": "_blank"})
        props = node.props_to_html()
        self.assertEqual(' href="https://www.google.com" target="_blank"', props)
        