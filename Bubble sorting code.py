def bubble_sort(arr):
    n = len(arr)

    # loop through all array elements
    for i in range(n):
        # last i elements are already in place
        for j in range(0, n - i - 1):
            # swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

my_list = [98,100,77,1,3,17,26]
sorted_list = bubble_sort(my_list)
print(f"sorted array: {sorted_list}")
