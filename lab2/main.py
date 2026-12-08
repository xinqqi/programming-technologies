from abc import ABC, abstractmethod



# базовый класс, от которого наследуются все игровые объекты
class GameObject(ABC):
    def __init__(self, name: str, x: int, y: int, id: int):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def getId(self):
        return self._id

    def getName(self):
        return self._name

    def getX(self):
        return self._x

    def getY(self):
        return self._y

# класс, описывающий юниты
class Unit(GameObject):
    def __init__(self, name: str, x: int, y: int, id: int, hp: float):
        super().__init__(name, x, y, id)
        self._hp = hp

    def isAlive(self):
        return self._hp > 0

    def getHp(self):
        return self._hp

    def receiveDamage(self, damage: float):
        self._hp -= damage
        if self._hp < 0:
            self._hp = 0
        print(f"{self.getName()} получил {damage} урона. осталось {self._hp} хп.")

# класс, описывающий постройку
class Building(GameObject):
    def __init__(self, name: str, x: int, y: int, id: int, built: bool = False):
        super().__init__(name, x, y, id)
        self._built = built

    def isBuilt(self):
        return self._built

# то, что может атаковать
class Attachker(ABC):
    @abstractmethod
    def attack(self, unit: Unit):
        pass

# то, что может двигаться
class Moveable(ABC):
    @abstractmethod
    def move(self, x: int, y: int):
        pass

# класс, описывающий лучника (атакует, перемещается)
class Archer(Unit, Attachker, Moveable):
    def __init__(self, name: str, x: int, y: int, id: int, hp, damage):
        super().__init__(name, x, y, id, hp)
        self._damage = damage

    def attack(self, unit: Unit):
        if self.isAlive():
            print(f"{self.getName()} атакует {unit.getName()}")
            unit.receiveDamage(self._damage)
        else:
            print(f"{self.getName()} мертв (нельзя двигаться)")

# класс крепости (атакует)
class Fort(Building, Attachker):
    def __init__(self, name: str, x: int, y: int, id: int, damage):
        super().__init__(name, x, y, id)
        self._damage = damage

    def attack(self, unit: Unit):
        if self.isBuilt():
            print(f"{self.getName()} стреляет по {unit.getName()}")
            unit.receiveDamage(self._damage)
        else:
            print(f"{self.getName()} - эта крепость не построена (нельзя стрелять)")



