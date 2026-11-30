def solution(A):
    left, right = 0, len(A) - 1
    count = 0
    last_val = None

    while left <= right:
        abs_left = abs(A[left])
        abs_right = abs(A[right])

        if abs_left >= abs_right:
            current = abs_left
            left += 1
        else:
            current = abs_right
            right -= 1

        if current != last_val:
            count += 1
            last_val = current

    return count
