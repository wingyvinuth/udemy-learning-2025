def bill_split(amount,friends):
    total_amount=amount+(amount*0.2)
    divided_amount=float(total_amount/friends)
    print(divided_amount)

sub_amount=float(input('enter the bill amount: '))
no_of_friends=int(input('enter the number of friends: '))

bill_split(sub_amount,no_of_friends)