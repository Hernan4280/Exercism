import random

class Robot:
    
    _used_names = set()
    LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    NUMBERS = "0123456789"

    def __init__(self):
        self._name = None
        
    @property
    def name(self):
        if self._name is None:
            self._name = self._generate_unique_name()
        return self._name
        
    def reset(self):
        self._name = None
        self._name = self._generate_unique_name()
        
    @classmethod
    def _generate_unique_name(cls):
        while True:
            name = (
                "".join(random.choice(cls.LETTERS))
                + "".join(random.choice(cls.LETTERS))
                + "".join(random.choice(cls.NUMBERS) for _ in range(3))
            )
            if name not in cls._used_names:
                cls._used_names.add(name)
                return name
