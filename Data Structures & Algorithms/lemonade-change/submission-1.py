class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # since we never going to return $20 change there's no need to store the no. of $20 bill
        fiveDollarBill = tenDollarBill = 0 

        for bill in bills:
            if bill == 5:
                fiveDollarBill += 1
            
            elif bill == 10:
                tenDollarBill += 1

                if not fiveDollarBill:
                    return False
                else:
                    fiveDollarBill -= 1
            
            else: # when customer gives $20 bill i.e. a change of $15 should be provided to customer

                # to save $5 change we'll check for $10 first => Greedy Approach
                if fiveDollarBill and tenDollarBill: # should've atleast 1 $10 & $5 change (10+5 = 15)
                    fiveDollarBill -= 1
                    tenDollarBill -= 1
                elif fiveDollarBill >= 3: # 5+5+5 = 1
                    fiveDollarBill -= 3
                else:
                    return False

        return True
