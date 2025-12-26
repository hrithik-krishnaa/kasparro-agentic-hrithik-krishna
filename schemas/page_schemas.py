from pydantic import BaseModel
from typing import List, Dict

class Question(BaseModel):
    category: str
    question: str

class FAQItem(BaseModel):
    question: str
    answer: str

class FAQPage(BaseModel):
    faqs: List[FAQItem]

class ProductPage(BaseModel):
    product_name: str
    benefits: List[str]
    usage: str
    safety: str
    price: int

class ComparisonPage(BaseModel):
    product_a: Dict
    product_b: Dict
