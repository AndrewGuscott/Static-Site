from htmlnode import HTMLNode, LeafNode, ParentNode
from blocktype import BlockType, block_to_block_type
from textnode import TextNode, TextType
from text_to_textnodes import text_to_textnodes
from textnodetohtmlnode import text_node_to_html_node

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    blocks = [s.strip() for s in blocks]
#    print(blocks)
    return [b for b in blocks if b != ""]

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    master_node = ParentNode(tag = "div", children = [])
    for block in blocks:
        block_type = block_to_block_type(block)
       # print("BLOCK_TYPE:", block_type, "BLOCK:", repr(block))
# PARAGRAPH
        if block_type == BlockType.PARAGRAPH:
            children = text_to_children(block)
           # print("PARA TAGS:", [getattr(c, "tag", None) for c in children], "VALUES:", [getattr(c, "value", None) for c in children])
            if len(children) == 1 and getattr(children[0], "tag", None) == "img":
                master_node.children.append(children[0])
            else:
                master_node.children.append(ParentNode(tag = "p", children = children))
# HEADING
        elif block_type == BlockType.HEADING:
            count = 0
            for char in block:
                if char == "#":
                    count += 1
                else:
                    break
            node = ParentNode(tag = f"h{count}", children = text_to_children(block.lstrip("#").lstrip()))
            master_node.children.append(node)
# CODE
        elif block_type == BlockType.CODE:
            lines = block.splitlines()
            if len(lines) >= 2 and lines[0].strip().startswith("```") and lines[-1].strip().startswith("```"):
                code_text = "\n".join(lines[1:-1])
            else:
                code_text = "\n".join(lines)
            node = ParentNode(
                tag = "pre",
                children = [ParentNode(
                    tag = "code",
                    children = [LeafNode(None, code_text)]
                )]
            )
            master_node.children.append(node)
# QUOTE
        elif block_type == BlockType.QUOTE:
            sets = block.split("\n")
            cleaned = []
            needs_newlines = False
            for set in sets:
                if set.startswith("> "):
                    set = set[2:]
                elif set.startswith(">"):
                    set = set[1:]
                trimmed = set.strip()
                if trimmed == "":
                    needs_newlines = True
                    continue
                cleaned.append(trimmed)
            separator = "\n" if needs_newlines else " "
            clean_text = separator.join(cleaned)
            node = ParentNode(tag = "blockquote", children = text_to_children(clean_text))
            master_node.children.append(node)
# UNORDERED_LIST
        elif block_type == BlockType.UNORDERED_LIST:
            sets = block.split("\n")
            li_nodes = []
            for set in sets:
                line = set.strip()
                if not line:
                    continue
                if line.startswith("- "):
                    content = line[2:]
                elif line.startswith("-"):
                    content = line[1:]
                else:
                    content = line
                content = content.strip()
                if content:
                    li_nodes.append(ParentNode(tag="li", children=text_to_children(content)))
            node = ParentNode(tag = "ul", children = li_nodes)
            master_node.children.append(node)
# ORDERED_LIST
        elif block_type == BlockType.ORDERED_LIST:
            sets = block.split("\n")
            li_nodes = []
            for set in sets:
                line = set.strip()
                if not line:
                    continue
                i = 0
                while i < len(line) and line[i].isdigit():
                    i += 1
                if i > 0 and line[i:i+1] == ".":
                    if line[i+1:i+2] == " ":
                        content = line[i+2:]
                    else:
                        content = line[i+1:]
                else:
                    continue
                content = content.strip()
                if content:
                    li_nodes.append(ParentNode(tag="li", children=text_to_children(content)))
            node = ParentNode(tag = "ol", children = li_nodes)
            master_node.children.append(node)
#    print(f":{master_node.to_html()}\n")
    return master_node

def text_to_children(text):
    children = []
    for child in text_to_textnodes(text.replace("\n", " ")):
#        print("TEXTNODE:", repr(child.text), child.text_type)
        if child.text_type == TextType.TEXT and child.text.strip() == "":
            continue
        new_node = text_node_to_html_node(child)
        if getattr(new_node, "value", None) in (None, "") and getattr(new_node, "tag", None) not in ("img",):
            print("BAD LEAF:", new_node.tag, repr(new_node.value), "FROM:", child)
        children.append(new_node)
    return children
