from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class InventoryItems(BaseModel):
    user_id: Optional[Union[int, float]]=None
    item_name: Optional[str]=None
    current_stock: Optional[Union[int, float]]=None
    unit: Optional[str]=None
    low_stock_threshold: Optional[Union[int, float]]=None
    is_out_of_stock: Optional[Union[int, float]]=None
    last_updated_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadInventoryItems(BaseModel):
    user_id: Optional[Union[int, float]]=None
    item_name: Optional[str]=None
    current_stock: Optional[Union[int, float]]=None
    unit: Optional[str]=None
    low_stock_threshold: Optional[Union[int, float]]=None
    is_out_of_stock: Optional[Union[int, float]]=None
    last_updated_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MenuItems(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    category: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    image_url: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    stock_linked_item_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadMenuItems(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    category: Optional[str]=None
    description: Optional[str]=None
    price: Optional[float]=None
    image_url: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    stock_linked_item_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RestaurantOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: Optional[str]=None
    items_json: Optional[str]=None
    total_value: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadRestaurantOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: Optional[str]=None
    items_json: Optional[str]=None
    total_value: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RestaurantStatus(BaseModel):
    user_id: Optional[Union[int, float]]=None
    store_status: Optional[str]=None
    accepting_orders: Optional[Union[int, float]]=None
    today_orders: Optional[Union[int, float]]=None
    today_revenue: Optional[float]=None
    pending_orders: Optional[Union[int, float]]=None
    completed_orders: Optional[Union[int, float]]=None
    cancelled_orders: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadRestaurantStatus(BaseModel):
    user_id: Optional[Union[int, float]]=None
    store_status: Optional[str]=None
    accepting_orders: Optional[Union[int, float]]=None
    today_orders: Optional[Union[int, float]]=None
    today_revenue: Optional[float]=None
    pending_orders: Optional[Union[int, float]]=None
    completed_orders: Optional[Union[int, float]]=None
    cancelled_orders: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostMenuItems(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    category: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None
    image_url: Optional[str]=None
    is_available: Optional[int]=None
    stock_linked_item_id: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMenuItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    name: Optional[str]=None
    category: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None
    image_url: Optional[str]=None
    is_available: Optional[int]=None
    stock_linked_item_id: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRestaurantOrders(BaseModel):
    user_id: Optional[int]=None
    customer_name: Optional[str]=None
    items_json: Optional[str]=None
    total_value: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRestaurantOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    customer_name: Optional[str]=None
    items_json: Optional[str]=None
    total_value: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRestaurantStatus(BaseModel):
    user_id: Optional[int]=None
    store_status: Optional[str]=None
    accepting_orders: Optional[int]=None
    today_orders: Optional[int]=None
    today_revenue: Optional[Any]=None
    pending_orders: Optional[int]=None
    completed_orders: Optional[int]=None
    cancelled_orders: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRestaurantStatusId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    store_status: Optional[str]=None
    accepting_orders: Optional[int]=None
    today_orders: Optional[int]=None
    today_revenue: Optional[Any]=None
    pending_orders: Optional[int]=None
    completed_orders: Optional[int]=None
    cancelled_orders: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostInventoryItems(BaseModel):
    user_id: Optional[int]=None
    item_name: Optional[str]=None
    current_stock: Optional[int]=None
    unit: Optional[str]=None
    low_stock_threshold: Optional[int]=None
    is_out_of_stock: Optional[int]=None
    last_updated_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInventoryItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    item_name: Optional[str]=None
    current_stock: Optional[int]=None
    unit: Optional[str]=None
    low_stock_threshold: Optional[int]=None
    is_out_of_stock: Optional[int]=None
    last_updated_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRestaurantOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_restaurant_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRestaurantOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_restaurant_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRestaurantStatusIdQueryParams(BaseModel):
    """Query parameter validation for get_restaurant_status_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRestaurantStatusIdQueryParams(BaseModel):
    """Query parameter validation for delete_restaurant_status_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInventoryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_inventory_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInventoryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_inventory_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
