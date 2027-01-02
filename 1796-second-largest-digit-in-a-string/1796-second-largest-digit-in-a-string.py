class Solution:
    def secondHighest(self, s: str) -> int:
       sett = set()
       for ch in s:
            if ch.isdigit():
                sett.add(int(ch))
       if len(sett)<2:
        return -1
       return sorted(sett)[-2]