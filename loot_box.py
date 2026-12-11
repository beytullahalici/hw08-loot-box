import random
items =["Potion", "Scroll", "Gem", "Map"]
def open_box():
    item = random.choice(items)
    gold = random.randint(20,100)
    return gold , item

if __name__ == "__main__":
    print(open_box())