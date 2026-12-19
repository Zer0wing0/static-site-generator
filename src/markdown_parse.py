import re
from textnode import *
from htmlnode import *
from blocktype import *
from text_splitter import *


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


def text_to_children(text: str) -> list[HTMLNode]:
    htmlnodes = []
    text_nodes = text_to_textnodes(text)

    for node in text_nodes:
        htmlnodes.append(text_node_to_html_node(node))

    return htmlnodes


def code_text_to_childeren(block: str) -> list[HTMLNode]:
    node =  TextNode(block, TextType.TEXT)
    return [text_node_to_html_node(node)]
