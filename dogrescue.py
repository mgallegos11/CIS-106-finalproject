# -*- coding: utf-8 -*-
"""
Created on Sun May 10 16:31:04 2026

@author: maria
"""

dogs = []
def addDog():
    name = input("Enter dog name: ")
    breed = input("Enter dog breed: ")
    age = int(input("Enter dog age: "))
    weight = int(input("Enter dog weight: "))

    dog = [name, breed, age, weight]

    dogs.append(dog)

    print("Dog added successfully!")

def viewDogs():
    print("\nRescue Dogs")
    print("------------------------------------------")
    print("Name\tBreed\t\t\tAge\tWeight")
    for dog in dogs:
        print(dog[0], "\t", dog[1], "\t", dog[2], "\t", dog[3])
def findDog():
    search = input("Enter dog name to search: ")
    found = False
    for dog in dogs:
        if dog[0].lower() == search.lower():

            print("Found", dog[0])
            found = True
    if found == False:
        print("Sorry, unable to find", search)
def menu():
    choice = 0
    while choice != 4:
        print("\nDog Rescue")
        print("-----------")
        print("1. Add a Dog")
        print("2. View Dogs")
        print("3. Find Dog")
        print("4. Quit")

        choice = int(input("Select a choice: "))

        if choice == 1:
            addDog()
        elif choice == 2:
            viewDogs()
        elif choice == 3:
            findDog()
        elif choice == 4:
            print("Goodbye!")
        else:
            print("Invalid choice")
def main():
    menu()
main()