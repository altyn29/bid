class Bid_History:

    def __init__(self,data : dict):
        self.data = data
    #indetify the max number
    def max_val(self):
        return max(self.data.values())

    def find_user(self):
        max_bid = self.max_val()
        for key, val in self.data.items():
            if val == max_bid:
                return f"{key.title()} is the winner of this bid, the bid was {val} "


to_dict = {}
while True:
    name  = str(input("Can i know ur name "))
    amount = int(input("What is the sum u want to bid? "))

#check if the value is correct
    try:
        while True:
            if amount <= 0:
                print("Mr or Mrs please bid a valid sum")
                amount = int(input("What is the sum u want to bid? "))
            else:
                break

    except Exception as e:
        print("Unexpected error",e)
        exit()

#create a dic to add history
    to_dict[name] = amount

#asking yes or no
    while True:
        for_next = input("Is there other people that one bid behind or next to you? (yes/no) ").strip().lower()
        if for_next in ("yes", "no"):
            break
        print("Please answer yes or no.")
    if for_next == "yes":
        print("\n"*2000)

    if for_next == "no":
        break

#pass the whole dictionary
bids = Bid_History(to_dict)

print(bids.find_user())