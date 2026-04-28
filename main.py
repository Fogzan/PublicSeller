import requests
import time
import os
from dotenv import load_dotenv
from pymongo import MongoClient, errors
from fastapi import FastAPI, HTTPException, UploadFile, File, Response
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List
from bson import ObjectId 
from pathlib import Path
import uuid
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from io import BytesIO
from urllib.parse import quote

load_dotenv()

# работа с БД
# client = MongoClient("mongodb://mongodb:27017/")
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client['db_ozon']
collection_api_info = db['ozon_api']
collection_products_info = db['products_info']
collection_warehouse = db["warehouse"]

# Поставки
db_supplies = client['db_ozon_supplies']
collection_supplies = db_supplies['supplies']
collection_supplies_products = db_supplies['supplies_products']
# История поставок
collection_supplies_history = db_supplies['supplies_history']
collection_supplies_products_history = db_supplies['supplies_products_history']


def get_ozon_orders(url, api_key, client_id, type, product_id=0):
    headers = {
        "Client-Id": client_id,
        "Api-Key": api_key,
        "Content-Type": "application/json"
    }
    if type == "get_all_products":
        data = {
            "filter": {
                "visibility": "ALL"
            },
            "last_id": "",
            "limit": 1000
        }
    elif type == "get_info_product":
        if product_id == 0:
            print(f"Ошибка, неизвестный id продукта: {product_id}")
            return None
        data = {
            "product_id": [
                str(product_id)
            ]
        }
    else:
        print(f"Ошибка, неизвестный тип действий: {type}")
        return None
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Ошибка: {response.status_code}")
        return None

def add_api_ozon(name, client_id, api_key):
    item = {
        "name": name,
        "client_id": client_id,
        "api_key": api_key,
    }
    result = collection_api_info.insert_one(item)
    return result.acknowledged

def load_api_ozon(name_shop):
    if name_shop:
        return collection_api_info.find({"name_shop": name_shop}, {"_id": 0})
    else:
        return collection_api_info.find({}, {"_id": 0})



def add_product_to_db(name_shop, name, images, product_id, 
                    offer_id, sku, stock, reserved, stock_fbs, reserved_fbs):
    """
    Добавляет или обновляет товар в БД.
    Если товар с такими name_shop, product_id, offer_id и sku уже существует,
    обновляет его данные. Если нет - создает новую запись.
    
    Возвращает True при успешном выполнении операции.
    """
    new_item = {
        "name_shop": name_shop,
        "name": name,
        "images": images,
        "product_id": product_id,
        "offer_id": offer_id,
        "sku": sku,
        "stock": stock,
        "reserved": reserved,
        "barcode": "",  # Изменить на штрих код ссылка
        "reserved_fbs": reserved_fbs
    }

    update_item = {
        "name": name,
        "images": images,
        "product_id": product_id,
        "offer_id": offer_id,
        "sku": sku,
        "stock": stock,
        "reserved": reserved,
        "reserved_fbs": reserved_fbs
    }
    
    try:
        # Пытаемся обновить существующую запис

        if collection_products_info.count_documents({
                "name_shop": name_shop,
                "product_id": product_id,
                "offer_id": offer_id,
                "sku": sku }):
            result = collection_products_info.update_one(
            {
                "name_shop": name_shop,
                "product_id": product_id,
                "offer_id": offer_id,
                "sku": sku
            },
            {
                "$set": update_item
            })
            return result.acknowledged
        else:
            result = collection_products_info.insert_one(new_item)
        
        # Возвращаем True если была обновлена существующая или создана новая запись
            return result.acknowledged
    
    except errors.PyMongoError as e:
        # Логируем ошибку (в реальном проекте лучше использовать logging)
        print(f"Error in add_product_to_db: {str(e)}")
        return False



# Получение всей продукции
url_get_all_products = "https://api-seller.ozon.ru/v3/product/list"

# Получение информации о продукции
url_get_info_product = "https://api-seller.ozon.ru/v3/product/info/list"


