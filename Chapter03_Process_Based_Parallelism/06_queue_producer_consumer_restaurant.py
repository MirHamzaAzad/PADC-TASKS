"""
Chapter 3 - Recipe 6: Inter-Process Communication using multiprocessing.Queue
Book Reference: Chapter03/communicating_with_queue.py

Real-World Scenario:
A busy restaurant runs a Producer-Consumer order workflow across two processes:
- `OrderCounterProducer` receives incoming food orders and places them in a
  shared `multiprocessing.Queue`.
- `KitchenChefConsumer` pulls orders in FIFO order, prepares each meal, and
  stops cleanly upon receiving the end-of-shift sentinel (`None`).
"""

import multiprocessing
import time


class OrderCounterProducer(multiprocessing.Process):
    """Producer process that accepts customer orders and enqueues them."""

    def __init__(self, order_queue, orders):
        super().__init__(name="OrderCounter")
        self.order_queue = order_queue
        self.orders = orders

    def run(self):
        for order in self.orders:
            self.order_queue.put(order)
            print(
                f"[{self.name}] Placed Order #{order['id']} "
                f"({order['dish']} for {order['customer']}) -> Queue size: {self.order_queue.qsize()}"
            )
            time.sleep(0.35)

        # Sentinel signal to notify the kitchen consumer that no more orders are coming
        self.order_queue.put(None)
        print(f"[{self.name}] Shift closed — end-of-queue signal sent.")


class KitchenChefConsumer(multiprocessing.Process):
    """Consumer process that reads orders from the queue and cooks them."""

    def __init__(self, order_queue):
        super().__init__(name="KitchenChef")
        self.order_queue = order_queue

    def run(self):
        completed = 0
        while True:
            order = self.order_queue.get()
            if order is None:
                print(f"[{self.name}] No more orders left. Total dishes prepared: {completed}")
                break

            print(
                f"  --> [{self.name}] Cooking Order #{order['id']}: "
                f"{order['dish']} for {order['customer']}..."
            )
            time.sleep(0.55)
            completed += 1
            print(
                f"  [OK] [{self.name}] Served Order #{order['id']} ({order['dish']})!"
            )


if __name__ == "__main__":
    start_time = time.time()

    incoming_orders = [
        {"id": 1, "customer": "Ali",    "dish": "Chicken Biryani"},
        {"id": 2, "customer": "Sara",   "dish": "Beef Karahi"},
        {"id": 3, "customer": "Hamza",  "dish": "Seekh Kabab Platter"},
        {"id": 4, "customer": "Ayesha", "dish": "Paneer Handi"},
        {"id": 5, "customer": "Bilal",  "dish": "Chapli Kabab"},
    ]

    queue = multiprocessing.Queue()
    producer = OrderCounterProducer(queue, incoming_orders)
    consumer = KitchenChefConsumer(queue)

    producer.start()
    consumer.start()

    producer.join()
    consumer.join()

    print(f"\nRestaurant order queue finished in {round(time.time() - start_time, 2)} seconds.")
