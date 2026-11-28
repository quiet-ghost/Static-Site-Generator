import unittest

import splits


class TestSplitNodes(unittest.TestCase):
    def test_split_nodes_image(self):
        node = splits.TextNode(
            "This is an image ![alt text](image_url) in the text", splits.TextType.TEXT
        )
        new_nodes = splits.split_nodes_image([node])
        self.assertEqual(
            new_nodes,
            [
                splits.TextNode("This is an image ", splits.TextType.TEXT),
                splits.TextNode("alt text", splits.TextType.IMAGE, "image_url"),
                splits.TextNode(" in the text", splits.TextType.TEXT),
            ],
        )

    def test_split_nodes_link(self):
        node = splits.TextNode(
            "This is a link [link text](link_url) in the text", splits.TextType.TEXT
        )
        new_nodes = splits.split_nodes_link([node])
        self.assertEqual(
            new_nodes,
            [
                splits.TextNode("This is a link ", splits.TextType.TEXT),
                splits.TextNode("link text", splits.TextType.LINK, "link_url"),
                splits.TextNode(" in the text", splits.TextType.TEXT),
            ],
        )
