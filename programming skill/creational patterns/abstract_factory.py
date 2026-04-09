from abc import ABC, abstractclassmethod

# Components
class Textbox(ABC):
    
    @abstractclassmethod
    def render(self):
        pass
    
    def placeholder(self):
        return "I'm default Placeholder"
    
class WindowTextbox(Textbox):
    
    def render(self):
        return "Window Textbox"
    
    def placeholder(self):
        return 'Window Placeholder'
    
class MacTextbox(Textbox):
    
    def render(self):
        return "MacOS Textbox"

class UIFactory(ABC):
    
    @abstractclassmethod
    def create_textbox(self):
        pass
    
class WindowUIFactory(UIFactory):
    
    def create_textbox(self):
        return WindowTextbox()

class MacUIFactory(UIFactory):
    
    def create_textbox(self):
        return MacTextbox()
    
def create_ui(factory: UIFactory):
    textbox = factory.create_textbox()
    return textbox

instance = create_ui(factory=WindowUIFactory())
print(instance.render())
print(instance.placeholder())

instance = create_ui(factory=MacUIFactory())
print(instance.render())
print(instance.placeholder())