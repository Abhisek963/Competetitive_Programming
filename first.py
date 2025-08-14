def find_two_items(prices, target):
    seen = set()
    for price in prices:
        complement = target - price
        if complement in seen:
            return (complement, price)
        seen.add(price)
    return None  

# Given a list of item prices and a gift card amount, find two items whose total cost equals the gift card value.

item_prices = [10, 20, 35, 50, 75]
gift_card_amount = 85
print(find_two_items(item_prices, gift_card_amount))


# Given a list of flight ticket prices, find two tickets whose combined cost matches your exact budget.

ticket_prices = [150, 100, 350, 400, 600]
budget = 550
print(find_two_items(ticket_prices, budget))

# Two friends want to split a dinner bill. Given menu item prices, find two items they can order so that their total matches the budget.

menu_prices = [120, 80, 250, 200, 50]
dinner_budget = 200
print(find_two_items(menu_prices, dinner_budget))