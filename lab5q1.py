class Book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price
    def display_info(self):
        print(f"Title: {self.title}\nAuthor: {self.author}\nPrice: {self.price}")
    def update_price(self):
        np=int(input("Enter new price: "))
        self.price=np
        print("Updated successfully!")
o1=Book("Physics","Khem Raj Deuja",850)
o1.display_info()
o1.update_price()
print("Updated info:")
o1.display_info()