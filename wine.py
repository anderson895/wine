import pandas as pd
import random
import time

# Wine sorting assignment - analyzing different algorithms
# Dataset from UCI machine learning repository

def load_data():
    # reading the wine data files
    red_wine = pd.read_csv('winequality-red.csv', sep=';')
    white_wine = pd.read_csv('winequality-white.csv', sep=';')
    
    # combine both datasets together
    combined_wines = pd.concat([red_wine, white_wine])
    
    # extracting alcohol values - need unique ones only
    all_alcohol = list(combined_wines['alcohol'])
    unique_alcohol = []
    
    # find unique values manually
    for value in all_alcohol:
        if value not in unique_alcohol:
            unique_alcohol.append(value)
    
    # sort them
    unique_alcohol.sort()
    
    print("Dataset Information:")
    print("Red wines: " + str(len(red_wine)))
    print("White wines: " + str(len(white_wine)))
    print("Total wines: " + str(len(combined_wines)))
    print("Unique alcohol percentages: " + str(len(unique_alcohol)))
    print("")
    
    return unique_alcohol


# === PROBLEM 1: BUBBLE SORT ===

def basic_bubble_sort(my_list):
    # regular bubble sort that goes through everything
    # makes a copy so we don't mess up the original
    working_list = []
    for item in my_list:
        working_list.append(item)
    
    comparison_count = 0
    list_size = len(working_list)
    
    # outer loop goes through all elements
    i = 0
    while i < list_size:
        # inner loop does the comparisons
        j = 0
        while j < list_size - 1:
            comparison_count = comparison_count + 1
            
            # swap if needed
            if working_list[j] > working_list[j+1]:
                temp_val = working_list[j]
                working_list[j] = working_list[j+1]
                working_list[j+1] = temp_val
            
            j = j + 1
        
        i = i + 1
    
    return working_list, comparison_count


def better_bubble_sort(my_list):
    # improved version - stops early if already sorted
    working_list = my_list.copy()
    comparison_count = 0
    list_size = len(working_list)
    
    for i in range(list_size):
        made_swap = False
        
        # note: reduces range each time since end gets sorted
        for j in range(list_size - i - 1):
            comparison_count += 1
            
            if working_list[j] > working_list[j+1]:
                # swap using tuple unpacking
                working_list[j], working_list[j+1] = working_list[j+1], working_list[j]
                made_swap = True
        
        # if no swaps happened, we're done!
        if made_swap == False:
            break
    
    return working_list, comparison_count


def test_bubble_sort(data):
    print("=" * 55)
    print("PROBLEM 1: BUBBLE SORT")
    print("=" * 55)
    print()
    
    # testing with already sorted data
    sorted_data = data.copy()
    sorted_data.sort()
    
    print("Testing with sorted data:")
    result1, comps1 = basic_bubble_sort(sorted_data)
    print("  Basic version: " + str(comps1) + " comparisons")
    
    result2, comps2 = better_bubble_sort(sorted_data)
    print("  Better version: " + str(comps2) + " comparisons")
    
    improvement_pct = (comps1 - comps2) / comps1 * 100
    print("  Improvement: " + str(round(improvement_pct, 1)) + "%")
    print()
    
    # now test with shuffled data
    print("Testing with shuffled data:")
    shuffled_data = data.copy()
    random.shuffle(shuffled_data)
    
    result1, comps1_shuf = basic_bubble_sort(shuffled_data)
    print("  Basic version: " + str(comps1_shuf) + " comparisons")
    
    result2, comps2_shuf = better_bubble_sort(shuffled_data)
    print("  Better version: " + str(comps2_shuf) + " comparisons")
    print()
    
    # complexity analysis
    n = len(data)
    print("Time Complexity Analysis:")
    print("Dataset size n = " + str(n))
    print()
    print("Basic Bubble Sort:")
    print("  Always does same number of comparisons")
    print("  Sorted: " + str(comps1) + " comparisons")
    print("  Shuffled: " + str(comps1_shuf) + " comparisons") 
    print("  Complexity: O(n^2) always")
    print()
    print("Better Bubble Sort:")
    print("  Sorted: " + str(comps2) + " comparisons (O(n))")
    print("  Shuffled: " + str(comps2_shuf) + " comparisons (O(n^2))")
    print("  Complexity changes depending on input!")
    print()
    print("ANSWER: Does complexity change with shuffling?")
    print("  Basic: NO - always O(n^2)")
    print("  Better: YES - goes from O(n) to O(n^2)")
    print()


