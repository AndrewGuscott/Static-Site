from textnode import TextType, TextNode
from extract_markdown import extract_markdown_images, extract_markdown_links
from splitnodes import split_nodes_delimiter, split_nodes_link, split_nodes_image

def text_to_textnodes(text):
    nodes = split_nodes_delimiter([TextNode(text, TextType.TEXT)], "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
#    print(nodes)
    return nodes
