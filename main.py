from customer import Customer
from product import Product
from tax_calculator import NormalTaxCalculator  # swap to ZeroTaxCalculator to show OCP
from order_service import OrderService, ConsoleNotifier, InMemoryOrderRepository

def print_order_summary(order) -> None:
    print("\n=== ORDER SUMMARY ===")
    print(f"Customer: {order.customer.name} <{order.customer.email}>")
    for item in order.items:
        print(f"- {item.product.name} x{item.quantity} @ {item.product.price} = {item.line_total()}")
    print(f"Subtotal: {order.subtotal}")
    print(f"Tax:      {order.tax}")
    print(f"Total:    {order.total}")
    print("=====================\n")

def main() -> None:
    # Demo data
    p1 = Product(name="Laptop 14\"", price=3500.00, sku="LAP-14")
    p2 = Product(name="Wireless Mouse", price=120.00, sku="MOU-01")

    customer = Customer(name="Bruno Salcedo", email="bruno@example.com")

    tax = NormalTaxCalculator(rate=0.13)        
    notifier = ConsoleNotifier()                  
    repository = InMemoryOrderRepository()       

    service = OrderService(tax, notifier, repository)

    order = service.create_order(customer, items=[(p1, 1), (p2, 2)])
    print_order_summary(order)

if __name__ == "__main__":
    main()
