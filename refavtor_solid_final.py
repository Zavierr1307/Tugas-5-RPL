# refactor_solid_final.py

from abc import ABC, abstractmethod
from dataclasses import dataclass
import logging

# Konfigurasi logging dasar untuk menggantikan print() di logika bisnis
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

@dataclass
class Order:
    customer_name: str
    total_price: float
    status: str = "open"

# --- ABSTRAKSI (Interfaces) ---

class PaymentProcessor(ABC):
    @abstractmethod
    def process(self, order: Order) -> bool:
        pass

class NotificationService(ABC):
    @abstractmethod
    def send(self, order: Order):
        pass

# --- IMPLEMENTASI (Plugins) ---

class CreditCardProcessor(PaymentProcessor):
    def process(self, order: Order) -> bool:
        logging.info(f"Processing Credit Card payment for {order.customer_name}...")
        return True

class QrisProcessor(PaymentProcessor):
    def process(self, order: Order) -> bool:
        logging.info(f"Processing QRIS payment for {order.customer_name}...")
        return True

class EmailNotifier(NotificationService):
    def send(self, order: Order):
        logging.info(f"Sending email notification to {order.customer_name}.")

# --- LOGIKA UTAMA (Coordinator) ---

class CheckoutService:
    def __init__(self, payment_processor: PaymentProcessor, notifier: NotificationService):
        self.payment_processor = payment_processor
        self.notifier = notifier

    def run_checkout(self, order: Order) -> bool:
        logging.info(f"Starting checkout for {order.customer_name}...")
        
        if self.payment_processor.process(order):
            order.status = "paid"
            self.notifier.send(order)
            logging.info("Checkout completed successfully.")
            return True
            
        logging.error("Checkout failed: Payment rejected.")
        return False

# --- EKSEKUSI ---

if __name__ == "__main__":
    # Inisialisasi Service
    notifier = EmailNotifier()
    
    # Skenario 1: Kartu Kredit
    order_1 = Order("Andi", 500000)
    checkout_cc = CheckoutService(CreditCardProcessor(), notifier)
    checkout_cc.run_checkout(order_1)

    print("-" * 30)

    # Skenario 2: QRIS (Membuktikan OCP: Menambah fitur tanpa ubah CheckoutService)
    order_2 = Order("Budi", 100000)
    checkout_qris = CheckoutService(QrisProcessor(), notifier)
    checkout_qris.run_checkout(order_2)