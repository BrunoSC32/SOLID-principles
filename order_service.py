
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple, Protocol
from customer import Customer
from product import Product
from tax_calculator import BaseTaxCalculator


class INotifier(Protocol):
    def notify(self, to: str, message: str) -> None: ...

class IOrderRepository(Protocol):
    def save(self, order: "Order") -> None: ...

@dataclass(frozen=True)
class OrderItem:
    product: Product
    quantity: int

    def line_total(self) -> float:
        return round(self.product.price * self.quantity, 2)

@dataclass
class Order:
    customer: Customer
    items: List[OrderItem]
    subtotal: float
    tax: float
    total: float


class ConsoleNotifier:
    def notify(self, to: str, message: str) -> None:
        print(f"[NOTIFY -> {to}] {message}")

class InMemoryOrderRepository:
    def __init__(self) -> None:
        self._orders: List[Order] = []

    def save(self, order: Order) -> None:
        self._orders.append(order)

    # helper for demos/tests
    def all(self) -> List[Order]:
        return list(self._orders)


class OrderService:
    def __init__(
        self,
        tax_calculator: BaseTaxCalculator,
        notifier: INotifier,
        repository: IOrderRepository,
    ) -> None:
        self._tax = tax_calculator
        self._notifier = notifier
        self._repo = repository

    def create_order(self, customer: Customer, items: List[Tuple[Product, int]]) -> Order:
        order_items = [OrderItem(p, q) for (p, q) in items]
        subtotal = round(sum(oi.line_total() for oi in order_items), 2)
        tax = self._tax.calculate(subtotal)
        total = round(subtotal + tax, 2)

        order = Order(customer=customer, items=order_items, subtotal=subtotal, tax=tax, total=total)
        self._repo.save(order)
        self._notifier.notify(
            customer.email,
            f"Order created for {customer.name}. Subtotal: {subtotal}, Tax: {tax}, Total: {total}",
        )
        return order
