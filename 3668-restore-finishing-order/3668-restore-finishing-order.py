class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        ll = []
        for i in order:
            if i in friends:
                ll.append(i)
        return ll