import re
from textnode import *
from htmlnode import *
from blocktype import *
from text_splitter import *

def main ():
    text1 = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
    text2 = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
    text3 = """
>quotes line 1.
> quotes line 2?
> quotes line3!
"""

    blocks = markdown_to_blocks(text3)
    for block in blocks:
        block_to_blocktype(block)


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    block_nodes = []

    for block in blocks:
        block_type = block_to_blocktype(block)
        match block_type:
            case BlockType.QUOTE:
                block_node = ParentNode("blockquote", text_to_children(strip_markdown_block(block, block_type)))
            case BlockType.LIST_U:
                block_node = ParentNode("ul", text_to_children(strip_markdown_block(block, block_type)))
            case BlockType.LIST_O:
                block_node = ParentNode("ol", text_to_children(strip_markdown_block(block, block_type)))
            case BlockType.CODE:
                block_node = ParentNode("pre", code_text_to_childeren(strip_markdown_block(block, block_type)))
            case BlockType.HEADING:
                match = re.match(r"^#+", block)
                heading = len(match.group()) if match else 0
                block_node = ParentNode(f"h{heading}", text_to_children(strip_markdown_block(block, block_type)))
            case BlockType.PARAGRAPH:
                block_node = ParentNode("p", text_to_children(strip_markdown_block(block, block_type)))

        block_nodes.append(block_node)
    return ParentNode("div", block_nodes)


def text_to_children(text: str) -> list[HTMLNode]:
    htmlnodes = []
    text_nodes = text_to_textnodes(text)

    for node in text_nodes:
        htmlnodes.append(text_node_to_html_node(node))

    return htmlnodes


def code_text_to_childeren(block: str) -> list[HTMLNode]:
    node =  TextNode(block, TextType.TEXT)
    return [text_node_to_html_node(node)]


def strip_markdown_block(block: str, block_type: BlockType) -> str:
    match block_type:
        case BlockType.QUOTE:
            block = re.sub(r"(> ?)", "", block)
        case BlockType.LIST_U:
            block = re.sub(r"(- )", "", block)
            block = "<li>" + "</li><li>".join(block.splitlines()) + "</li>"
        case BlockType.LIST_O:
            block = re.sub(r"(\d+\. )", "", block)
            block = "<li>" + "</li><li>".join(block.splitlines()) + "</li>"
        case BlockType.CODE:
            block = block[3:-3]
            block = "<code>" + block.removeprefix("\n") + "</code>"
        case BlockType.HEADING:
            block = re.sub(r"^#{1,6} ", "", block)
        case BlockType.PARAGRAPH:
            block = re.sub(r"\n", " ", block)
    return block

# ???
def markdown_to_blocks(markdown: str) -> list[str]:
    if not markdown:
        raise ValueError("input missing!")
    
    blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in blocks:
        if not block:
            continue       
        block = block.strip()
        filtered_blocks.append(block)
    return filtered_blocks


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


if __name__ == "__main__":
    main()