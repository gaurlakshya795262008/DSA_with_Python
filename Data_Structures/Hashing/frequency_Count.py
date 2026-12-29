order = [
    "Sandwich","Ice Cream","Burger","Pizza",
    "Ice Cream","Sandwich","Burger","Burger",
    "Ice Cream","Ice Cream","Ice Cream","Sandwich",
    "Sandwich","Pizza","Pizza","Pizza","Ice Cream",
    "Pizza","Burger","Pizza"

]

def orderFunction(orders):
    frequency = {}

    for order in orders:
        if order in frequency:
            frequency[order] = frequency[order] + 1
        else:
            frequency[order] = 1
    return frequency

orderList = orderFunction(order)
print(orderList)