def update_products_db(name_shop_for_request = None): 
    try:
        api_ozon = load_api_ozon(name_shop_for_request)
        for item_api in api_ozon:
            name_shop = item_api["name"]
            ozon_orders = get_ozon_orders(url_get_all_products, item_api["api_key"], item_api["client_id"], "get_all_products")
            # print(ozon_orders)
            if not ozon_orders["result"]["items"]:
                return True
            product_list = ozon_orders["result"]["items"]
            for item_product in product_list:
                product_id = item_product["product_id"]
                offer_id = item_product["offer_id"]
                product_info = get_ozon_orders(url_get_info_product, item_api["api_key"], item_api["client_id"], "get_info_product", product_id)
                # print(product_info)
                if not product_info["items"]:
                    return True
                name = product_info["items"][0]["name"]
                images = product_info["items"][0]["primary_image"][0]
                sku = product_info["items"][0]["sources"][0]["sku"]
                stock = 0
                reserved = 0
                stock_fbs = 0
                reserved_fbs = 0
                if product_info["items"][0]["stocks"]["has_stock"] == True:
                    stocks_all = product_info["items"][0]["stocks"]["stocks"]
                    for item in stocks_all:
                        if item["source"] == "fbo":
                            stock = item["present"]
                            reserved = item["reserved"]
                        if item["source"] == "fbs":
                            stock_fbs = item["present"]
                            reserved_fbs = item["reserved"]
                add_product_to_db(name_shop, name, images, product_id, offer_id, sku, stock, reserved, stock_fbs, reserved_fbs)
                # print(f" Название: {name},\n Изображение: {images},\n Артикул: {sku},\n Остатки на складе в озон: {stock},\n id: {product_id},\n offer: {offer_id},\n Зарезервировано: {reserved}")
                # print("-"*40)
        return True
    except:
        return False


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Модели Pydantic
class ApiKey(BaseModel):
    name: str
    client_id: str
    api_key: str

class DeleteApiKeyRequest(BaseModel):
    name: str  # ID документа в MongoDB

class Product(BaseModel):
    name_shop: str
    name: str
    images: str
    product_id: int
    offer_id: str
    sku: int
    stock: int
    reserved: int
    barcode: str = None
    reserved_fbs: int

class ShopName(BaseModel):
    name: str

# 1. Добавить API ключ в БД
@app.post("/api_keys/", response_model=dict)
def add_api_key(api_key: ApiKey):
    try:
        # Проверка уникальности name
        if collection_api_info.find_one({"name": api_key.name}):
            raise HTTPException(status_code=400, detail="Name must be unique")
        
        result = add_api_ozon(api_key.name, api_key.client_id, api_key.api_key)
        return {"status": True}
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))

# 2. Удалить API ключ из БД по ID
@app.delete("/api_keys/", response_model=dict)
def delete_api_key(request: DeleteApiKeyRequest):
    
    result = collection_api_info.delete_one({"name": request.name})
    result_product = collection_products_info.delete_many({"name_shop": request.name})

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="API key not found")
    
    return {"status": True, "deleted_count": result.deleted_count, "delete_count_product": result_product.deleted_count}

# 5. Получить товары магазина
@app.get("/products/{name_shop}/", response_model=List[Product])
def get_products_by_shop(name_shop: str):
    if not update_products_db():
        raise HTTPException(status_code=500, detail="Failed to update products data")

    products = list(collection_products_info.find({"name_shop": name_shop}))
    if not products:
        raise HTTPException(status_code=404, detail="No products found for this shop")
    return products

# 5. Получить товары магазина
@app.get("/products-fast/{name_shop}/", response_model=List[Product])
def get_products_by_shop(name_shop: str):
    
    products = list(collection_products_info.find({"name_shop": name_shop}))
    if not products:
        raise HTTPException(status_code=404, detail="No products found for this shop")
    return products

# 6. Получить товары
@app.get("/products/", response_model=List[Product])
def get_all_products():
    if not update_products_db():
        raise HTTPException(status_code=500, detail="Failed to update products data")

    products = list(collection_products_info.find({}))
    if not products:
        raise HTTPException(status_code=404, detail="No products found")
    return products

# 7. Получить названия магазинов
@app.get("/shops/", response_model=List[ShopName])
def get_all_shop_names():
    try:
        shops = list(collection_api_info.find({}, {"name": 1, "_id": 0}))
        if not shops:
            raise HTTPException(status_code=404, detail="No shops found")
        return shops
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))

