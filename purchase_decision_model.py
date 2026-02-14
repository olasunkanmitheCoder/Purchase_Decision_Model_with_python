
# A Purchase Decision Model Using Conditional Statements in Python

# Background: A friend requested that I buy printing paper. Additionally, he wants spiral binding if it is available at a price of #300 or lower.

print('-' * 15, "Purchase Decision" ,'-' * 15 )

question = "Is there spiral binding available? (yes/no): "
response = input(question).strip().lower()

if response == 'yes':
    print("Ask how much?")
    
    price = input("Enter price: ").strip()

    try:   
        price = int(price)
        if price <= 300:
            print(f"{price} is fair. Good! Bring printing paper and spiral binding.")
        else:
            print("Too Expensive!, Bring me printing paper only.")
    except Exception:    
            print("Invalid price entered!")
        
elif response == 'no':
    print("Bring me printing paper only.")
    
else:
    print("Please enter only 'yes' or 'no'.")


