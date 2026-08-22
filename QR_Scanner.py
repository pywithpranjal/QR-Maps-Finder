import qrcode 

choice=input("Enter your choice: ")
print("Petrol Pumps near me: 1")
print("Schools near me: 2")
print("Restaurant near me: 3")
print("Banks near me: 4")

choice=input("Enter your choice: ")

if choice=="1":
    
    data = "https://www.google.com/maps/search/petrol+pumps+near+me"
    
elif choice=="2":

    data= "https://www.google.com/maps/search/school+near+me"
    
elif choice=="3":

    data= "https://www.google.com/maps/search/restaurant+near+me"

elif choice=="4":

    data= "https://www.google.com/maps/search/bank+near+me"
else:
    print("Try again")

img = qrcode.make(data)


img.save("google_maps_qr.png")

print("QR Code generated successfully!")