plan = """
HashAggregate(keys=[city], functions=[sum(amount)])
+- Exchange hashpartitioning(city, 200)
   +- HashAggregate(keys=[city], functions=[partial_sum(amount)])
      +- Filter (amount > 20)
         +- FileScan parquet [city,amount] PushedFilters: [GreaterThan(amount,20)]
"""
steps = [line.strip(" +-") for line in plan.strip().splitlines()]
for order, step in enumerate(reversed(steps), 1):
    print(order, step.split("(")[0].split()[0])
exchanges = sum(step.startswith("Exchange") for step in steps)
print(f"exchanges: {exchanges}, stages: {exchanges + 1}")