# === PROBLEM 2: INSERTION SORT ===

def insertion_sort(my_list):
    # makes a copy
    working_list = []
    for x in my_list:
        working_list.append(x)
    
    comp_count = 0
    
    # start from second element
    idx = 1
    while idx < len(working_list):
        current_value = working_list[idx]
        j = idx - 1
        
        # find where current_value should go
        while j >= 0:
            comp_count = comp_count + 1
            
            if working_list[j] > current_value:
                # shift element to the right
                working_list[j + 1] = working_list[j]
                j = j - 1
            else:
                # found the right spot
                break
        
        # insert the value
        working_list[j + 1] = current_value
        idx = idx + 1
    
    return working_list, comp_count


def test_insertion_sort(data):
    print("=" * 55)
    print("PROBLEM 2: INSERTION SORT") 
    print("=" * 55)
    print()
    
    # test 1: sorted data
    print("Test 1: Already sorted data")
    sorted_data = sorted(data)
    result, comparisons_sorted = insertion_sort(sorted_data)
    print("  Comparisons: " + str(comparisons_sorted))
    print()
    
    # test 2: shuffled data
    print("Test 2: Randomly shuffled data")
    shuffled_data = data.copy()
    random.shuffle(shuffled_data)
    result, comparisons_shuffled = insertion_sort(shuffled_data)
    print("  Comparisons: " + str(comparisons_shuffled))
    print()
    
    # test 3: reverse sorted
    print("Test 3: Reverse sorted data")
    reverse_data = sorted(data, reverse=True)
    result, comparisons_reverse = insertion_sort(reverse_data)
    print("  Comparisons: " + str(comparisons_reverse))
    print()
    
    # analysis
    how_many_times = comparisons_shuffled / comparisons_sorted
    
    print("Time Complexity Analysis:")
    print("  Best case (sorted): " + str(comparisons_sorted) + " = O(n)")
    print("  Average case: " + str(comparisons_shuffled) + " = O(n^2)")
    print("  Worst case (reverse): " + str(comparisons_reverse) + " = O(n^2)")
    print()
    print("  Shuffled data is " + str(round(how_many_times, 1)) + "x more comparisons!")
    print()
    print("ANSWER: Does complexity change with shuffling?")
    print("  YES! Big change")
    print("  Goes from O(n) on sorted to O(n^2) on shuffled")
    print("  Why? Insertion sort is adaptive")
    print("  It works way better when data is already sorted")
    print()


# === PROBLEM 3: MERGE SORT ===

# global variable to track merge operations
merge_count = 0

def merge_sort(my_list):
    # base case
    if len(my_list) <= 1:
        return my_list
    
    # find middle point
    middle = len(my_list) // 2
    
    # split into left and right halves
    left_half = merge_sort(my_list[:middle])
    right_half = merge_sort(my_list[middle:])
    
    # merge them back
    return merge_two_lists(left_half, right_half)


def merge_two_lists(left, right):
    global merge_count
    merge_count = merge_count + 1
    
    merged = []
    left_index = 0
    right_index = 0
    
    # merge process
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index = left_index + 1
        else:
            merged.append(right[right_index])
            right_index = right_index + 1
    
    # add remaining from left
    while left_index < len(left):
        merged.append(left[left_index])
        left_index = left_index + 1
    
    # add remaining from right
    while right_index < len(right):
        merged.append(right[right_index])
        right_index = right_index + 1
    
    return merged


