#dictionary = a collection of {key: value } pairs
#             ordered and changeable. No duplicates

capitals = {"USA": "Washington DC",
            "Nigeria": "Abuja",
            "Turkey": "Ankara",
            "Russia": "Moscow" }

#print(dir(capitals))
#print(help(capitals))

#print(capitals.get("USA"))

#if capitals.get("USA"):
#    print("That Capital Exists")
#else:
#   print("The Capital doesn't exist")

capitals.update({"United Kingdom": "London"})

print(capitals)