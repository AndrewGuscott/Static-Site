class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        value = ''
        if self.props:
            for entry in self.props:
                value += f' {entry}="{self.props[entry]}"'
        return value

    def __repr__(self):
        return f"HTMLNode(tag={self.tag}, value={self.value}, children={self.children}, props={self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag, value=value, children=None, props=props)

    def to_html(self):
        if self.value in ("", None) and self.tag not in ("img", "br", "hr"):
            print("EMPTY LEAF IN to_html:", self.tag, repr(self.value), self.props)
            raise ValueError("All leaf nodes must have a value")
        if self.tag == None:
            return f"{self.value}"
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, value=None, children=children, props=props)

    def to_html(self):
        if not self.tag:
            raise ValueError("All parent nodes must have a tag")
        if not self.children:
            raise ValueError("All parent nodes must have a children")
        str = ""
        for child in self.children:
            str += child.to_html()
        return f"<{self.tag}{self.props_to_html()}>{str}</{self.tag}>"
