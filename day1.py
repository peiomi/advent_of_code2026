import sys
import math

GIZMOS = [int(x) for x in sys.stdin.read().split()]

counts = {}

for gizmo in GIZMOS:
    if gizmo not in counts:
        counts[gizmo] = 1
    counts[gizmo] += 1

sorted_counts = dict(sorted(counts.items(), key=lambda item: item [1], reverse=True)) 
nums = list(sorted_counts.keys())

first_three = nums[0:3]
last_three = nums[-3:]
print(first_three)
print(last_three)

first_prod = math.prod(first_three)
last_prod = math.prod(last_three)
print(first_prod)
print(last_prod)
