from textnode import *

def main ():
    text = "Hello World!"
    text_type = TextType.BOLD
    url = "Google.com"

    textnode = TextNode(text, text_type, url)
    print(textnode.__repr__())
    
def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    if not old_nodes or not delimiter or not text_type:
        raise ValueError("Imput iissing!")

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

if __name__ == "__main__":
    main()