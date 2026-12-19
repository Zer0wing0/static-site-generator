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



if __name__ == "__main__":
    main()