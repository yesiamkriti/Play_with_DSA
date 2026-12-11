def selection_sort(arr):
  for i in range(0,len(arr)-1):
    min_index = i
    for j in range(i+1,len(arr)):
      if arr[min_index]>arr[j]:
        min_index = j

    arr[i],arr[min_index] = arr[min_index],arr[i]
    # print(f"{i}th index swaped with {min_index}th index then {arr}")
  return arr


def bubble_sort(arr):
  max_len = len(arr)
  for i in range(0,max_len):
    for j in range(0,max_len-1):
      if(arr[j]>arr[j+1]):
        arr[j],arr[j+1]=arr[j+1],arr[j]

    max_len-=1
    # print(arr)
  return arr    
  
def insertion_sort(arr):
  # bring at the correct position
  for i in range(1,len(arr)):
    insert_value = arr[i]
    j = i-1
    while j>=0 and arr[j]> insert_value:
      # shifting
      arr[j+1] = arr[j]
      j-=1# backward iteration
    arr[j+1] = insert_value
  return arr

def ins_sort(arr): 
  for i in range(1,len(arr)):
    for j in range(i,0,-1):#backward iteration
      if(arr[j]<arr[j-1]):
        arr[j],arr[j-1]=arr[j-1],arr[j]
  return arr
  
def merge_arr(left_arr, right_arr):
  n,m= len(left_arr),len(right_arr)
  l,r = 0,0
  result = []

  while(l<n and r<m):
    if(left_arr[l]<=right_arr[r]):
      result.append(left_arr[l])
      l+=1
    else:
      result.append(right_arr[r])
      r+=1

  if(r<m):
    while(r<m):
      result.append(right_arr[r])
      r+=1

  if(l<n):
    while(l<n):
      result.append(left_arr[l])
      l+=1
  return result
      
def merge_sort(arr):
  if(len(arr)<=1):
    return arr

  mid = len(arr)//2

  arr_left = arr[:mid]
  arr_right = arr[mid:]

  left_half = merge_sort(arr_left)
  right_half = merge_sort(arr_right)

  return merge_arr(left_half,right_half)

def partition(arr,low,high):
  pivot = arr[low]
  i,j=low,high
  while(i<j):
    while(arr[i]<=pivot and i<=high-1):
      i+=1
    while(arr[j]>=pivot and j>=low+1):
      j-=1
    if(i<j):
      arr[i],arr[j] = arr[j],arr[i]

  arr[low],arr[j] = arr[j],arr[low]
  return j
  
def quick_sort(arr,low,high):
  if(low<high):
    pivot_index = partition(arr,low,high)
    quick_sort(arr,low,pivot_index-1)
    quick_sort(arr,pivot_index+1,high)
  return arr
  
  

arr = [4,1,6,3,5,2,7,0,8,1,9]
arr2 = [4,1,6,3,5,2,7,0,8,1,9]
print(f"Actual array: {arr}")
# selection_sort(arr)
print(f"After selection sort: {selection_sort([4,1,6,3,5,2,7,0,8,1,9])}")
# bubble_sort(arr2)
print(f"After bubble sort: {bubble_sort([4,1,6,3,5,2,7,0,8,1,9])}")
print(f"After insertion sort: {ins_sort([4,1,6,3,5,2,7,0,8,1,9])}") 
print(f"After merge sort: {merge_sort([4,1,6,3,5,2,7,0,8,1,9])}")
print(f"After quick sort: {quick_sort([4,1,6,3,5,2,7,0,8,1,9], 0, 10)}")