# Добавление пути штрихкода
@app.put("/products/{product_id}/barcode/", response_model=dict)
async def add_or_update_barcode(product_id: int, file: UploadFile):
    try:
        if not file.filename.endswith(".pdf"):
            raise HTTPException(400, detail="Only PDF files are allowed")
        
        # Генерируем уникальное имя файла
        file_ext = file.filename.split(".")[-1]
        filename = f"{uuid.uuid4()}.{file_ext}"
        barcode_path = os.path.join(UPLOAD_DIR_BARECODE, filename)
        
        # Сохраняем файл
        with open(barcode_path, "wb") as buffer:
            buffer.write(await file.read())
            

        # Обновляем документ
        result = collection_products_info.update_one(
            {"product_id": product_id},
            {"$set": {"barcode": f"barcode/{filename}"}}
        )
        
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")
        
        return {
            "status": True,
            "modified_count": result.modified_count,
            "message": "Barcode updated successfully",
            "barcode_path": f"barcode/{filename}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/reserved-fbs/", response_model=List[Product])
def get_all_reserved_fbs():
    if not update_products_db():
        raise HTTPException(status_code=500, detail="Failed to update products data")

    products = list(collection_products_info.find({"reserved_fbs": {"$ne": 0}}).sort({"name_shop": 1}))
    if not products:
        raise HTTPException(status_code=404, detail="No products found")
    return products

@app.get("/reserved-fbs-fast/", response_model=List[Product])
def get_all_reserved_fbs():
    products = list(collection_products_info.find({"reserved_fbs": {"$ne": 0}}).sort({"name_shop": 1}))
    if not products:
        raise HTTPException(status_code=404, detail="No products found")
    return products

@app.get("/reserved-fbs/{name_shop}/", response_model=List[Product])
def get_products_by_shop(name_shop: str):
    if not update_products_db():
        raise HTTPException(status_code=500, detail="Failed to update products data")

    products = list(collection_products_info.find({"$and": [
            {"name_shop": name_shop}, 
            {"reserved_fbs": {"$ne": 0}}
    ]}))
    if not products:
        raise HTTPException(status_code=404, detail="No products found for this shop")
    return products

@app.get("/reserved-fbs-fast/{name_shop}/", response_model=List[Product])
def get_products_by_shop(name_shop: str):
    products = list(collection_products_info.find({"$and": [
            {"name_shop": name_shop}, 
            {"reserved_fbs": {"$ne": 0}}
    ]}))
    if not products:
        raise HTTPException(status_code=404, detail="No products found for this shop")
    return products


class WarehouseItem(BaseModel):
    _id: str
    name: str
    image_path: str
    quantity: int
    min_quantity: int
    blanks: int
    defective: int

