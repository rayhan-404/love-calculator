name1 = input("Your Name : ")
name2 = input("Your Pookie Name : ")

combined_name = name1+name2
lower_case = combined_name.lower()

t = lower_case.count("t")
r = lower_case.count("r")
u = lower_case.count("u")
ee = lower_case.count("e")
true = t+r+u+ee

l = lower_case.count("l")
o = lower_case.count("o")
v = lower_case.count("v")
e = lower_case.count("e")
love = l+o+v+e

result = str(true) + str(love)

print(f"Your Love Is : {result}%")
