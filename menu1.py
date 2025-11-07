print("WELCOME TO ADARSH'S CANTEEN")
next_choice=True
billing_amount=0
while next_choice:
	choice=int(input("Enter1 for chip\nEnter 2 for coke\nEnter 3 for chololate\nEnter invaild choice:"))
	if choice == 1:
		quantity=int(input("Enter No of chip:"))
		price=10
		amount=quantity*price
	elif  choice==2:
		quantity=int(input("Enter No of coke :"))
		price=10
		amount=quantity*price
	elif choice==3:
		quantity=int(input("Enter No of cholocate:"))
		price=10
		amount=quantity*price
	else:
		print("invaild")
	billing_amount=billing_amount+amount+cgst+sgst
	next_choice=input("Enter Y to add other item or any a key to stop")
	if next_choice=="Y"or next_choice=="Y":
		next_choice==True
	else:
		next_choice==False

print("Bills Details")
print("Your Bill is {} inr".format(billing_amount))