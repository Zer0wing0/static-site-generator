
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