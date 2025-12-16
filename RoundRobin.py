# Round Robin CPU Scheduling

n = int(input("Enter number of processes: "))
tq = int(input("Enter time quantum: "))

processes = []
for i in range(n):
    at = int(input(f"Enter arrival time of P{i+1}: "))
    bt = int(input(f"Enter burst time of P{i+1}: "))
    processes.append({
        "pid": f"P{i+1}",
        "at": at,
        "bt": bt,
        "rt": bt   # remaining time
    })

time = 0
queue = []
gantt = []
finish = {}
completed = 0

# Sort by arrival time
processes.sort(key=lambda x: x["at"])
i = 0

while completed < n:
    # Add arrived processes to queue
    while i < n and processes[i]["at"] <= time:
        queue.append(processes[i])
        i += 1

    if not queue:
        time += 1
        continue

    current = queue.pop(0)
    exec_time = min(tq, current["rt"])

    # Execute process
    for _ in range(exec_time):
        gantt.append(current["pid"])
        time += 1

        # Add newly arrived processes
        while i < n and processes[i]["at"] <= time:
            queue.append(processes[i])
            i += 1

    current["rt"] -= exec_time

    if current["rt"] == 0:
        finish[current["pid"]] = time
        completed += 1
    else:
        queue.append(current)

# Output
print("\nGantt Chart:")
for p in gantt:
    print(f"| {p} ", end="")
print("|")

print("\nProcess\tAT\tBT\tFT\tTAT\tWT")
total_tat = total_wt = 0

for p in processes:
    tat = finish[p["pid"]] - p["at"]
    wt = tat - p["bt"]
    total_tat += tat
    total_wt += wt
    print(f"{p['pid']}\t{p['at']}\t{p['bt']}\t{finish[p['pid']]}\t{tat}\t{wt}")

print("\nAverage Turnaround Time =", round(total_tat / n, 2))
print("Average Waiting Time =", round(total_wt / n, 2))
