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


"""def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        block_type = block_to_blocktype(block)



def text_to_children(text: str) -> list[HTMLNode]:
    block_type = block_to_blocktype(text)

    match block_type:
        case BlockType.PARAGRAPH:
            text_nodes = text_to_textnodes(text)
            tag = "p"
        case BlockType.HEADING:

    #->list[TextNode]
"""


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
    nodes = split_nodes_delimiter(nodes, "**",TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_",TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`",TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


if __name__ == "__main__":
    main()