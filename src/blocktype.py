from enum import Enum


class BlockType(Enum):
    HEADING_1 = "heading1"
    HEADING_2 = "heading2"
    HEADING_3 = "heading3"
    HEADING_4 = "heading4"
    HEADING_5 = "heading5"
    HEADING_6 = "heading6"
    CODE_BLOCK = "code"
    QUOTE_BLOCK = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"
    NORMAL = ""


def block_to_block_type(block: str) -> BlockType:
    if block.startswith("# "):
        return BlockType.HEADING_1
    elif block.startswith("## "):
        return BlockType.HEADING_2
    elif block.startswith("### "):
        return BlockType.HEADING_3
    elif block.startswith("#### "):
        return BlockType.HEADING_4
    elif block.startswith("##### "):
        return BlockType.HEADING_5
    elif block.startswith("###### "):
        return BlockType.HEADING_6
    elif block.startswith("> "):
        return BlockType.QUOTE_BLOCK
    elif block.startswith(("- ", "* ", "+ ")):
        return BlockType.UNORDERED_LIST
    elif block[0].isdigit() and block[1:3] == ". ":
        return BlockType.ORDERED_LIST
    else:
        return BlockType.NORMAL


def block_to_html_node(markdown):
    pass
