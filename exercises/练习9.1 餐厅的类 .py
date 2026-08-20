class Restaurant:
    def __init__(self,restaurant_name,cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"{self.restaurant_name} serves {self.cuisine_type} cuisine.")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is now open!")

restaurant_1=Restaurant('Pasta Palace', 'Italian')
print(f"The resturant name is {restaurant_1.restaurant_name}.")
print(f"The cuisine type is {restaurant_1.cuisine_type}.")

restaurant_1.describe_restaurant()
restaurant_1.open_restaurant()