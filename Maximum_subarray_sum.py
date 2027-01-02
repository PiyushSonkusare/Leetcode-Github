#Brute force Approach
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
max_sum = float('-inf')
start = 0
end = 0

for i in range(len(nums)):
    current_sum = 0
    for j in range(i, len(nums)):
        current_sum += nums[j]
        if current_sum > max_sum:
            max_sum = current_sum
            start = i
            end = j

print(nums[start : end + 1], "\nMax Sum", max_sum)

#---------------------------------------------

#Kadane's Algorithm
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
max_sum = float('-inf')
current_sum = 0
start = 0
end = 0

for i in range(len(nums)):
    current_sum += nums[i]
    if current_sum > max_sum:
        max_sum = current_sum
        end = i
    if current_sum < 0:
        current_sum = 0
        start = i + 1

print("Max sum:", max_sum)
print("Subarray:", nums[start:end + 1])