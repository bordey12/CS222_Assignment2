import math


def main():
    print("Welcome to the hotdog helper!")
    guests = int(input("Enter the number of people attending the cookout:"))
    dogs = int(input("Enter the number of dogs per attendee:"))

    dogs_Needed = guests * dogs

    hotdog_packages = math.ceil(dogs_Needed / 10)
    bun_packages = math.ceil(dogs_Needed / 8)

    leftover_dogs = (hotdog_packages * 10) - dogs_Needed
    leftover_buns = (bun_packages * 8) - dogs_Needed

    print("Here's the details.")
    print(f"Hot dog packages: {hotdog_packages}")
    print(f"Bun packages: {bun_packages}")
    print("")
    print(f"Leftover dogs: {leftover_dogs}")
    print(f"Leftover buns: {leftover_buns}")

main()