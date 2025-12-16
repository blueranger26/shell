# Priority Scheduling (Non-Preemptive)
# Lower priority number = higher priority

n = int(input("Enter number of processes: "))

processes = []
for i in range(n):
    at = int(input(f"Enter arrival time of P{i+1}: "))
    bt = int(input(f"Enter burst time of P{i+1}: "))
    pr = int(input(f"Enter priority of P{i+1}: "))
    processes.append([f"P{i+1}", at, bt, pr])

time = 0
completed = 0
done = [False] * n

finish = {}
turnaround = {}
waiting = {}
gantt = []

while completed < n:
    # available processes
    available = []
    for i in range(n):
        if processes[i][1] <= time and not done[i]:
            available.append(processes[i] + [i])

    if not available:
        time += 1
        continue

    # choose highest priority (lowest number)
    available.sort(key=lambda x: x[3])
    p, at, bt, pr, idx = available[0]

    gantt.append(p)
    time += bt

    finish[p] = time
    turnaround[p] = time - at
    waiting[p] = turnaround[p] - bt

    done[idx] = True
    completed += 1

# Output
print("\nGantt Chart:")
for p in gantt:
    print(f"| {p} ", end="")
print("|")

print("\nProcess\tAT\tBT\tPR\tFT\tTAT\tWT")
for p, at, bt, pr in processes:
    print(f"{p}\t{at}\t{bt}\t{pr}\t{finish[p]}\t{turnaround[p]}\t{waiting[p]}")

print("\nAverage Turnaround Time =", round(sum(turnaround.values())/n, 2))
print("Average Waiting Time =", round(sum(waiting.values())/n, 2))
