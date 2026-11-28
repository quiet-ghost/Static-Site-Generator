import unittest

from blocktype import BlockType, block_to_block_type, markdown_to_html_node


class TestMarkdownToHtmlNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_code_block_type(self):
        self.assertEqual(
            block_to_block_type("```\nprint('hi')\n```"), BlockType.CODE_BLOCK
        )

    def test_headings(self):
        md = """
# Heading **one**

### Heading three

###### Heading six
"""

        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><h1>Heading <b>one</b></h1><h3>Heading three</h3><h6>Heading six</h6></div>",
        )

    def test_quote(self):
        md = """
> This is a
> quote with _italic_
"""

        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote with <i>italic</i></blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- first **item**
- second item
- third `item`
"""

        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><ul><li>first <b>item</b></li><li>second item</li><li>third <code>item</code></li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. first
2. second with [a link](https://boot.dev)
3. third
"""

        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            '<div><ol><li>first</li><li>second with <a href="https://boot.dev">a link</a></li><li>third</li></ol></div>',
        )

    def test_mixed_document(self):
        md = """
## Title

Some paragraph.

- a
- b

```
code here
```
"""

        html = markdown_to_html_node(md).to_html()
        self.assertEqual(
            html,
            "<div><h2>Title</h2><p>Some paragraph.</p><ul><li>a</li><li>b</li></ul><pre><code>code here\n</code></pre></div>",
        )


if __name__ == "__main__":
    unittest.main()
