from markdown_converter import markdown_to_blocks

def extract_title(markdown):
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        if block.startswith("#") and not block.startswith("##"):
            text = block.strip("#").strip()
#            text = text.strip()
            return text
    raise Exception("Header not found")
