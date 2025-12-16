n = int(input("Enter number of processes: "))
m = int(input("Enter number of resource types: "))

alloc = []
maxm = []
need = []

print("Enter Allocation Matrix:")
for _ in range(n):
    alloc.append(list(map(int, input().split())))

print("Enter Maximum Matrix:")
for _ in range(n):
    maxm.append(list(map(int, input().split())))

avail = list(map(int, input("Enter Available Resources: ").split()))

for i in range(n):
    need.append([maxm[i][j] - alloc[i][j] for j in range(m)])

finish = [False] * n
safe = []

while len(safe) < n:
    found = False
    for i in range(n):
        if not finish[i] and all(need[i][j] <= avail[j] for j in range(m)):
            for j in range(m):
                avail[j] += alloc[i][j]
            safe.append(i)
            finish[i] = True
            found = True
    if not found:
        print("System is NOT in a safe state")
        exit()

print("System is in a SAFE state")
print("Safe sequence:", safe)
