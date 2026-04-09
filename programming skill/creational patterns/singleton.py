class Singleton:
    _instance = None
    
    def __init__(self):
        if not hasattr(self, 'number'):
            self.number = 1
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
obj_1 = Singleton()
obj_2 = Singleton()

print(obj_1 == obj_2)

