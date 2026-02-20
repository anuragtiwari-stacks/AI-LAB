def get_even_numbers(arr):
    return [i for i in arr if i % 2 == 0]

nums = [1, 2, 3, 4, 5, 6]
print(get_even_numbers(nums))
