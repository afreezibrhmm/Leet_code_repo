def min_subarray(target,arr):
    left = 0
    curr_sum = 0
    min_len = 10**9

    for right in range(len(arr)):
        curr_sum+=arr[right]

        while curr_sum>=target:
            curr_window = right - left +1
            if curr_window < min_len:
                min_len = curr_window
            curr_sum -= arr[left]
            left += 1
        if min_len == 10**9:
            return 0
        return min_len
    
if __name__ == "__main__":
    print("Testing Dynamic Sliding Window...")
    
    assert min_subarray(7, [2, 3, 1, 2, 4, 3]) == 2, "Failed Example 1"
    assert min_subarray(4, [1, 4, 4]) == 1, "Failed Example 2"
    assert min_subarray(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0, "Failed Example 3 (Impossible)"
    
    assert min_subarray(10, [10, 2, 3]) == 1, "Failed first element match"
    assert min_subarray(5, [1, 2, 3]) == 2, "Failed exact array requirement"
    
    print("All tests passed!")