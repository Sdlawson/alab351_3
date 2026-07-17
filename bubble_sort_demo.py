# I got lots of help on this one from AI
# bubble_sort_demo.py

def bubble_sort(arr):
    n = len(arr)
    
    print(f"Starting list:  {arr}")
    print("-" * 30)
    
    # Outer loop: controls the number of passes
    for i in range(n):
        
        # Inner loop: compares adjacent elements
        # We subtract 'i' because the last 'i' elements are already sorted!
        for j in range(0, n - i - 1):
            
            # If the current element is greater than the next, swap them
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
        
        # Print the list at the end of this pass to show progress
        print(f"After pass {i + 1}:    {arr}")
        
    print("-" * 30)
    print(f"Final sorted list: {arr}")
    return arr

# 1. Use a fixed list of unsorted integers
unsorted_list = [64, 25, 12, 22, 11]

# 2. Run the algorithm
bubble_sort(unsorted_list)