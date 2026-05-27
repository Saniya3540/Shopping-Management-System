class Product:
    def __init__(self, pid, name, price, qty):
        self.pid = pid
        self.name = name
        self.price = price
        self.qty = qty

    def __str__(self):
        return f"{self.pid},{self.name},{self.price},{self.qty}"
