"""
# Literally how de code is in leetcode Website

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
"""

from random import randint
from time import sleep

# How you can use in vs code the same code

def addTwoNumbers(l1, l2):

    print(f"Input: l1: {l1} l2: {l2}")
    l1.reverse()
    l2.reverse()

    suml1 = 0
    suml2 = 0

    """
     basically if l1 = [..., 2, 3, 4] then suml1 + 4, suml1 + (10 x 30), suml1 + (100 x 2) ...
     this basically sums everything that happens inside the for
    """

    for i in range(1, len(l1) + 1): 
        # Generate the quantity of zeros by the quantity of items len(l1) on l1 list
        if i == 1:
            suml1 += l1[-i]
        elif i == 2:
            suml1 += l1[-i] * 10
        if i == 3:
            suml1 += l1[-i] * 10 ** (i - 1)
        
        if i > 3:
            suml1 += l1[-i] * 10 ** (i - 1)

    for i in range(1, len(l2) + 1): 
        # The same code but for l2 list
        if i == 1:
            suml2 += l2[-i]
        elif i == 2:
            suml2 += l2[-i] * 10
        if i == 3:
            suml2 += l2[-i] * 10 ** (i - 1)
        
        if i > 3:
            suml2 += l2[-i] * 10 ** (i - 1)
    
    sleep(3)
    print('Reversed and transformed into integers:')
    sleep(1.5)
    print(f'l1: {suml1} + l2: {suml2} = {suml1 + suml2}')

# little sistem that simules the leetcode input bot
l1 = []
l2 = []
for _ in range(0, randint(0, 9)): l1.append(randint(0, 9))
for _ in range(0, randint(0, 9)): l2.append(randint(0, 9))

# call the function
addTwoNumbers(l1, l2)