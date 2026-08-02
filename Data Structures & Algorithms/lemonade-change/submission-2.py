class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        five = ten = 0
        for bill in bills:
            match bill:
                case 5:
                    five += 1
                case 10:
                    ten += 1
                    if five:
                        five -= 1
                    else:
                        return False
                case 20:
                    if ten and five:
                        ten -= 1
                        five -= 1
                    elif five >= 3:
                        five -= 3
                    else:
                        return False
        return True