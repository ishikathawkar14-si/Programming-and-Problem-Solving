set_a_input = input("Set A: ")
set_a = set(map(int, set_a_input.split()))

set_b_input = input("Set B: ")
set_b = set(map(int, set_b_input.split()))

union_set = set_a | set_b
intersection_set = set_a & set_b
difference_set = set_a - set_b

print("Union:", union_set)
print("Intersection:", intersection_set)
print("Difference:", difference_set)

