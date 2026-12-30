#Brute Force Approach
# nums = [2, 7, 11, 15]
# target = 9

# for i in range(len(nums)):
#     for j in range(i + 1, len(nums)):
#         if nums[i] + nums[j] == target:
#             print("[", i,",", j, "]")
#         else:
#             continue

#---------------------------------------------


#Hash Map Approach
# nums = [2, 7, 11, 15]
# target = 9
# new_map = {}

# for i in range(len(nums)):
#     complement = target - nums[i]
#     if complement in new_map:
#         print([new_map[complement], i])
#     new_map[nums[i]] = i

    
#---------------------------------------------


#Sorting + Two Pointer Approach
nums = [15, 11, 2, 7]
target = 9
arr = []

for i in range(len(nums)):
    arr.append((nums[i], i))

arr.sort()
left = 0
right = len(nums) - 1

while left < right:
    total = arr[left][0] + arr[right][0]
    if total == target:
        print([arr[left][1], arr[right][1]])
        break
    elif total < target:
        left += 1
    else:
        right -= 1
    
