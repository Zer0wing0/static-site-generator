import re
from textnode import *

def main ():
    text1 = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
    text2 = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
    text3 = """This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items"""

    blocks = markdown_to_blocks(text3)
    for block in blocks:
        print(f"+ block:\n{block}")


def markdown_to_blocks(markdown: str) -> list[str]:
    if not markdown:
        raise ValueError("Imput missing!")
    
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


# TextNode splitters    
def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    if not old_nodes or not delimiter or not text_type:
        raise ValueError("Imput missing!")

    new_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if not old_node.text:
            continue
        
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        if delimiter not in old_node.text:
            new_nodes.append(old_node)
            continue
        
        if old_node.text.count(delimiter) % 2 != 0:
            raise Exception("Invalid Markdown syntax!")
        
        split_node: list[str] = old_node.text.split(delimiter)
        for i, text_section in enumerate(split_node):
            if not text_section:
                continue
            if i % 2 > 0: # odd index
                new_nodes.append(TextNode(text_section, text_type))
            else: # even index
                new_nodes.append(TextNode(text_section, TextType.TEXT))

    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    if not old_nodes:
        raise ValueError("Imput missing!")

    new_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if not old_node.text:
            continue
        
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        images = extract_markdown_images(old_node.text)
        if not images:
            new_nodes.append(old_node)
            continue

        remaining_text = old_node.text
        for image in images:
            sections = remaining_text.split(rf"![{image[0]}]({image[1]})" , 1)
            if sections[0]:
                            new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))
            remaining_text = sections[1]
        if remaining_text:
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    if not new_nodes:
        return old_nodes    
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    if not old_nodes:
        raise ValueError("Imput missing!")

    new_nodes: list[TextNode] = []
    for old_node in old_nodes:
        if not old_node.text:
            continue
        
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        links = extract_markdown_links(old_node.text)
        if not links:
            new_nodes.append(old_node)
            continue

        remaining_text = old_node.text
        for link in links:
            sections = remaining_text.split(rf"[{link[0]}]({link[1]})" , 1)
            if sections[0]:
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            remaining_text = sections[1]
        if remaining_text:
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    if not new_nodes:
        return old_nodes    
    return new_nodes


# String operators
def extract_markdown_images(text: str) -> list[tuple]:
    if not text:
        raise ValueError("Imput missing!")

    matches = re.findall(r"!\[([^\]\n]*)\]\(([^)\n]*)\)", text)
    return matches

def extract_markdown_links(text: str) -> list[tuple]:
    if not text:
        raise ValueError("Imput missing!")

    matches = re.findall(r"(?<!!)\[([^\]\n]*)\]\(([^)\n]*)\)", text)
    return matches


if __name__ == "__main__":
    main()