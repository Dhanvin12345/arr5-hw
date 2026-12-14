arr = [3, -4, 5, -2, 6, -3, 2]

max_sum = curr_sum = arr[0]
start = end = temp = 0

for i in range(1, len(arr)):
    if curr_sum < 0:
        curr_sum = arr[i]
        temp = i
    else:
        curr_sum += arr[i]

    if curr_sum > max_sum:
        max_sum = curr_sum
        start = temp
        end = i

print("Maximum Energy:", max_sum)
print("Best Subarray:", arr[start:end+1])