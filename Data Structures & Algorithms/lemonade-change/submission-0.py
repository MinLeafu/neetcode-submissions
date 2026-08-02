class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        change = defaultdict(int)
        for bill in bills:
            change[bill] += 1
            match bill:
                case 5:
                    pass
                case 10:
                    if change[5]:
                        change[5] -= 1
                    else:
                        return False
                case 20:
                    if change[10] and change[5]:
                        change[10] -= 1
                        change[5] -= 1
                    elif change[5] >= 3:
                        change[5] -= 3
                    else:
                        return False
        return True