def two_sum(nums, target):
  hashmap = {}

  for i, n in enumerate(nums):
    difference = target - n
    if difference in hashmap:
      return [hashmap[difference], i]
    hashmap[n] = i
      
    
    
    
  
      
  
  
    # Return [i, j] with nums[i] + nums[j] == target and i < j.
  


print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
