# FIFO Page Replacement Algorithm

pages = list(map(int, input("Enter page reference string: ").split()))
frames = int(input("Enter number of frames: "))

memory = []
page_faults = 0
index = 0

print("\nPage\tFrames\t\tFault")
print("--------------------------------")

for page in pages:
    if page not in memory:
        page_faults += 1
        if len(memory) < frames:
            memory.append(page)
        else:
            memory[index] = page
            index = (index + 1) % frames
        fault = "Yes"
    else:
        fault = "No"

    print(f"{page}\t{memory}\t\t{fault}")

print("\nTotal Page Faults =", page_faults)
