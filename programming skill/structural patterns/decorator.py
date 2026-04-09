class Text:
    def __init__(self, content):
        self._content = content

    def render(self):
        return self._content

class BoldDecorator:
    def __init__(self, text):
        self._text = text

    def render(self):
        return f"<b>{self._text.render()}</b>"

class ItalicDecorator:
    def __init__(self, text):
        self._text = text

    def render(self):
        return f"<i>{self._text.render()}</i>"

simple_text = Text("Hello, World!")
print("Simple:", simple_text.render())

bold_text = BoldDecorator(simple_text)
print("Bold:", bold_text.render())

italic_bold_text = ItalicDecorator(bold_text)
print("Italic + Bold:", italic_bold_text.render())


def bold_decorator(func):
    def wrapper():
        return f"<b>{func()}</b>"
    return wrapper

def italic_decorator(func):
    def wrapper():
        return f"<i>{func()}</i>"
    return wrapper

def clean_space_decoeator(func):
    def wrapper():
        return func().replace(' ', '')
    return wrapper

@bold_decorator
@italic_decorator
@clean_space_decoeator
def get_text():
    return "Hello, World!"

print(get_text())