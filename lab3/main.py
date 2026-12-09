from abc import ABC, abstractmethod



# singleton
class Singleton:
    _instance = None

    def __init__(self):
        print("Singleton")

    @staticmethod
    def get_instance():
        if Singleton._instance is None:
            Singleton._instance = Singleton()
        return Singleton._instance

    def some_method(self):
        print("Singleton method")



# factory method
class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass

class LoggerFactory(ABC):
    @abstractmethod
    def create_logger(self):
        pass

    def log_message(self, message: str):
        logger = self.create_logger()
        logger.log(message)

class FileLogger(Logger):
    def log(self, message):
        print(f"logging to file: {message}")

class ConsoleLogger(Logger):
    def log(self, message):
        print(f"logging to console: {message}")

class FileLoggerFactory(LoggerFactory):
    def create_logger(self):
        return FileLogger()

class ConsoleLoggerFactory(LoggerFactory):
    def create_logger(self):
        return ConsoleLogger()



# abstract factory
class Button(ABC):
    @abstractmethod
    def paint(self):
        pass

class Checkbox(ABC):
    @abstractmethod
    def paint(self):
        pass

class WindowsButton(Button):
    def paint(self):
        print("windows button")

class WindowsCheckbox(Checkbox):
    def paint(self):
        print("windows checkbox")

class MacButton(Button):
    def paint(self):
        print("mac button")

class MacCheckbox(Checkbox):
    def paint(self):
        print("mac checkbox")

class GUIFactory(ABC):
    @abstractmethod
    def create_button(self):
        pass

    @abstractmethod
    def create_checkbox(self):
        pass

class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()

    def create_checkbox(self):
        return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()

    def create_checkbox(self):
        return MacCheckbox()

class Application:
    def __init__(self, factory: GUIFactory):
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()

    def paint(self):
        self.button.paint()
        self.checkbox.paint()



# builder
class Pizza:
    def __init__(self):
        self.dough = ""
        self.sauce = ""
        self.topping = ""

    def set_dough(self, dough):
        self.dough = dough

    def set_sauce(self, sauce):
        self.sauce = sauce

    def set_topping(self, topping):
        self.topping = topping

    def __str__(self):
        return f"pizza {self.dough}, sauce {self.sauce}, topping {self.topping}"

class PizzaBuilder(ABC):
    @abstractmethod
    def build_dough(self):
        pass

    @abstractmethod
    def build_sauce(self):
        pass

    @abstractmethod
    def build_topping(self):
        pass

    @abstractmethod
    def get_pizza(self):
        pass

class HawaiianPizzaBuilder(PizzaBuilder):
    def __init__(self):
        self.pizza = Pizza()

    def build_dough(self):
        self.pizza.dough = "yeast dough"

    def build_sauce(self):
        self.pizza.sauce = "tomato"

    def build_topping(self):
        self.pizza.topping = "ham and pineapple"

    def get_pizza(self):
        return self.pizza

class PizzaDirector:
    def __init__(self, builder: PizzaBuilder):
        self.builder = builder

    def construct_pizza(self):
        self.builder.build_dough()
        self.builder.build_sauce()
        self.builder.build_topping()



# основной код
if __name__ == "__main__":
    print("singleton")

    s1 = Singleton.get_instance()
    s2 = Singleton.get_instance()
    print("s1 is s2: ", s1 is s2)
    s1.some_method()

    print("factory method")

    file_factory = FileLoggerFactory()
    console_factory = ConsoleLoggerFactory()

    file_factory.log_message("error")
    console_factory.log_message("error")

    print("abstract factory")

    app1 = Application(WindowsFactory())
    app1.paint()

    app2 = Application(MacFactory())
    app2.paint()

    print("pizza builder")

    builder = HawaiianPizzaBuilder()
    director = PizzaDirector(builder)

    director.construct_pizza()
    pizza = builder.get_pizza()

    print(pizza)
