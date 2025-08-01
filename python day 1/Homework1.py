# Take the input from the user and find an array of positive integers and a target sum S, check whether a contiguous subarray exists that adds up to the sum S.

def find_subarray_with_sum(arr, target):
    start = 0
    current_sum = 0

    for i in range(len(arr)):
        current_sum += arr[i]

        while current_sum > target and start < i:
            current_sum -= arr[start]
            start += 1

        if current_sum == target:
            print("Subarray found:", arr[start:i + 1])
            return

    print("No subarray found.")

arr = list(map(int, input("Enter the array Elemenst Give Space : ").split()))
target = int(input("Enter the Sum u want to find in an array : "))
find_subarray_with_sum(arr, target)
