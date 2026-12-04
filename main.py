from algorithms.bubble_sort import bubble_sort
from algorithms.merge_sort import merge_sort
from algorithms.quick_sort import quick_sort

numbers = [9, 4, 7, 2, 8, 1, 5, 6, 3]

print("Original:", numbers)
print("Bubble Sort:", bubble_sort(numbers))
print("Merge Sort:", merge_sort(numbers))
print("Quick Sort:", quick_sort(numbers))
