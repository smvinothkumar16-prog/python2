purchase_amount=float(input('enter the pruchase amount'))
if purchase_amount >10000:
    discount= purchase_amount * 20/100
    print('discount amount:',discount)
elif 5000 < purchase_amount <= 10000:
    discount=purchase_amount * 10/100
    print('discount amount:', discount)
elif 2000 < purchase_amount <= 5000:
    discount=purchase_amount * 5/100
    print('discount amount:',discount)
else:
    print('no discount')
