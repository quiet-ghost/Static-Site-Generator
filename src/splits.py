from extract_markdown import extract_markdown_images, extract_markdown_links
from textnode import TextNode, TextType


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    from textnode import TextType

    new_nodes: list[TextNode] = []

    for node in old_nodes:
        images = extract_markdown_images(node.text)

        if not images:
            new_nodes.append(node)
            continue

        remaining = node.text

        for alt, src in images:
            before, after = remaining.split(f"![{alt}]({src})", 1)

            if before:
                new_nodes.append(TextNode(before, node.text_type, node.url))

            new_nodes.append(TextNode(alt, TextType.IMAGE, src))
            remaining = after

        if remaining:
            new_nodes.append(TextNode(remaining, node.text_type, node.url))

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:

    new_nodes: list[TextNode] = []

    for node in old_nodes:
        links = extract_markdown_links(node.text)

        if not links:
            new_nodes.append(node)
            continue

        remaining = node.text

        for text, url in links:
            before, after = remaining.split(f"[{text}]({url})", 1)

            if before:
                new_nodes.append(TextNode(before, node.text_type, node.url))

            new_nodes.append(TextNode(text, TextType.LINK, url))
            remaining = after

        if remaining:
            new_nodes.append(TextNode(remaining, node.text_type, node.url))

    return new_nodes
