def three_number_sum(array: list, target_sum: int) -> list:
    array.sort()

    result = []
    for i in range(0, len(array)):
        left = i + 1
        right = len(array) - 1
        while left < right:
            current_sum = array[i] + array[left] + array[right]
            if current_sum == target_sum:
                result.append([array[i], array[left], array[right]])
                left += 1
                right -= 1
            elif current_sum < target_sum:
                left += 1
            else:
                right -= 1

    return result


if __name__ == "__main__":
    assert three_number_sum([12, 3, 1, 2, -6, 5, -8, 6], 0) == [
        [-8, 2, 6],
        [-8, 3, 5],
        [-6, 1, 5],
    ]
    assert three_number_sum([1, 2, 3], 100) == []
    print("Barcha testlar o'tdi.")
