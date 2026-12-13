freq=dict()
nums= [5,6,7,7,1,9,111,1,1,5,1,1]
for i in range (0,len(nums)):
    freq[nums[i]]=freq.get(nums[i],0)+1

print(freq)