def test_merge_sort(data):
    global merge_count
    
    print("=" * 55)
    print("PROBLEM 3: MERGE SORT")
    print("=" * 55)
    print()
    
    # test 1: sorted data
    print("Test 1: Sorted data")
    merge_count = 0
    sorted_data = sorted(data)
    result = merge_sort(sorted_data.copy())
    sorted_merges = merge_count
    print("  Merge operations: " + str(sorted_merges))
    print()
    
    # test 2: shuffled data (multiple trials)
    print("Test 2: Shuffled data")
    trial_results = []
    trial = 0
    while trial < 3:
        merge_count = 0
        shuffled = data.copy()
        random.shuffle(shuffled)
        result = merge_sort(shuffled)
        trial_results.append(merge_count)
        print("  Trial " + str(trial + 1) + ": " + str(merge_count) + " merges")
        trial = trial + 1
    print()
    
    # test 3: reverse sorted
    print("Test 3: Reverse sorted data")
    merge_count = 0
    reverse_data = sorted(data, reverse=True)
    result = merge_sort(reverse_data)
    reverse_merges = merge_count
    print("  Merge operations: " + str(reverse_merges))
    print()
    
    # analysis
    n = len(data)
    print("Analysis:")
    print("  All tests gave: " + str(sorted_merges) + " merge operations")
    print("  Expected: n-1 = " + str(n-1))
    print()
    print("ANSWER: Does merge count change with shuffling?")
    print("  NO! Always the same")
    print("  All inputs: " + str(sorted_merges) + " merge operations")
    print()
    print("  Why? Structure only depends on array size")
    print("  Merge sort always divides at the middle")
    print("  Doesn't look at actual values to decide")
    print("  So same tree structure = same merge count")
    print()


# === PROBLEM 4: QUICK SORT ===

class CompCounter:
    # simple class to keep track of comparisons
    def __init__(self):
        self.count = 0


def quicksort_first_pivot(my_list, start_idx, end_idx, counter):
    # quicksort using first element as pivot
    if start_idx < end_idx:
        partition_idx = partition_first(my_list, start_idx, end_idx, counter)
        
        # recursively sort left and right
        quicksort_first_pivot(my_list, start_idx, partition_idx - 1, counter)
        quicksort_first_pivot(my_list, partition_idx + 1, end_idx, counter)


def partition_first(my_list, start_idx, end_idx, counter):
    pivot_value = my_list[start_idx]
    i = start_idx + 1
    
    j = start_idx + 1
    while j <= end_idx:
        counter.count = counter.count + 1
        
        if my_list[j] < pivot_value:
            my_list[i], my_list[j] = my_list[j], my_list[i]
            i = i + 1
        
        j = j + 1
    
    my_list[start_idx], my_list[i - 1] = my_list[i - 1], my_list[start_idx]
    return i - 1


def quicksort_last_pivot(my_list, start_idx, end_idx, counter):
    # quicksort using last element as pivot
    if start_idx < end_idx:
        partition_idx = partition_last(my_list, start_idx, end_idx, counter)
        
        quicksort_last_pivot(my_list, start_idx, partition_idx - 1, counter)
        quicksort_last_pivot(my_list, partition_idx + 1, end_idx, counter)


def partition_last(my_list, start_idx, end_idx, counter):
    pivot_value = my_list[end_idx]
    i = start_idx - 1
    
    for j in range(start_idx, end_idx):
        counter.count += 1
        
        if my_list[j] < pivot_value:
            i += 1
            my_list[i], my_list[j] = my_list[j], my_list[i]
    
    my_list[i + 1], my_list[end_idx] = my_list[end_idx], my_list[i + 1]
    return i + 1


def quicksort_random_pivot(my_list, start_idx, end_idx, counter):
    # quicksort using random element as pivot
    if start_idx < end_idx:
        partition_idx = partition_random(my_list, start_idx, end_idx, counter)
        
        quicksort_random_pivot(my_list, start_idx, partition_idx - 1, counter)
        quicksort_random_pivot(my_list, partition_idx + 1, end_idx, counter)


def partition_random(my_list, start_idx, end_idx, counter):
    # pick random index between start and end
    random_index = random.randint(start_idx, end_idx)
    
    # swap random element with last element
    my_list[random_index], my_list[end_idx] = my_list[end_idx], my_list[random_index]
    
    # now use last element partition
    pivot_value = my_list[end_idx]
    i = start_idx - 1
    
    for j in range(start_idx, end_idx):
        counter.count = counter.count + 1
        
        if my_list[j] < pivot_value:
            i = i + 1
            my_list[i], my_list[j] = my_list[j], my_list[i]
    
    my_list[i + 1], my_list[end_idx] = my_list[end_idx], my_list[i + 1]
    return i + 1


