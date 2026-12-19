from enum import Enum
from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "**Bold text**"
    ITALIC = "_Italic text_"
    CODE = "`Code text`"
    LINK = "[anchor text](url)"
    IMAGE = "![alt text](url)"

class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TextNode):
            return False
        
        return (
            self.text == other.text
            and self.text_type == other.text_type
            and self.url == other.url
        )

    def __repr__(self) -> str:
        return (f"TextNode({self.text}, {self.text_type.value}, {self.url})")

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match(text_node.text_type):
        case TextType.TEXT:
            leafnode = LeafNode(None, text_node.text)
        case TextType.BOLD:
            leafnode = LeafNode("b", text_node.text)
        case TextType.ITALIC:
            leafnode = LeafNode("i", text_node.text)
        case TextType.CODE:
            leafnode = LeafNode("code", text_node.text)
        case TextType.LINK:
            if text_node.url is None:
                raise ValueError("invalid URL")
            leafnode = LeafNode("a", text_node.text, {"href": text_node.url})
        case TextType.IMAGE:
            if text_node.url is None:
                raise ValueError("invalid URL")
            if text_node.text:
                leafnode = LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
            else:
                leafnode = LeafNode("img", "", {"src": text_node.url})
        case _:
            raise TypeError("TextNode type not recognised!")
    return leafnode
