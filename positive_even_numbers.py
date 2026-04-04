numbers = [-2, 0, 4, 5, 3, 10, -8]
filter_positive_even = []

for i in numbers:
	if i % 2 == 0 and i > 0:
		filter_positive_even.append(i)
		
print(filter_positive_even)

