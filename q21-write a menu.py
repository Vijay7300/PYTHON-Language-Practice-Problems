#  21.	Write a menu driven program - 1.cm to ft  2.kl to miles  3.usd to inr  4.exit

def cm_to_ft(cm):
    return cm * 0.0328084

def kl_to_miles(kl):
    return kl * 0.621371

def usd_to_inr(usd, rate=83.91):
    return usd * rate

def main():
    while True:
        print("\nMenu:")
        print("1. cm to ft")
        print("2. kl to miles")
        print("3. USD to INR")
        print("4. Exit")
        
        choice = input("Enter your choice (1/2/3/4): ")
        
        if choice == '1':
            cm = float(input("Enter length in cm: "))
            print(f"{cm} cm is equal to {cm_to_ft(cm):.4f} feet")
        
        elif choice == '2':
            kl = float(input("Enter distance in kilometers: "))
            print(f"{kl} kilometers is equal to {kl_to_miles(kl):.4f} miles")
        
        elif choice == '3':
            usd = float(input("Enter amount in USD: "))
            rate = float(input("Enter the current USD to INR exchange rate (default is 83.0): ") or 83.91)
            print(f"${usd} USD is equal to ₹{usd_to_inr(usd, rate):.2f} INR")
        
        elif choice == '4':
            print("Exiting the program. Goodbye!")
            break
        
        else:
            print("Invalid choice, please enter a valid option.")

if __name__ == "__main__":
    main()
