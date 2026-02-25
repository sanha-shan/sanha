n="yes"
while n=="yes":
	print("\n1.add\n2.subtract\n3.product\n4.division")
	o=int(input("Enter the operator"))
	a=int(input("Enter the first"))
	b=int(input("Enter the second"))
	if o==1:
		sum=a+b
		print("sum",sum)
	elif o==2:
		diff=a-b
		print("difference",diff)
	elif o==3:
		product=a*b
		print("product",product)
	elif o==4:
		quotient=a/b
		print("quotient=",quotient)
	else:
		print("error")
	print("do you want to continue (yes/no)")
