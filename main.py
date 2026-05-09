class User:
    __slots__ = ('name', 'age')

    def __init__(self, name, age):
        self.name = name
        self.age = age

class User2:
    def __init__(self, name, age):
        self.name = name
        age = age

user1 = User('John', 30)
user2 = User2('Jane', 25)

print(user1.__dict__)
print(user2.__dict__)
```

Kodni ishlatish uchun siz `user1` va `user2` obyektlarini yaratib, keyin `__dict__` atributi orqali obyektning atributlarini ko'rishni kifoya.
