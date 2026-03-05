# SOAL 1

class Restaurant:
    def __init__(self, restaurant_name, jenis_menu):
        self.restaurant_name = restaurant_name
        self.jenis_menu = jenis_menu

    def describe_restaurant(self):
        print(f"Nama Restaurant: {self.restaurant_name}")
        print(f"jenis Makanan: {self.jenis_menu}")

    def open_restaurant(self):
        print(f"{self.restaurant_name} BUKAAAAA SEKARANG !!!!!!")

restaurant = Restaurant("ZhyYxx Resto", "Seblak Jutek rasa Emosi")

print(f"Halooo Reastaurantku bernama {restaurant.restaurant_name}.")
print(f"Menyediakan menu {restaurant.jenis_menu}\n")

restaurant.describe_restaurant()
restaurant.open_restaurant()
