#Brute Force Approach
nums = [2,2,1,1,1,2,2]

for i in range(len(nums)):
    count = 0
    for j in range(len(nums)):
        if nums[i] == nums[j]:
            count += 1
    if count > len(nums) // 2:
        print(nums[i])
        break

#---------------------------------------------

#Hashmap Approach
nums = [2,2,1,1,1,2,2]
map = {}

for i in range(len(nums)):
    if nums[i] in map:
        map[nums[i]] += 1
    else:
        map[nums[i]] = 1

for key, value in map.items():
    if value > len(nums) // 2:
        print(key)
        break

#---------------------------------------------

#Moore's Voting Algorithm
nums = [2,2,1,1,1,2,2]
count = 0
candidate = None

for num in nums:
    if count == 0:
        candidate = num
    if num == candidate:
        count += 1
    else:
        count -= 1
print(candidate)