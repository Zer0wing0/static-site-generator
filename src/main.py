import re
from textnode import *

def main ():
    text1 = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
    text2 = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
    #text_type = TextType.BOLD
    #url = "Google.com"

    #textnode = TextNode(text, text_type, url)
    #print(textnode.__repr__())
    extract_markdown_links(text1)
    extract_markdown_links(text2)
    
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

def extract_markdown_images(text: str) -> list[tuple]:
    if not text:
        raise ValueError("Imput missing!")

    matches = re.findall(r"(?<=!)\[([^\]\n]*)\]\(([^)\n]*)\)", text)
    #print("\n+", matches, "\n"))
    return matches

def extract_markdown_links(text: str) -> list[tuple]:
    if not text:
        raise ValueError("Imput missing!")

    matches = re.findall(r"(?<!!)\[([^\]\n]*)\]\(([^)\n]*)\)", text)
    #print("\n+", matches, "\n")
    return matches

if __name__ == "__main__":
    main()