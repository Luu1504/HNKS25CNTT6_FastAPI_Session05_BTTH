from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Product Management API")

# Dữ liệu ban đầu
products = [
    {"id": 1, "name": "Keyboard", "price": 500000.0},
    {"id": 2, "name": "Mouse", "price": 300000.0}
]

# Định nghĩa Model kiểm tra dữ liệu đầu vào (POST)
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)

# API 1: Thêm sản phẩm (Tự động trả về 201 Created nếu thành công)
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    new_id = max([p["id"] for p in products], default=0) + 1
    
    new_product = {
        "id": new_id,
        "name": product.name,
        "price": product.price
    }
    
    products.append(new_product)
    return new_product

# API 2: Lấy danh sách sản phẩm
@app.get("/products")
def get_products():
    return products

# API 3: Xóa sản phẩm
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, p in enumerate(products):
        if p["id"] == product_id:
            products.pop(index)
            return {"detail": "Product deleted successfully"}
            
    # Báo lỗi 404 nếu vòng lặp chạy hết mà không tìm thấy ID
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )