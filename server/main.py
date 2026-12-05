from fastapi import Depends, FastAPI;
from fastapi.middleware.cors import CORSMiddleware;
from models import Product;
from database import session, engine;
import database_models;

app = FastAPI();

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
);

database_models.Base.metadata.create_all(bind=engine);

products = [
    Product(
        id=1,
        name="Product 1",
        description="Description of Product 1",
        price=10.99,
        quantity=100,
    ),
    Product(
        id=2,
        name="Product 2",
        description="Description of Product 2",
        price=19.99,
        quantity=50,
    ),
    Product(
        id=3,
        name="Product 3",
        description="Description of Product 3",
        price=5.99,
        quantity=200,
    ),
];

def get_db():
    db = session();
    try:
        yield db;
    finally:
        db.close();

def init_db():
    db = session();
    count = db.query(database_models.Product).count();
    print(f"Count of products in database: {count}");
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()));
            db.commit();
    
init_db();

@app.get('/')
def greet():
    return "Welcome to the server!"

@app.get('/products')
def get_all_products(db: session = Depends(get_db)):
    products = db.query(database_models.Product).all();
    return products;

@app.get('/products/{id}')
def get_product_by_id(id: int, db: session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first();
    if db_product:
        return db_product;
    return "Product not found!";

@app.post('/products')
def add_product(product: Product, db: session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()));
    db.commit();
    return product;

@app.put('/products/{id}')
def update_product(id: int, updated_product: Product, db: session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first();
    if db_product:
        db_product.name = updated_product.name;
        db_product.description = updated_product.description;
        db_product.price = updated_product.price;
        db_product.quantity = updated_product.quantity;
        db.commit();
        return 'Product updated successfully!';
    return "Product not found!";

@app.delete('/products/{id}')
def update_product(id: int, db: session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first();
    if db_product:
        db.delete(db_product);
        db.commit();
        return 'Product deleted successfully!';
    return "Product not found!";