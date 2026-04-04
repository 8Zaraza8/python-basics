#first solution
n = int(input())

for i in range(1, n + 1):
	for j in range(1, n + 1):
		if j == 1:
			print()	
		print(i * j, end='\t')

#second solution
n = int(input())

for i in range(1, n + 1):
	for j in range(1, n + 1):	
		print(i * j, end='\t')
	print()

