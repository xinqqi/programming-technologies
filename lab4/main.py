from abc import ABC, abstractmethod



# strategy способ оплаты
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CardPayment(PaymentStrategy):
    def __init__(self, card_number):
        self.card = card_number

    def pay(self, amount):
        print(f"оплата картой {self.card}. cумма к оплате: {amount} руб")

class CashPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"оплата наличными. сумма к оплате: {amount} руб")

class EWalletPayment(PaymentStrategy):
    def __init__(self, wallet_name):
        self.wallet = wallet_name

    def pay(self, amount):
        print(f"оплата через электронный кошелек {self.wallet}. сумма к оплате: {amount} руб")

# корзина
class ShoppingCart:
    def __init__(self):
        self.items = []
        self.payment = None

    def add_item(self, name, price):
        self.items.append({"name": name, "price": price})
        print(f"+ {name} ({price} руб)")

    def set_payment(self, payment: PaymentStrategy):
        self.payment = payment

    def checkout(self):
        if not self.items:
            print("корзина пустая")
            return

        total = sum(item["price"] for item in self.items)
        print(f"к оплате: {total} руб")

        if self.payment:
            self.payment.pay(total)
            self.items.clear()
        else:
            print("не выбран способ оплаты")



# responsibility chain обработка заказа
class OrderHandler(ABC):
    def __init__(self):
        self.next = None

    def set_next(self, handler):
        self.next = handler
        return handler

    @abstractmethod
    def handle(self, order):
        pass

class StockHandler(OrderHandler):
    def handle(self, order):
        if not order["in_stock"]:
            print("товара нет в наличии")
            return False

        print("товар есть в наличии")
        if self.next:
            return self.next.handle(order)
        return True

class PaymentHandler(OrderHandler):
    def handle(self, order):
        if not order["paid"]:
            print("оплата не прошла")
            return False

        print("оплата прошла")
        if self.next:
            return self.next.handle(order)
        return True

class DeliveryHandler(OrderHandler):
    def handle(self, order):
        print(f"доставка по адресу: {order['address']}")
        print("заказ оформлен")



# iterator обход каталога товаров
class Iterator(ABC):
    @abstractmethod
    def has_next(self):
        pass

    @abstractmethod
    def next(self):
        pass

class CatalogIterator(Iterator):
    def __init__(self, products):
        self.products = products
        self.index = 0

    def has_next(self):
        return self.index < len(self.products)

    def next(self):
        if self.has_next():
            product = self.products[self.index]
            self.index += 1
            return product
        raise StopIteration

class Catalog:
    def __init__(self):
        self.products = []

    def add_product(self, name, price):
        self.products.append({"name": name, "price": price})

    def get_iterator(self):
        return CatalogIterator(self.products)



# основной
if __name__ == "__main__":
    print("strategy (способ оплаты)")

    cart = ShoppingCart()

    cart.set_payment(CardPayment("0987 8765 6543 4321"))
    cart.add_item(name="книга", price=500)
    cart.checkout()

    cart.set_payment(CashPayment())
    cart.add_item(name="тетрадь", price=50)
    cart.checkout()

    cart.set_payment(EWalletPayment("ЮМoney"))
    cart.add_item(name="комплект ручек", price=200)
    cart.checkout()

    print("\nresponsibility (обработка заказа)")

    stock = StockHandler()
    payment = PaymentHandler()
    delivery = DeliveryHandler()

    stock.set_next(payment).set_next(delivery)

    orders = [
        ("заказ 1", {
        "in_stock": True,
        "paid": True,
        "address": "ул. профсоюзная"}),
        ("заказ 2", {
        "in_stock": False,
        "paid": True,
        "address": "ул. минская"}),

        ("заказ 3", {
        "in_stock": True,
        "paid": False,
        "address": "ул. наметкина"}),
    ]

    for title, order in orders:
        print(f"{title}")
        result = stock.handle(order)
        if result == False:
            print("заказ отклонен")

    print("\niterator (каталог)")

    catalog = Catalog()
    catalog.add_product("книга", 500)
    catalog.add_product("тетрадь", 50)
    catalog.add_product("комплект ручек", 200)
    catalog.add_product("cтеплер", 300)
    catalog.add_product("рюкзак", 400)

    print("все товары:")
    it = catalog.get_iterator()
    while it.has_next():
        p = it.next()
        print(f"{p['name']} {p['price']} руб")

