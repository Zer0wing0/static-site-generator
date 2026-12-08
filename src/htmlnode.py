
class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: object | None = None, props: dict | None = None, ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str | None:
        if not self.props:
            return ""

        prop = ""
        for key in self.props:
            value = self.props[key]
            prop += f' {key}="{value}"'
        return prop

    def __repr__(self) -> str:
        return (f"self: {self}\ntag: {self.tag}\nvalue: {self.value}\nchilderen: {self.children}\nprops: {self.props}")

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict | None = None) -> None:
        super().__init__(tag, value, props)

    def to_html(self) -> str:
        if not self.value:
            raise ValueError("No Value Found")

        if not self.tag:
            return self.value

        return f"<{self.tag}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return (f"self: {self}\ntag: {self.tag}\nvalue: {self.value}\nprops: {self.props}")