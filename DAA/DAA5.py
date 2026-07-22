# Function to find minimum and maximum using Divide and Conquer
def find_min_max(arr, low, high):
    # If there is only one element
    if low == high:
        return arr[low], arr[low]

    # If there are two elements
    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide the array into two halves
    mid = (low + high) // 2

    # Find min and max in left half
    left_min, left_max = find_min_max(arr, low, mid)

    # Find min and max in right half
    right_min, right_max = find_min_max(arr, mid + 1, high)

    # Combine the results
    minimum = min(left_min, right_min)
    maximum = max(left_max, right_max)

    return minimum, maximum


# -------------------------
# Driver Code
# -------------------------
arr = [45, 12, 78, 34, 89, 2, 67, 55]

minimum, maximum = find_min_max(arr, 0, len(arr) - 1)

print("Array:", arr)
print("Minimum Value:", minimum)
print("Maximum Value:", maximum)