# https://leetcode.com/problems/container-with-most-water/description/
def max_area(height: list[int]) -> int:
    """
    >>> max_area([1,8,6,2,5,4,8,3,7])
    49
    >>> max_area([1,1])
    1
    >>> max_area([1,2,4,3])
    4
    >>> max_area([10,9,8,7,6,5,4,3,2,1])
    25
    """
    left_asc: list[int] = []
    for i in range(len(height)):
        if not left_asc or height[left_asc[-1]] < height[i]:
            left_asc.append(i)
    right_asc: list[int] = []
    for i in range(len(height) - 1, -1, -1):
        if not right_asc or height[right_asc[-1]] < height[i]:
            right_asc.append(i)
    left = right = max_area = 0
    while (
        left < len(left_asc)
        and right < len(right_asc)
        and (li := left_asc[left]) < (ri := right_asc[right])
    ):
        area = (ri - li) * min(height[li], height[ri])
        max_area = max(max_area, area)
        if height[li] < height[ri]:
            left += 1
        else:
            right += 1
    return max_area
