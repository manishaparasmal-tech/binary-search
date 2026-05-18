# List of employee IDs
employee_ids = [1001, 1005, 1010, 1015, 1020, 1025]

# Target employee ID
target = 1015

# Binary Search Function
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# Function call
result = binary_search(employee_ids, target)

# Output
if result != -1:
    print("Employee found at index", result)
else:
    print("Employee not found")