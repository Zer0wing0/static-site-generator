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
    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", "")
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_b(self):
        node = LeafNode("b", "Hello, world!")
        self.assertEqual(node.to_html(), "<b>Hello, world!</b>")

    def test_leaf_to_html_h2(self):
        node = LeafNode("h2", "Hello, world!")
        self.assertEqual(node.to_html(), "<h2>Hello, world!</h2>")

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_no_tag(self):
            parent_node = ParentNode("div", None)
            with self.assertRaises(ValueError):
                parent_node.to_html()

    def test_to_html_with_no_childeren(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError):
            parent_node.to_html()          

    def test_to_html_with_More_children(self):
        child_node_1 = LeafNode("span", "child1")
        child_node_2 = LeafNode("span", "child2")
        child_node_3 = LeafNode("span", "child3")
        child_node_4 = LeafNode("span", "child4")
        parent_node = ParentNode("div", [child_node_1, child_node_2, child_node_3, child_node_4])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child1</span><span>child2</span><span>child3</span><span>child4</span></div>"
        ) 

    def test_to_html_more_generations(self):
        grandchild_node_1 = LeafNode("b", "grandchild1")
        grandchild_node_2 = LeafNode("h2", "grandchild2")
        grandchild_node_3 = LeafNode("b", "grandchild3")
        child_node_1 = LeafNode("span", "child1")
        child_node_2 = ParentNode("span", [grandchild_node_1, grandchild_node_2])
        child_node_3 = LeafNode("span", "child3")
        child_node_4 = ParentNode("span", [grandchild_node_3])
        parent_node = ParentNode("div", [child_node_1, child_node_2, child_node_3, child_node_4])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child1</span><span><b>grandchild1</b><h2>grandchild2</h2></span><span>child3</span><span><b>grandchild3</b></span></div>"
        )