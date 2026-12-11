class Solution:
    def largestSwap(self, s: str) -> str:
        chars = list(s)
        n = len(chars)
        max_idx = n - 1
        left_swap = -1
        right_swap = -1
        for i in range(n - 1, -1, -1):
            if chars[i] > chars[max_idx]:
                max_idx = i
            elif chars[i] < chars[max_idx]:
                left_swap = i
                right_swap = max_idx
        if left_swap != -1:
            chars[left_swap], chars[right_swap] = chars[right_swap], chars[left_swap]

        return "".join(chars)
