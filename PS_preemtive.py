# Priority Scheduling - Preemptive
# Lower number = higher priority

n = int(input("Enter number of processes: "))

processes = []
for i in range(n):
    at = int(input(f"Enter arrival time of P{i+1}: "))
    bt = int(input(f"Enter burst time of P{i+1}: "))
    pr = int(input(f"Enter priority of P{i+1}: "))
    processes.append({
        "pid": f"P{i+1}",
        "at": at,
        "bt": bt,
        "rt": bt,   # remaining time
        "pr": pr
    })

time = 0
completed = 0
finish = {}
gantt = []

while completed < n:
    # find available processes
    available = [p for p in processes if p["at"] <= time and p["rt"] > 0]

    if not available:
        time += 1
        continue

    # select highest priority (lowest number)
    current = min(available, key=lambda x: x["pr"])

    gantt.append(current["pid"])
    current["rt"] -= 1
    time += 1

    if current["rt"] == 0:
        finish[current["pid"]] = time
        completed += 1

# Calculate TAT and WT
print("\nGantt Chart:")
for p in gantt:
    print(f"| {p} ", end="")
print("|")

print("\nProcess\tAT\tBT\tPR\tFT\tTAT\tWT")

total_tat = total_wt = 0
for p in processes:
    tat = finish[p["pid"]] - p["at"]
    wt = tat - p["bt"]
    total_tat += tat
    total_wt += wt
    print(f"{p['pid']}\t{p['at']}\t{p['bt']}\t{p['pr']}\t{finish[p['pid']]}\t{tat}\t{wt}")

print("\nAverage Turnaround Time =", round(total_tat / n, 2))
print("Average Waiting Time =", round(total_wt / n, 2))
