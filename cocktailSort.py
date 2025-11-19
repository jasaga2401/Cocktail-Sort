def cocktail_sort(numbers):
    swapped = True
    start = 0
    end = len(numbers) - 1

    while swapped:
        swapped = False

        # Forward pass (left to right)
        for i in range(start, end):
            if numbers[i] > numbers[i + 1]:
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                swapped = True

        # If nothing moved, the list is sorted
        if not swapped:
            break

        swapped = False
        end -= 1

        # Backward pass (right to left)
        for i in range(end - 1, start - 1, -1):
            if numbers[i] > numbers[i + 1]:
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                swapped = True

        start += 1

    return numbers


# Example usage
my_list = [5, 1, 4, 2, 8, 0]
sorted_list = cocktail_sort(my_list)
print(sorted_list)
