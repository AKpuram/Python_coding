"Find the largest number in a list."

l = [10, 12, 85, 24]

Large = max(l)
print(Large)

"Find the second largest number in a list."

numbers = [10, 20, 40, 30, 50]

numbers.sort()
print(numbers[-2])

"Find the smallest and second smallest numbers."
numbers = [10, 20, 40, 30, 50]

s = min(numbers)
numbers.sort()
print(numbers[1])
print(s)

"Find the sum of all elements in a list."
numbers = [10, 20, 40, 30, 50]

Total = sum(numbers)
print(Total)

"Find the average of numbers in a list."

numbers = [10, 20, 40, 30, 50]

avg = sum(numbers) / len(numbers)
print(avg)

"Count the number of even and odd numbers."

numbers = [10, 20, 40, 3, 50]

even = []
odd = []

for num in numbers:
	if num % 2 == 0:
		even.append(num)
	else:
		odd.append(num)

print(len(even))
print(len(odd))

"Find the factorial of a number."
n = 10

a = 0
b = 1

for i in range(n):
    print(a, end=" ")

    a, b = b, a + b

numbers = [10, 20, 30, 20, 40, 10, 50]

unique = list(set(numbers))

print(unique)

"Find duplicate elements in a list."

numbers = [10, 20, 30, 20, 40, 10, 50]

num = []

for n in numbers:
    if n in num:
        print(n)
    else:
        num.append(n)
