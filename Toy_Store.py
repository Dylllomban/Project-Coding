# Author: Dylan Lomban
print ("===============Toys Store================")

print ("\nChoose type of toys")
print ("\n 1. Plushies             (Rp. 30.000/pcs)")
print ("\n 2. Slime                (Rp. 22.000/pcs)")
print ("\n 3. Hot Wheels           (Rp. 15.000/pcs)")
print ("\n 4. 3D Pen               (Rp. 38.900/pcs)")
print ("\n 5. Lego                 (Rp. 50.000/pcs)")

Choose = input("\n\n\nChoose Type Of Toys (1/2/3/4/5) or type the name: ")
if Choose == "1" or Choose == "Plushies":
    Type = "Plushies"
    Price = 30000
elif Choose == "2" or Choose == "Slime":
    Type = "Slime"
    Price = 22000
elif Choose == "3" or Choose == "Hot Wheels":
    Type = "Hot Wheels"
    Price = 15000
elif Choose == "4" or Choose == "3D Pen": 
    Type = "3D Pen"
    Price = 38000
elif Choose == "5" or Choose == "Lego":
    Type = "Lego"
    Price = 50000
else : print("\nInvalid Choice")

input_nominal = input("\n\n\nEnter nominal money for purchase (Rp): ")
nominal = float(input_nominal)
Change = int(nominal- Price)

print ("\n\n\n=================Receipt=================")
print ("\nType Of Toys:", Type)
print (f"\nTotal Money : Rp: {nominal}")
print (f"\nPrice/pcs  : Rp: {Price}")
print (f"\nYour Change is : Rp: {Change}")
print ("\n=====Thank You For Shopping In Our Store=====")


