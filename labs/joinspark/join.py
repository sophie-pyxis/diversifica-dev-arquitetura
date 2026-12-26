sales = [[(1, 40), (2, 15)] * 20 for _ in range(3)]
shops = {1: "Centre", 2: "North"}

copied = 0
joined = []
for on_executor in sales:
    copy = dict(shops)
    copied += len(copy)
    joined += [(copy[shop], amount) for shop, amount in on_executor]
swapped = sum(map(len, sales)) + len(shops)
print(len(joined), "sales with a name, for example", joined[:2])
print(f"copy the small one: {copied} rows on the network")
print(f"split both again: up to {swapped} rows on the network")
