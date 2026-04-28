bloxycola = 1
cheeseburger = 5
taco = 15
mango = 8
print("Hello! This is what we have in stock...:")
print()
print("1. Bloxy Cola: 1 TIX")
print ("2. Cheezburger: 4 TIX")
print ("3. Taco: 15 TIX")
print ("4. Mango: 8 TIX")
print()
pc = int(input("Choose one of the items by typing in the number beside it! (1-4 only): "))
print()

if pc == 1:
    print("A Bloxy Cola costs", bloxycola, ". You have 20 TIX.")
    sum1 = 20 - bloxycola
    print("Thank you for shopping at Bizville! Your change:", sum1, "TIX.")
elif pc == 2:
    print("A Cheezburger costs", cheeseburger, ". You have 20 TIX.")
    sum2 = 20 - cheeseburger
    print("Thank you for shopping at Bizville! Your change:", sum2, "TIX.")
elif pc == 3:
    print("A Taco costs", taco, ". You have 20 TIX.")
    sum3 = 20 - taco
    print("Thank you for shopping at Bizville! Your change:", sum3, "TIX.")
else:
    print("A Mango costs", mango, ". You have 20 TIX.")
    sum4 = 20 - mango
    print("Thank you for shopping at Bizville! Your change:", sum4, "TIX.")
