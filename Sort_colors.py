#Counting Sort Algorithm
nums = [2, 0, 2, 1, 1, 0]
count0 = nums.count(0)
count1 = nums.count(1)
count2 = nums.count(2)
i = 0

for i in range(count0):
    nums[i] = 0

for i in range(count0, count0 + count1):
    nums[i] = 1

for i in range(count0 + count1, len(nums)):
    nums[i] = 2

print(nums)

#---------------------------------------------

#Dutch National Flag Algorithm 
nums = [2, 0, 2, 1, 1, 0, 0, 2, 1, 0]
low = 0
mid = 0
high = len(nums) - 1

while mid <= high:
    if nums[mid] == 0:
        nums[mid], nums[low] = nums[low], nums[mid]
        low += 1
        mid += 1
    elif nums[mid] == 1:
        mid += 1
    else:
        nums[mid], nums[high] = nums[high], nums[mid]
        high -= 1

print(nums)