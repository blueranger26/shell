# SJF Non-Preemptive Scheduling

n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    at = int(input(f"Enter arrival time of P{i+1}: "))
    bt = int(input(f"Enter burst time of P{i+1}: "))
    processes.append([f"P{i+1}", at, bt])

time = 0
completed = 0
done = [False] * n

finish = {}
turnaround = {}
waiting = {}

gantt = []

while completed < n:
    # Find available processes
    available = []
    for i in range(n):
        if processes[i][1] <= time and not done[i]:
            available.append(processes[i] + [i])

    if not available:
        time += 1
        continue

    # Select process with shortest burst time
    available.sort(key=lambda x: x[2])
    p, at, bt, idx = available[0]

    gantt.append(p)
    time += bt
    finish[p] = time
    turnaround[p] = time - at
    waiting[p] = turnaround[p] - bt

    done[idx] = True
    completed += 1

# Gantt Chart
print("\nGantt Chart:")
for p in gantt:
    print(f"| {p} ", end="")
print("|")

# Table
print("\nProcess\tAT\tBT\tFT\tTAT\tWT")
for p, at, bt in processes:
    print(f"{p}\t{at}\t{bt}\t{finish[p]}\t{turnaround[p]}\t{waiting[p]}")

avg_tat = sum(turnaround.values()) / n
avg_wt = sum(waiting.values()) / n

print("\nAverage Turnaround Time =", round(avg_tat, 2))
print("Average Waiting Time =", round(avg_wt, 2))
