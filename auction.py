user_bid = {}
def bid_checker():
    if_user_bid = False
    while not if_user_bid:
        name = input("what's your name: ")
        bid = int(input("enter your bid price: "))
        user_bid[name] = bid
        another_name = input('is there another bider if yes enter "yes" if not enter "no"')
        if another_name == "no":
            if_user_bid = True
            #print("no more bider")
bid_checker()
print(user_bid)
highest_bidder = 0
winner = ""
for each_bidder in user_bid:
    if user_bid[each_bidder] > highest_bidder:
        highest_bidder = user_bid[each_bidder]
        winner = each_bidder
print(f"the winner is {winner} with {highest_bidder} bid")