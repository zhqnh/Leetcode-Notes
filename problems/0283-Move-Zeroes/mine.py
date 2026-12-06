# 最初提交：局部重新赋值，未写回调用方的列表。
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        cnt = nums.count(0)
        nums = [x for x in nums if x != 0]
        nums = nums + [0] * cnt
