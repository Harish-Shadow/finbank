class car:
    def __init__(self, brand, color,year):
        self.brand = brand
        self.color = color
        self.year = year
        
        self.display_info()
    def display_info(self):
        print(f"The Car brand is {self.brand}, color is {self.color}, and year is {self.year}.")
porshce=car("Porsche", "Red", 2021)
tesla=car("Tesla", "Blue", 2022)
bmw=car("BMW", "Black", 2020)
