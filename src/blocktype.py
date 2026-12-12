import re
from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    LIST_U = "unordered list"
    LIST_O = "ordered list"


def block_to_blocktype(block: str) -> BlockType:
    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING

    if block.startswith("```") and block.endswith("```") and len(block) > 6:
        return BlockType.CODE

    lines = block.split("\n")
    checks = set()
    
    for i, line in enumerate(lines, start=1):
        match line:
            case s if re.match(r"^(> ?)", s):
                checks.add(">")
            case s if re.match(r"^(- )", s):
                checks.add("-")
            case s if re.match(rf"^({i}\. )", s):
                checks.add(".")
            case _:
                checks.add("x")

    if len(checks) != 1:
        return BlockType.PARAGRAPH
    match next(iter(checks)):
        case ">":
            return BlockType.QUOTE
        case "-":
            return BlockType.LIST_U
        case ".":
            return BlockType.LIST_O
        case _:
            return BlockType.PARAGRAPH
