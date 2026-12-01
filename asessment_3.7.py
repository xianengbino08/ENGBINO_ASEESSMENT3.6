full_name = "XIAN NOELLE ENGBINO"

unsorted_array = []
for char in full_name.upper():
    if char.isalpha() and char not in unsorted_array:
        unsorted_array.append(char)


def bubble_sort(arr):
    sorted_arr = arr.copy()
    n = len(sorted_arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
    return sorted_arr


sorted_array = bubble_sort(unsorted_array)

print("Unsorted Array:", unsorted_array)
print("Sorted Array:  ", sorted_array)