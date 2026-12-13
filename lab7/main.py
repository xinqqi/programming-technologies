from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship, declarative_base, sessionmaker

Base = declarative_base()



# models
class Category(Base):
    __tablename__ = 'category'
    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)

    products = relationship('Product', back_populates = 'category', cascade = 'all, delete-orphan')

    def __repr__(self):
        return (f"категория ({self.id}, '{self.name}') ")

class Product(Base):
    __tablename__ = 'product'
    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)
    price = Column(Float, nullable = False)
    category_id = Column(Integer, ForeignKey('category.id'))
    category = relationship('Category', back_populates = 'products')

    def __repr__(self):
        return (f"продукт ({self.id}, '{self.name}', '{self.price}') ")



# подключение к базе
engine = create_engine("postgresql+psycopg2://username:password@localhost/mydb")
Base.metadata.create_all(engine)

Session = sessionmaker(bind = engine)
session = Session()



# crud
def clear_db():
    session.query(Product).delete()
    session.query(Category).delete()
    session.commit()
    print("\nбаза очищена")

def create_data():
    print("\nсоздание категорий и продуктов")

    electronics = Category(name = "электроника")
    furniture = Category(name = "мебель")
    session.add_all([electronics, furniture])
    session.commit()
    print(f"создана категория: {electronics}")
    print(f"создана категория: {furniture}")

    phone = Product(name = "телефон", price = 50000, category = electronics)
    laptop = Product(name = "ноут", price = 100000, category = electronics)
    tv = Product(name="телек", price=300000, category=electronics)
    sofa = Product(name = "диван", price = 10000, category = furniture)
    closet = Product(name = "шкаф", price = 5000, category = furniture)

    session.add_all([phone, laptop, tv, sofa, closet])
    session.commit()
    print("создано 5 продуктов")

def read_by_category(category_name):
    print(f"\nчтение категории {category_name}")

    category = session.query(Category).filter_by(name = category_name).first()
    if category is None:
        print("категория не найдена")
        return

    print(f"в категории {len(category.products)} продукта:")
    for p in category.products:
        print(f"{p.name}: {p.price} руб")

def update_category(product_name, new_category_name):
    print(f"смена категории у продукта {product_name} на {new_category_name}")

    product = session.query(Product).filter_by(name = product_name).first()
    new_category = session.query(Category).filter_by(name = new_category_name).first()

    if product is None or new_category is None:
        print("продукт или категория не найдены")
        return

    old_category = product.category.name
    product.category = new_category
    session.commit()
    print(f"{product.name} был в {old_category}. теперь он в {new_category.name}")

def delete_category(category_name):
    print(f"удаляем категорию {category_name} и ее продукты")

    category = session.query(Category).filter_by(name = category_name).first()
    if category is None:
        print("категория не найдена")
        return

    products_count = len(category.products)
    session.delete(category)
    session.commit()
    print(f"удалена категория {category_name} и {products_count} продукта")



if __name__ == "__main__":
    clear_db()
    create_data()

    read_by_category("электроника")
    read_by_category("мебель")

    update_category("телек","мебель")
    read_by_category("электроника")
    read_by_category("мебель")

    delete_category("электроника")
    read_by_category("электроника")
    read_by_category("мебель")

    session.close()