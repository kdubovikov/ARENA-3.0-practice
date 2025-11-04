def find_max_volume(nums: list[int]) -> int:
    if len(nums) == 0:
        return 0
    if len(nums) == 1:
        return nums[0]

    left = 0
    right = len(nums) - 1
    max_area = min(nums[left], nums[right]) * (len(nums) - 1)

    while True:
        if nums[left + 1] - nums[left] > nums[right - 1] - nums[right]:
            left += 1
        else:
            right -= 1

        if left >= right:
            break

        current_area = min(nums[left], nums[right]) * (right - left)
        max_area = max(current_area, max_area)

    return max_area


print(find_max_volume([1, 8, 6, 2, 5, 4, 8, 3, 7]))