@app.post("/upload-image/")
async def upload_image(file: UploadFile = File(...)):
    try:
        # Проверяем, что файл - изображение
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Генерируем уникальное имя файла
        file_ext = file.filename.split(".")[-1]
        filename = f"{uuid.uuid4()}.{file_ext}"
        file_path = os.path.join(UPLOAD_DIR, filename)
        
        # Сохраняем файл
        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())
        
        return {
            "status": "success",
            "image_path": f"uploads/{filename}"  # Относительный путь
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/warehouse/")
async def add_warehouse_item(
    name: str,
    quantity: int,
    min_quantity: int,
    image: UploadFile = File(None) 
):
    image_path = None
    
    if image:
        # Загружаем изображение
        upload_result = await upload_image(image)
        image_path = upload_result["image_path"]
    else:
        raise HTTPException(status_code=404, detail="No have images")
    
    item = {
        "name": name,
        "image_path": image_path,
        "quantity": quantity,
        "min_quantity": min_quantity,
        "blanks": 0,
        "defective": 0
    }
    
    # Сохраняем в MongoDB
    result = collection_warehouse.insert_one(item)
    
    return {
        "status": "success",
        "item_id": str(result.inserted_id),
        "image_url": f"/static/{image_path}" if image_path else None
    }

@app.get("/warehouse/")
def get_all_warehouse_items():
    try:
        items = list()
        result_db = collection_warehouse.find({})
        for item in result_db:
            item["_id"] = str(item["_id"])
            items.append(item)

        if not items:
            raise HTTPException(status_code=404, detail="No items found in warehouse")
        return items
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/warehouse/{item_id}/", response_model=dict)
def delete_warehouse_item(item_id: str):
    try:
        object_id = ObjectId(item_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")
    
    # Сначала получаем элемент, чтобы узнать путь к изображению
    item = collection_warehouse.find_one({"_id": object_id})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # Удаляем изображение если оно есть
    if item.get("image_path"):
        try:
            os.remove(f"static/{item['image_path']}")
        except Exception as e:
            print(f"Error deleting image: {str(e)}")
    
    # Удаляем элемент из базы
    result = collection_warehouse.delete_one({"_id": object_id})
    
    return {
        "status": "success",
        "deleted_count": result.deleted_count,
        "message": "Item deleted successfully"
    }

class WarehouseUpdate(BaseModel):
    name: str = None
    quantity: int = None
    min_quantity: int = None

@app.put("/warehouse/{item_id}/")
def update_warehouse_item(
    item_id: str,
    update_data: WarehouseUpdate
):
    try:
        object_id = ObjectId(item_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")
    
    # Проверяем существование элемента
    if not collection_warehouse.find_one({"_id": object_id}):
        raise HTTPException(status_code=404, detail="Item not found")
    
    # Проверка на отрицательные значения
    if update_data.quantity is not None and update_data.quantity < 0:
        raise HTTPException(status_code=400, detail="Quantity cannot be negative")
    if update_data.min_quantity is not None and update_data.min_quantity < 0:
        raise HTTPException(status_code=400, detail="Min quantity cannot be negative")
    
    # Обновляем только переданные поля
    update_values = {k: v for k, v in dict(update_data).items() if v is not None}
    
    if update_values:
        collection_warehouse.update_one(
            {"_id": object_id},
            {"$set": update_values}
        )
    
    # Возвращаем обновленный элемент
    updated_item = collection_warehouse.find_one({"_id": object_id})
    updated_item["_id"] = str(updated_item["_id"])
    print(updated_item)

    return updated_item

class QuantityUpdate(BaseModel):
    amount: int

@app.post("/warehouse/{item_id}/add-quantity/", response_model=WarehouseItem)
def add_quantity(
    item_id: str,
    quantity_update: QuantityUpdate
):
    try:
        object_id = ObjectId(item_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")

    # Проверяем существование элемента
    item = collection_warehouse.find_one({"_id": object_id})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    # Обновляем количество
    result = collection_warehouse.update_one(
        {"_id": object_id},
        {"$inc": {"quantity": quantity_update.amount}}
    )

    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update quantity")

    # Возвращаем обновленный элемент
    updated_item = collection_warehouse.find_one({"_id": object_id})
    return updated_item

@app.post("/warehouse/{item_id}/remove-quantity/", response_model=WarehouseItem)
def remove_quantity(
    item_id: str,
    quantity_update: QuantityUpdate
):
    try:
        object_id = ObjectId(item_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")

    # Проверяем существование элемента
    item = collection_warehouse.find_one({"_id": object_id})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    # Проверяем, чтобы количество не стало отрицательным
    new_quantity = item["quantity"] - quantity_update.amount
    if new_quantity < 0:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot remove {quantity_update.amount} items. Only {item['quantity']} available"
        )

    # Обновляем количество
    result = collection_warehouse.update_one(
        {"_id": object_id},
        {"$inc": {"quantity": -quantity_update.amount}}
    )

    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update quantity")

    # Возвращаем обновленный элемент
    updated_item = collection_warehouse.find_one({"_id": object_id})
    return updated_item


@app.post("/warehouse/{item_id}/add-blanks/", response_model=WarehouseItem)
def add_blanks(
    item_id: str,
    for_update: QuantityUpdate
):
    try:
        object_id = ObjectId(item_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")

    # Проверяем существование элемента
    item = collection_warehouse.find_one({"_id": object_id})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    # Проверяем, не будет ли отрицательным итоговое количество
    new_quantity = item["quantity"] - for_update.amount
    if new_quantity < 0:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot add {for_update.amount} items to blanks. Only {item['quantity']} available"
        )

    # Обновляем количество
    result = collection_warehouse.update_one(
        {"_id": object_id},
        {"$inc": {"quantity": -for_update.amount}}
    )

    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update quantity")

    # Обновляем количество
    result = collection_warehouse.update_one(
        {"_id": object_id},
        {"$inc": {"blanks": for_update.amount}}
    )

    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update blanks")

    # Возвращаем обновленный элемент
    updated_item = collection_warehouse.find_one({"_id": object_id})
    return updated_item

@app.post("/warehouse/{item_id}/zeroing-blanks/", response_model=WarehouseItem)
def zeroing_blanks(
    item_id: str
):
    try:
        object_id = ObjectId(item_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")

    # Проверяем существование элемента
    item = collection_warehouse.find_one({"_id": object_id})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")


    # Обновляем количество
    result = collection_warehouse.update_one(
        {"_id": object_id},
        {"$set": {"blanks": 0}}
    )

    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to zeroing blanks")

    # Возвращаем обновленный элемент
    updated_item = collection_warehouse.find_one({"_id": object_id})
    return updated_item

@app.post("/warehouse/{item_id}/add-defective/", response_model=WarehouseItem)
def add_defective(
    item_id: str,
    defective_update: QuantityUpdate
):
    try:
        object_id = ObjectId(item_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")

    # Проверяем существование элемента
    item = collection_warehouse.find_one({"_id": object_id})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    # Обновляем количество
    result = collection_warehouse.update_one(
        {"_id": object_id},
        {"$inc": {"defective": defective_update.amount}}
    )

    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update defective")

    # Возвращаем обновленный элемент
    updated_item = collection_warehouse.find_one({"_id": object_id})
    return updated_item

@app.post("/warehouse/{item_id}/remove-defective/", response_model=WarehouseItem)
def remove_defective(
    item_id: str,
    defective_update: QuantityUpdate
):
    try:
        object_id = ObjectId(item_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")

    # Проверяем существование элемента
    item = collection_warehouse.find_one({"_id": object_id})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    # Проверяем, чтобы количество не стало отрицательным
    new_quantity = item["defective"] - defective_update.amount
    if new_quantity < 0:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot remove {defective_update.amount} items. Only {item['defective']} available"
        )

    # Обновляем количество
    result = collection_warehouse.update_one(
        {"_id": object_id},
        {"$inc": {"defective": -defective_update.amount}}
    )

    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update defective")

    # Возвращаем обновленный элемент
    updated_item = collection_warehouse.find_one({"_id": object_id})
    return updated_item

# Отчеты:
@app.post("/warehouse/export-to-excel/")
def export_exel():
    try:
        # Получаем все данные из коллекции warehouse
        items = list(collection_warehouse.find({}, {'_id': 0}))
        
        if not items:
            raise HTTPException(status_code=404, detail="No data found in warehouse")
        
        # Создаем DataFrame из данных
        df = pd.DataFrame(items)
        df = df.rename(columns={
            'name': 'Наименование',
            'quantity': 'Количество',
            'defective': 'Брак'
        })
        df = df.drop(columns=['image_path', 'min_quantity', 'blanks'], errors='ignore')

        # Создаем Excel файл в памяти
        output = BytesIO()
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            df.to_excel(writer, index=False, sheet_name='Отчёт')
            
            # Настраиваем ширину столбцов
            worksheet = writer.sheets['Отчёт']
            worksheet.set_column('A:A', 30)  # Наименование
            worksheet.set_column('B:B', 20)  # Количество
            worksheet.set_column('C:C', 15)  # Брак
        
        output.seek(0)
        
        # Формируем название файла с текущей датой
        filename = f"Отчет_о_товаре_склада_офис_{datetime.now().strftime('%d.%m.%Y')}.xlsx"
        encoded_filename = quote(filename)

        headers={
            "Content-Disposition": f"attachment; filename=\"{encoded_filename}\"; filename*=UTF-8''{encoded_filename}"
        }
        
        return Response(
            content=output.getvalue(),
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers=headers
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==============================
#           ПОСТАВКИ 
# ==============================

class Supply(BaseModel):
    name: str
    created_at: datetime = None
    completed: bool = False

class SupplyProduct(BaseModel):
    supply_id: str
    product_id: str
    required_quantity: int
    ready_quantity: int = 0

class SupplyProductUpdate(BaseModel):
    required_quantity: int

class SupplyProductQuantity(BaseModel):
    amount: int



@app.post("/supplies/", response_model=dict, tags=["Supplies"])
def add_supply(supply: Supply):
    try:
        supply_data = dict(supply)
        supply_data["created_at"] = datetime.now()
        supply_data["completed"] = False
        
        result = collection_supplies.insert_one(supply_data)
        
        return {
            "status": True,
            "supply_id": str(result.inserted_id)
        }
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/supplies/{supply_id}/", response_model=dict, tags=["Supplies"])
def delete_supply(supply_id: str):
    try:
        object_id = ObjectId(supply_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")
    
    # Удаляем поставку и связанные продукты
    supply_result = collection_supplies.delete_one({"_id": object_id})
    products_result = collection_supplies_products.delete_many({"supply_id": supply_id})
    
    if supply_result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Supply not found")
    
    return {
        "status": True,
        "deleted_supply": supply_result.deleted_count,
        "deleted_products": products_result.deleted_count
    }


@app.post("/supplies/products/", response_model=dict, tags=["Supplies"])
def add_product_to_supply(supply_product: SupplyProduct):
    try:
        # Проверяем существование поставки
        supply_id = supply_product.supply_id
        try:
            object_id = ObjectId(supply_id)
        except:
            raise HTTPException(status_code=400, detail="Invalid supply ID format")
        
        if not collection_supplies.find_one({"_id": object_id}):
            raise HTTPException(status_code=404, detail="Supply not found")
        
        # Проверяем существование товара на складе
        try:
            product_object_id = ObjectId(supply_product.product_id)
        except:
            raise HTTPException(status_code=400, detail="Invalid product ID format")
        
        if not collection_warehouse.find_one({"_id": product_object_id}):
            raise HTTPException(status_code=404, detail="Product not found in warehouse")
        
        # Проверяем, не добавлен ли уже этот товар в поставку !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! ИСПРАВИТЬ ПРИ НЕОБХОДИМОСТИ
        existing_product = collection_supplies_products.find_one({
            "supply_id": supply_id,
            "product_id": supply_product.product_id
        })
        
        if existing_product:
            raise HTTPException(status_code=400, detail="Product already exists in this supply")
        
        # Добавляем товар в поставку
        supply_product_data = dict(supply_product)
        
        result = collection_supplies_products.insert_one(supply_product_data)
        
        return {
            "status": True,
            "supply_product_id": str(result.inserted_id)
        }
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/supplies/products/{supply_product_id}/required-quantity/", response_model=dict, tags=["Supplies"])
def update_required_quantity(supply_product_id: str, update: SupplyProductUpdate):
    try:
        object_id = ObjectId(supply_product_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")
    
    # Проверяем существование записи
    if not collection_supplies_products.find_one({"_id": object_id}):
        raise HTTPException(status_code=404, detail="Supply product not found")
    
    # Обновляем необходимое количество
    result = collection_supplies_products.update_one(
        {"_id": object_id},
        {"$set": {"required_quantity": update.required_quantity}}
    )
    
    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update required quantity")
    
    return {"status": True}

@app.delete("/supplies/products/{supply_product_id}/", response_model=dict, tags=["Supplies"])
def delete_product_from_supply(supply_product_id: str):
    try:
        try:
            supply_object_id = ObjectId(supply_product_id)
        except:
            raise HTTPException(
                status_code=400,
                detail="Invalid supply ID format"
            )

        supply = collection_supplies_products.find_one({"_id": supply_object_id})
        if not supply:
            raise HTTPException(
                status_code=404,
                detail="Supply not found"
            )

        result = collection_supplies_products.delete_one({
            "_id": supply_object_id
        })

        if result.deleted_count == 0:
            raise HTTPException(
                status_code=404,
                detail="Product not found in this supply"
            )

        return {
            "status": True,
            "message": "Product successfully removed from supply",
            "deleted_count": result.deleted_count
        }

    except errors.PyMongoError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Database error: {str(e)}"
        )

@app.post("/supplies/products/{supply_product_id}/add-ready-quantity/", response_model=dict, tags=["Supplies"])
def add_ready_quantity(supply_product_id: str, quantity: SupplyProductQuantity):
    try:
        object_id = ObjectId(supply_product_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")
    
    # Проверяем существование записи
    supply_product = collection_supplies_products.find_one({"_id": object_id})
    if not supply_product:
        raise HTTPException(status_code=404, detail="Supply product not found")
    
    # Проверяем, не превысит ли добавление необходимое количество
    new_ready_quantity = supply_product["ready_quantity"] + quantity.amount
    if new_ready_quantity > supply_product["required_quantity"]:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot add {quantity.amount} items. Required quantity is {supply_product['required_quantity']}"
        )
    
    # Обновляем готовое количество
    result = collection_supplies_products.update_one(
        {"_id": object_id},
        {"$inc": {"ready_quantity": quantity.amount}}
    )
    
    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update ready quantity")
    
    return {"status": True}

@app.post("/supplies/products/{supply_product_id}/remove-ready-quantity/", response_model=dict, tags=["Supplies"])
def remove_ready_quantity(supply_product_id: str, quantity: SupplyProductQuantity):
    try:
        object_id = ObjectId(supply_product_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")
    
    # Проверяем существование записи
    supply_product = collection_supplies_products.find_one({"_id": object_id})
    if not supply_product:
        raise HTTPException(status_code=404, detail="Supply product not found")
    
    # Проверяем, не станет ли готовое количество отрицательным
    new_ready_quantity = supply_product["ready_quantity"] - quantity.amount
    if new_ready_quantity < 0:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot remove {quantity.amount} items. Only {supply_product['ready_quantity']} available"
        )
    
    # Обновляем готовое количество
    result = collection_supplies_products.update_one(
        {"_id": object_id},
        {"$inc": {"ready_quantity": -quantity.amount}}
    )
    
    if result.modified_count == 0:
        raise HTTPException(status_code=500, detail="Failed to update ready quantity")
    
    return {"status": True}

# Отправка поставки. Выяснить почему не работает. так как удаляется из БД данные, и одно и тож отправить нельзя!
@app.post("/supplies/{supply_id}/complete/", response_model=dict, tags=["Supplies"])
def complete_supply(supply_id: str):
    try:
        try:
            supply_object_id = ObjectId(supply_id)
        except:
            raise HTTPException(status_code=400, detail="Invalid supply ID format")
        
        # Проверяем существование поставки
        supply = collection_supplies.find_one({"_id": supply_object_id})
        if not supply:
            raise HTTPException(status_code=404, detail="Supply not found")
        
        # Получаем все товары в поставке
        supply_products = list(collection_supplies_products.find({"supply_id": supply_id}))
        
        # Проверяем, что все товары имеют ready_quantity == required_quantity
        for product in supply_products:
            if product["ready_quantity"] != product["required_quantity"]:
                raise HTTPException(
                    status_code=400,
                    detail=f"Product {product['product_id']} has ready quantity {product['ready_quantity']} but required {product['required_quantity']}"
                )
        
        for product in supply_products:
            
            # Уменьшаем количество товара на складе
            try:
                product_object_id = ObjectId(product["product_id"])
            except:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid product ID format"
                )

            # Проверяем, что на складе достаточно товара
            warehouse_item = collection_warehouse.find_one({"_id": product_object_id})
            if not warehouse_item:
                raise HTTPException(
                    status_code=400,
                    detail=f"The product in the delivery was not found in the warehouse"
                )
            
            if warehouse_item["quantity"] < product["required_quantity"]:
                raise HTTPException(
                    status_code=400,
                    detail=f"Not enough quantity for product {product['product_id']} in warehouse"
                )
            
            # Уменьшаем количество на складе
            collection_warehouse.update_one(
                {"_id": product_object_id},
                {"$inc": {"quantity": -product["required_quantity"]}}
            )

            # Сохраняем товары в историю
            product_history = product.copy()
            product_history["original_id"] = str(product_history.pop("_id"))
            product_history["supply_original_id"] = str(product_history.pop("supply_id"))
            collection_supplies_products_history.insert_one(product_history)

        # Сохраняем поставку в историю
        supply_history = supply.copy()
        supply_history["original_id"] = str(supply_history.pop("_id"))
        supply_history["completed"] = True
        supply_history["completed_at"] = datetime.now()
        collection_supplies_history.insert_one(supply_history)

        # Удаляем поставку и товары из активных
        collection_supplies.delete_one({"_id": supply_object_id})
        collection_supplies_products.delete_many({"supply_id": supply_id})
        
        return {"status": True}
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))

# Получить все активные поставки
@app.get("/supplies/", tags=["Supplies"])
def get_all_supplies():
    try:
        items = list()
        supplies = collection_supplies.find({})
        for supply in supplies:
            supply["_id"] = str(supply["_id"])
            items.append(supply)
        return items
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))

# Получить товары в поставке
@app.get("/supplies/{supply_id}/products/", tags=["Supplies"])
def get_supply_products(supply_id: str):
    try:
        items = list()
        products = collection_supplies_products.find({"supply_id": supply_id})
        for product in products:
            warehouse = collection_warehouse.find_one({"_id": ObjectId(product["product_id"])})
            product["_id"] = str(product["_id"])
            product["name"] = warehouse["name"]
            product["image_path"] = warehouse["image_path"]
            items.append(product)
        return items
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))

# Получить историю поставок
@app.get("/supplies/history/", tags=["Supplies"])
def get_supplies_history():
    try:
        items = list()
        supplies = collection_supplies_history.find()
        for supply in supplies:
            supply["_id"] = str(supply["_id"])
            items.append(supply)
        return items
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))


