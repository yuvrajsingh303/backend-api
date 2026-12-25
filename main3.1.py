from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ProductOrder(BaseModel):
    product_name: str
    price: int
    quantity: int


@app.post("/product")
def product(data: ProductOrder):

    total = data.price * data.quantity

    if data.quantity <= 0:
        out = "Invalid Quantity"

    elif total > 5000:
        out = "Premium Order"

    elif total >= 1000:
        out = "Standard Order"

    else:
        out = "Basic Order"

    return {
        "product": data.product_name,
        "total_price": total,
        "order_type": out
    }
