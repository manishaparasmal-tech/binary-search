# Sorted list of marks
marks = [35, 42, 50, 61, 78, 85, 90]

# Target mark
target = 78

# Binary Search Function with Step Count
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, steps

# Function call
index, steps = binary_search(marks, target)

# Output
if index != -1:
    print("Marks found at index", index, ", Steps taken:", steps)
else:
    print("Marks not found")