# Получить товары из исторической поставки
@app.get("/supplies/history/{supply_id}/products/", tags=["Supplies"])
def get_history_supply_products(supply_id: str):
    try:
        items = list()
        products = collection_supplies_products_history.find({"supply_original_id": supply_id})
        for product in products:
            product["_id"] = str(product["_id"])
            items.append(product)
        return items
    except errors.PyMongoError as e:
        raise HTTPException(status_code=500, detail=str(e))

# Получение отчета
@app.post("/supplies/export-to-excel/", tags=["Supplies"])
def export_supplies_exel():
    try:
        # Получаем все данные из коллекции supplies_history
        supplies = list(collection_supplies_history.find({}, {'_id': 0}))
        
        if not supplies:
            raise HTTPException(status_code=404, detail="No supplies data found")
        
        # Создаем список для хранения данных отчета
        report_data = []
        
        for supply in supplies:
            # Получаем сумму required_quantity для всех товаров в поставке
            total_quantity = collection_supplies_products_history.aggregate([
                {
                    "$match": {
                        "supply_original_id": supply['original_id']
                    }
                },
                {
                    "$group": {
                        "_id": None,
                        "total": {"$sum": "$required_quantity"}
                    }
                }
            ])
            
            total_quantity_result = list(total_quantity)
            total_qty = total_quantity_result[0]['total'] if total_quantity_result else 0
            
            report_data.append({
                'Название поставки': supply.get('name', ''),
                'Дата создания поставки': supply.get('created_at', ''),
                'Дата отправки поставки': supply.get('completed_at', ''),
                'Количество товара': total_qty
            })
        
        # Создаем DataFrame из данных
        df = pd.DataFrame(report_data)
        
        # Преобразуем даты в читаемый формат
        df['Дата создания поставки'] = pd.to_datetime(df['Дата создания поставки']).dt.strftime('%d.%m.%Y %H:%M')
        df['Дата отправки поставки'] = pd.to_datetime(df['Дата отправки поставки']).dt.strftime('%d.%m.%Y %H:%M')

        # Создаем Excel файл в памяти
        output = BytesIO()
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            df.to_excel(writer, index=False, sheet_name='Отчёт по поставкам')
            
            # Настраиваем ширину столбцов и формат
            worksheet = writer.sheets['Отчёт по поставкам']
            worksheet.set_column('A:A', 30)  # Название поставки
            worksheet.set_column('B:B', 25)  # Дата создания
            worksheet.set_column('C:C', 25)  # Дата отправки
            worksheet.set_column('D:D', 20)  # Количество товара
        
        output.seek(0)
        
        # Формируем название файла с текущей датой
        filename = f"Отчет_по_поставкам_{datetime.now().strftime('%d.%m.%Y')}.xlsx"
        encoded_filename = quote(filename)

        headers={
            "Content-Disposition": f"attachment; filename=\"{encoded_filename}\"; filename*=UTF-8''{encoded_filename}"
        }
        
        return Response(
            content=output.getvalue(),
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers=headers
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))





# ========================================================
# Создаем директорию для хранения изображений, если её нет
# ========================================================
UPLOAD_DIR = "static/uploads"
Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
UPLOAD_DIR_BARECODE = "static/barcode"
Path(UPLOAD_DIR_BARECODE).mkdir(parents=True, exist_ok=True)
UPLOAD_DIR_TMP = "tmp"
Path(UPLOAD_DIR_TMP).mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn

    try:
        if not update_products_db():
            print("Failed to update products data")
    except:
        print("Failed to update products data")

    uvicorn.run(app, host="0.0.0.0", port=8000)
