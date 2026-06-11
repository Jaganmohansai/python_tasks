#largest element in an array
s=[3,7,1,2,7,8,44,77]
print(max(s))

#using sort function
s.sort()
print(s[-1])

#sum of all elements 
print(sum(s))

# find the largest number in the list
import heapq
print(heapq.nlargest(3,s))
  

  #to move all zeroes to end 