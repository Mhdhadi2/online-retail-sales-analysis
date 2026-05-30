from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class HealthResponse(BaseModel):
    status: str
    message: str


class StatsResponse(BaseModel):
    total_revenue: float
    total_orders: int
    total_products_sold: int
    total_customers: int
    average_order_value: float
    top_country: str
    top_product: str


class ChartsResponse(BaseModel):
    monthly_revenue: List[Dict[str, Any]]
    monthly_orders: List[Dict[str, Any]]
    top_countries: List[Dict[str, Any]]
    top_products_revenue: List[Dict[str, Any]]
    top_products_quantity: List[Dict[str, Any]]
    revenue_by_hour: List[Dict[str, Any]]
    customer_type_breakdown: List[Dict[str, Any]]
    average_order_value_trend: List[Dict[str, Any]]


class TransactionFilter(BaseModel):
    country: Optional[str] = None
    month: Optional[int] = None
    product: Optional[str] = None
    customer_type: Optional[str] = None


class TransactionResponse(BaseModel):
    transactions: List[Dict[str, Any]]
    total_count: int
    filters_applied: Dict[str, Any]
