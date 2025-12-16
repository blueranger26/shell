# OPTIMAL Page Replacement Algorithm

pages = list(map(int, input("Enter page reference string: ").split()))
frames = int(input("Enter number of frames: "))

memory = []
page_faults = 0

print("\nPage\tFrames\t\tFault")
print("--------------------------------")

for i in range(len(pages)):
    page = pages[i]

    if page not in memory:
        page_faults += 1

        if len(memory) < frames:
            memory.append(page)
        else:
            # find the page with farthest next use
            future = []
            for m in memory:
                if m in pages[i+1:]:
                    future.append(pages[i+1:].index(m))
                else:
                    future.append(float('inf'))

            idx = future.index(max(future))
            memory[idx] = page

        fault = "Yes"
    else:
        fault = "No"

    print(f"{page}\t{memory}\t\t{fault}")

print("\nTotal Page Faults =", page_faults)
