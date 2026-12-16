import random


nums = []
for _ in range(10):
    nums.append(random.randint(1, 50))


evens = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)

print(f"Все числа: {nums}")
print(f"Чётные: {evens}")
print(f"Чётных {len(evens)} из {len(nums)}")