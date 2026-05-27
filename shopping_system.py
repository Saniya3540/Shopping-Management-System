from product import Product
import pickle

class ShoppingSystem:
    def __init__(self):
        try:
            fp = open("shopping.bin", "rb")
            self.products = pickle.load(fp)
            fp.close()
        except:
            self.createProducts()

    # First time jab file nahi hoti
    def createProducts(self):
        self.products = {}

    # CREATE
    def addProduct(self, pid, name, price, qty):
        if pid in self.products:
            print("Product already exists")
            return

        p = Product(pid, name, price, qty)
        self.products[pid] = p
        self.saveData()
        print("Product added successfully")

    # READ
    def showProducts(self):
        if not self.products:
            print("No products available")
            return

        print("\nID\tName\tPrice\tQty")
        for p in self.products.values():
            print(p.pid, p.name, p.price, p.qty, sep="\t")

    # UPDATE
    def updateProduct(self, pid, price, qty):
        if pid not in self.products:
            print("Product not found")
            return

        self.products[pid].price = price
        self.products[pid].qty = qty
        self.saveData()
        print("Product updated successfully")

    # DELETE
    def deleteProduct(self, pid):
        if pid not in self.products:
            print("Product not found")
            return

        del self.products[pid]
        self.saveData()
        print("Product deleted successfully")

    # SAVE to shopping.bin
    def saveData(self):
        try:
            fp = open("shopping.bin", "wb")
            pickle.dump(self.products, fp)
            fp.close()
        except:
            print("Error while saving data")
