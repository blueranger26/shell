# FCFS CPU Scheduling

n = int(input("Enter number of processes: "))

process = []
arrival = []
burst = []

for i in range(n):
    process.append(f"P{i+1}")
    arrival.append(int(input(f"Enter arrival time of P{i+1}: ")))
    burst.append(int(input(f"Enter burst time of P{i+1}: ")))

# Sort processes by arrival time
processes = sorted(zip(process, arrival, burst), key=lambda x: x[1])

current_time = 0
finish = []
turnaround = []
waiting = []

print("\nGantt Chart:")
for p, at, bt in processes:
    if current_time < at:
        current_time = at
    print(f"| {p} ", end="")
    current_time += bt
    finish.append(current_time)

print("|")

# Calculate TAT and WT
for i in range(n):
    tat = finish[i] - processes[i][1]
    wt = tat - processes[i][2]
    turnaround.append(tat)
    waiting.append(wt)

# Display table
print("\nProcess\tAT\tBT\tFT\tTAT\tWT")
for i in range(n):
    p, at, bt = processes[i]
    print(f"{p}\t{at}\t{bt}\t{finish[i]}\t{turnaround[i]}\t{waiting[i]}")

print("\nAverage Turnaround Time =", sum(turnaround)/n)
print("Average Waiting Time =", sum(waiting)/n)
