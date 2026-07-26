# Partition an array around a pivot.

# Everything smaller than the pivot goes left.

# Everything greater than or equal goes right.

def partition(nums, pivot):
    left = 0
    right = len(nums) - 1

    while left < right:

        if nums[left] < pivot:
            left += 1

        elif nums[right] >= pivot:
            right -= 1

        else:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    return nums


nums = [9,12,3,5,14,10,10]
pivot = 10

print(partition(nums, pivot))