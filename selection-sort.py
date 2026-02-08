class Solution:
  def selectionSort(self, arr):
    for i in range(len(arr)):
      min_index = i
      for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
          min_index = j
      if min_index != i:
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


if __name__ == "__main__":
  arr = [2,4,1,3,5]
  print(Solution().selectionSort(arr))