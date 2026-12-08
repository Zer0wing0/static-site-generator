
class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: list["HTMLNode"] | None = None, props: dict[str, str] | None = None, ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Not implemented!")

    def props_to_html(self) -> str:
        if not self.props:
            return ""

        props = ""
        for key in self.props:
            value = self.props[key]
            props += f' {key}="{value}"'
        return props

    def __repr__(self) -> str:
        return (f"self: {self}\ntag: {self.tag}\nvalue: {self.value}\nchilderen: {self.children}\nprops: {self.props}")

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict | None = None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if not self.value:
            raise ValueError("No value found!")

        if not self.tag:
            return self.value

        return f"<{self.tag}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return (f"self: {self}\ntag: {self.tag}\nvalue: {self.value}\nprops: {self.props}")

class ParentNode(HTMLNode):
    def __init__(self, tag: str | None = None, children: list[HTMLNode] | None = None, props: dict | None = None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("No tag found!")

        if not self.children:
            raise ValueError("No childeren found!")

        html_string = f"<{self.tag}>"
        for child in self.children:
            if isinstance(child, ParentNode):
                html_string += child.to_html()
            if isinstance(child, LeafNode):
                html_string += child.to_html()
        html_string += f"</{self.tag}>"
        return html_string