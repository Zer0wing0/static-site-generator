from textnode import *

def main ():
    text = "Hello World!"
    text_type = TextType.BOLD
    url = "Google.com"

    textnode = TextNode(text, text_type, url)
    print(textnode.__repr__())
    

if __name__ == "__main__":
    main()