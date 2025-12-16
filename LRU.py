# LRU Page Replacement Algorithm

pages = list(map(int, input("Enter page reference string: ").split()))
frames = int(input("Enter number of frames: "))

memory = []
recent = []     # keeps track of recent usage
page_faults = 0

print("\nPage\tFrames\t\tFault")
print("--------------------------------")

for page in pages:
    if page not in memory:
        page_faults += 1

        if len(memory) < frames:
            memory.append(page)
        else:
            # remove least recently used page
            lru = recent.pop(0)
            memory[memory.index(lru)] = page

        fault = "Yes"
    else:
        fault = "No"
        recent.remove(page)

    recent.append(page)
    print(f"{page}\t{memory}\t\t{fault}")

print("\nTotal Page Faults =", page_faults)
