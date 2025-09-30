from extract_markdown import extract_markdown_images, extract_markdown_links
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    out = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            out.append(node); continue
        parts = node.text.split(delimiter)
        for i, part in enumerate(parts):
            if part == "":
                if i % 2 == 0:
                    continue
            out.append(TextNode(part, text_type if i % 2 else TextType.TEXT))
    return out

def split_nodes_link(old_nodes):
    out = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            out.append(node)
            continue
        s = node.text
        matches = extract_markdown_links(s)
        idx = 0
        for txt, url in matches:
            token = f"[{txt}]({url})"
            pos = s.find(token, idx)
            if pos == -1:
                continue
            if pos > idx:
                out.append(TextNode(s[idx:pos], TextType.TEXT))
            out.append(TextNode(txt, TextType.LINK, url))
            idx = pos + len(token)
        if idx < len(s):
            out.append(TextNode(s[idx:], TextType.TEXT))
    return out

def split_nodes_image(old_nodes):
    out = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            out.append(node)
            continue
        s = node.text
        matches = extract_markdown_images(s)
        idx = 0
        for alt, url in matches:
            token = f"![{alt}]({url})"
            pos = s.find(token, idx)
            if pos == -1:
                continue
            if pos > idx:
                out.append(TextNode(s[idx:pos], TextType.TEXT))
            out.append(TextNode(alt, TextType.IMAGE, url))
            idx = pos + len(token)
        if idx < len(s):
            out.append(TextNode(s[idx:], TextType.TEXT))
    return out
