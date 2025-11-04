def search_rotated_array(nums: list[int], target: int) -> int:
    if not nums:
        return -1
    if len(nums) == 1:
        return 0 if target == nums[0] else -1

    def search(pivot: int, nums: list[int], pivot_index: int) -> int | None:
        if nums[pivot] == target:
            return pivot_index

        left, right = nums[:pivot], nums[pivot + 1 :]
        left_sorted = left[0] <= left[-1]
        right_sorted = right[0] <= right[-1]
        left_pivot, right_pivot = len(left) // 2, len(right) // 2

        if left_sorted and left[0] <= target <= left[-1]:
            return search(left_pivot, left, pivot_index - left_pivot)
        elif right_sorted and right[0] <= target <= right[-1]:
            return search(right_pivot, right, pivot_index + right_pivot)
        elif not left_sorted:
            return search(left_pivot, left, pivot_index - left_pivot)
        elif not right_sorted:
            return search(right_pivot, right, pivot_index + right_pivot)

    result = search(len(nums) // 2, nums, len(nums) // 2)
    return result if result is not None else -1


print(search_rotated_array(nums=[4, 5, 6, 7, 0, 1, 2], target=0))
