def insertion_sort_with_metrics(arr):
    comparisons = 0
    shifts = 0
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break

        arr[j + 1] = key

    return arr, comparisons, shifts


def run_tests():
    test_cases = {
        "Average Case": [12, 11, 13, 5, 6],
        "Best Case (Already Sorted)": [1, 2, 3, 4, 5],
        "Worst Case (Reverse Sorted)": [5, 4, 3, 2, 1],
    }

    for name, data in test_cases.items():
        original = data.copy()
        sorted_arr, comps, shifts = insertion_sort_with_metrics(data)
        print(f"--- {name} ---")
        print(f"Original array : {original}")
        print(f"Sorted array   : {sorted_arr}")
        print(f"Comparisons    : {comps}")
        print(f"Shifts         : {shifts}\n")


if __name__ == "__main__":
    run_tests()
