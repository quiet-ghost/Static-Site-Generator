from enum import Enum

from htmlnode import HTMLNode, ParentNode
from markdown_to_blocks import markdown_to_blocks
from text_to_textnodes import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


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


HEADING_LEVELS = {
    BlockType.HEADING_1: 1,
    BlockType.HEADING_2: 2,
    BlockType.HEADING_3: 3,
    BlockType.HEADING_4: 4,
    BlockType.HEADING_5: 5,
    BlockType.HEADING_6: 6,
}


def block_to_block_type(block: str) -> BlockType:
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE_BLOCK
    elif block.startswith("# "):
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


def text_to_children(text: str) -> list[HTMLNode]:
    """Parse inline markdown (bold, italic, code, links, images) into HTML nodes."""
    return [text_node_to_html_node(node) for node in text_to_textnodes(text)]


def paragraph_to_html_node(block: str) -> HTMLNode:
    text = " ".join(line.strip() for line in block.splitlines())
    return ParentNode("p", text_to_children(text))


def heading_to_html_node(block: str, level: int) -> HTMLNode:
    # Drop the "#" markers plus the following space.
    text = block[level + 1 :].strip()
    return ParentNode(f"h{level}", text_to_children(text))


def code_to_html_node(block: str) -> HTMLNode:
    # Strip the opening "```\n" and closing "```"; no inline parsing inside code.
    text = block[4:-3]
    code = ParentNode("code", [text_node_to_html_node(TextNode(text, TextType.TEXT))])
    return ParentNode("pre", [code])


def quote_to_html_node(block: str) -> HTMLNode:
    lines = [line.lstrip(">").strip() for line in block.splitlines()]
    return ParentNode("blockquote", text_to_children(" ".join(lines)))


def unordered_list_to_html_node(block: str) -> HTMLNode:
    items: list[HTMLNode] = [
        ParentNode("li", text_to_children(line.strip()[2:]))
        for line in block.splitlines()
    ]
    return ParentNode("ul", items)


def ordered_list_to_html_node(block: str) -> HTMLNode:
    items: list[HTMLNode] = [
        ParentNode("li", text_to_children(line.strip().split(". ", 1)[1]))
        for line in block.splitlines()
    ]
    return ParentNode("ol", items)


def block_to_html_node(block: str) -> HTMLNode:
    block_type = block_to_block_type(block)
    if block_type in HEADING_LEVELS:
        return heading_to_html_node(block, HEADING_LEVELS[block_type])
    elif block_type == BlockType.CODE_BLOCK:
        return code_to_html_node(block)
    elif block_type == BlockType.QUOTE_BLOCK:
        return quote_to_html_node(block)
    elif block_type == BlockType.UNORDERED_LIST:
        return unordered_list_to_html_node(block)
    elif block_type == BlockType.ORDERED_LIST:
        return ordered_list_to_html_node(block)
    else:
        return paragraph_to_html_node(block)


def markdown_to_html_node(markdown: str) -> ParentNode:
    children = [block_to_html_node(block) for block in markdown_to_blocks(markdown)]
    return ParentNode("div", children)
