def common_members(a1, a2):
    result = [x for x in a1 if x in a2]
    print(result)

arr1 = [1, 2, 3, 4, 5]
arr2 = [3, 5, 7, 9]
common_members(arr1, arr2)
