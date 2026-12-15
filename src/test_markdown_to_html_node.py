import unittest
from markdown_to_html_node import markdown_to_html_node

class TestMarkdownToHTMLNode(unittest.TestCase):
    # def test_paragraphs(self):
    #     md = """
    # This is **bolded** paragraph
    # text in a p
    # tag here

    # This is another paragraph with _italic_ text and `code` here

    # """

    #     node = markdown_to_html_node(md)
    #     html = node.to_html()
    #     self.assertEqual(
    #         html,
    #         "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
    #     )


    # def test_codeblock(self):
    #     md = """
    # ```
    # This is text that _should_ remain
    # the **same** even with inline stuff
    # ```
    # """

    #     node = markdown_to_html_node(md)
    #     html = node.to_html()
    #     self.assertEqual(
    #         html,
    #         "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
    #     )
    
    def test_heading1(self):
        md = """# The Wizard Bear's Handbook"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>The Wizard Bear's Handbook</h1></div>"
        )

    def test_heading2(self):
        md = """# The Wizard Bear's **Handbook**"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>The Wizard Bear's <b>Handbook</b></h1></div>"
        )

    def test_heading3(self):
        md = """###### Small heading"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html, 
            "<div><h6>Small heading</h6></div>"
        )

    def test_paragraph1(self):
        md = """This is a paragraph with _italic_ and `code`"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is a paragraph with <i>italic</i> and <code>code</code></p></div>"
        )
    
    def test_quote1(self):
        md = """> This is a quote\n> with **bold** inside
        """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html, 
            "<div><blockquote>This is a quote with <b>bold</b> inside</blockquote></div>"
        )
    
    def test_ordered_list1(self):
        md = """1. Step one
2. Step **two**
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>Step one</li><li>Step <b>two</b></li></ol></div>"
        )
    
    def test_unordered_list1(self):
        md = """- First item
- Second _item_
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>First item</li><li>Second <i>item</i></li></ul></div>"
        )
    
    def test_codeblock1(self):
        md = """```
code stays _raw_
```"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html, 
            "<div><pre><code>code stays _raw_\n</code></pre></div>"
        )
    


    def test_headings(self):
        md = """
# this is an h1

this is paragraph text

## this is an h2
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>this is an h1</h1><p>this is paragraph text</p><h2>this is an h2</h2></div>",
        )

    def test_blockquote(self):
        md = """
> This is a
> blockquote block

this is paragraph text

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a blockquote block</blockquote><p>this is paragraph text</p></div>",
        )

    def test_code(self):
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