def test_quicksort(data):
    print("=" * 55)
    print("PROBLEM 4: QUICK SORT")
    print("=" * 55)
    print()
    
    n = len(data)
    
    # test with sorted data first
    print("Test 1: Sorted data")
    sorted_data = sorted(data)
    
    # first pivot
    counter = CompCounter()
    test_list = sorted_data.copy()
    quicksort_first_pivot(test_list, 0, len(test_list) - 1, counter)
    first_sorted = counter.count
    print("  First element pivot: " + str(first_sorted))
    
    # last pivot
    counter = CompCounter()
    test_list = sorted_data.copy()
    quicksort_last_pivot(test_list, 0, len(test_list) - 1, counter)
    last_sorted = counter.count
    print("  Last element pivot: " + str(last_sorted))
    
    # random pivot
    counter = CompCounter()
    test_list = sorted_data.copy()
    quicksort_random_pivot(test_list, 0, len(test_list) - 1, counter)
    random_sorted = counter.count
    print("  Random element pivot: " + str(random_sorted))
    print()
    
    # test with shuffled data - do 3 trials
    print("Test 2: Shuffled data (3 trials each)")
    
    first_results = []
    last_results = []
    random_results = []
    
    trial_num = 0
    while trial_num < 3:
        shuffled = data.copy()
        random.shuffle(shuffled)
        
        # first pivot
        counter = CompCounter()
        test_list = shuffled.copy()
        quicksort_first_pivot(test_list, 0, len(test_list) - 1, counter)
        first_results.append(counter.count)
        
        # last pivot
        counter = CompCounter()
        test_list = shuffled.copy()
        quicksort_last_pivot(test_list, 0, len(test_list) - 1, counter)
        last_results.append(counter.count)
        
        # random pivot
        counter = CompCounter()
        test_list = shuffled.copy()
        quicksort_random_pivot(test_list, 0, len(test_list) - 1, counter)
        random_results.append(counter.count)
        
        trial_num = trial_num + 1
    
    # calculate averages
    avg_first = sum(first_results) // 3
    avg_last = sum(last_results) // 3
    avg_random = sum(random_results) // 3
    
    print("  First pivot results: " + str(first_results))
    print("    Average: " + str(avg_first))
    
    print("  Last pivot results: " + str(last_results))
    print("    Average: " + str(avg_last))
    
    print("  Random pivot results: " + str(random_results))
    print("    Average: " + str(avg_random))
    print()
    
    # answer the questions
    print("QUESTION A: Do comparisons change with pivot strategy?")
    print("  YES! Huge difference")
    print("  On sorted data:")
    print("    First/last pivot: " + str(first_sorted) + " (O(n^2) - bad)")
    print("    Random pivot: " + str(random_sorted) + " (O(n log n) - good)")
    print()
    
    print("QUESTION B: Which pivot strategy works best?")
    print("  RANDOM PIVOT is the best!")
    print()
    print("  Why?")
    print("  1. Consistent on sorted and shuffled data")
    print("  2. Avoids worst case O(n^2)")
    print("  3. Our wine data is already sorted")
    print("  4. First/last pivot would be terrible on our data")
    print("  5. Random gives around " + str(avg_random) + " comparisons")
    print()


# MAIN EXECUTION
if __name__ == "__main__":
    print("Wine Quality Dataset - Sorting Analysis")
    print()
    
    # load the wine data
    wine_alcohol_data = load_data()
    
    # set random seed so results are reproducible
    random.seed(42)
    
    # run all 4 problems
    test_bubble_sort(wine_alcohol_data)
    test_insertion_sort(wine_alcohol_data)
    test_merge_sort(wine_alcohol_data)
    test_quicksort(wine_alcohol_data)
    
    print("=" * 55)
    print("ANALYSIS COMPLETE")
    print("=" * 55)
    print()
    print("Summary:")
    print("- Bubble sort: Basic always O(n^2), improved can be O(n)")
    print("- Insertion sort: O(n) to O(n^2) depending on input")
    print("- Merge sort: Always O(n log n), consistent")
    print("- Quick sort: Random pivot best for this dataset")
    print()