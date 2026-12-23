
class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: list["HTMLNode"] | None = None, props: dict[str, str] | None = None, ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Not implemented!")

    def props_to_html(self) -> str:
        if self.props is None:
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
        if self.value is None:
            raise ValueError("invalid HTML: no value")

        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return (f"LeafNode(tag: {self.tag}\nvalue: {self.value}\nprops: {self.props})")

class ParentNode(HTMLNode):
    def __init__(self, tag: str | None = None, children: list[HTMLNode] | None = None, props: dict | None = None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("No tag found!")

        if self.children is None:
            raise ValueError("No childeren found!")

        children_html = ""
        for child in self.children:
            children_html += child.to_html()
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"

    def __repr__(self) -> str:
        return f"ParentNode({self.tag}\nchildren: {self.children}\n{self.props})"