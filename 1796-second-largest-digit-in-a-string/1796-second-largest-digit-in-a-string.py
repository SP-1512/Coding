class Solution:
    def secondHighest(self, s: str) -> int:
        ll = []
        for i in s:
            if i.isdigit():
                ll.append(int(i))
        ll = list(set(ll))
        ll.sort()
        n = len(ll)
        if n >= 2:
            return ll[n-2]
        else:
            return -1