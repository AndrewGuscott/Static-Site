from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(markdown):
    block = markdown.strip()
    lines = [ln for ln in block.splitlines()]
    nonempty = [ln for ln in lines if ln.strip() != ""]

# Heading
    if markdown.startswith("#"):
        return BlockType.HEADING

# Code
    if len(lines) >= 2 and lines[0].strip().startswith("```") and lines[-1].strip().startswith("```"):
        return BlockType.CODE

# Quote
    if nonempty and all(ln.lstrip().startswith(">") for ln in nonempty):
        return BlockType.QUOTE

# Unordered_list
    if nonempty and all(ln.lstrip().startswith("- ") for ln in nonempty):
        return BlockType.UNORDERED_LIST

# Ordered_list
    def is_ordered(ln):
        ln = ln.lstrip()
        i = 0
        while i < len(ln) and ln[i].isdigit():
            i += 1
        return i > 0 and ln[i:i+2] == ". "

    if nonempty and all(is_ordered(ln) for ln in nonempty):
        return BlockType.ORDERED_LIST

# Paragraph
    return BlockType.PARAGRAPH
