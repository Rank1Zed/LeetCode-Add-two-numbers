class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        
        # Helper function to convert ListNode to a Python list
        def list_node_to_list(node):
            result_list = []
            current_node = node
            while current_node:
                result_list.append(current_node.val)
                current_node = current_node.next
            return result_list

        # Helper function to convert an integer to a ListNode
        def int_to_list_node(num):
            if num == 0:
                return ListNode(0)
            
            head = None
            for digit_char in str(num):
                new_node = ListNode(int(digit_char))
                new_node.next = head
                head = new_node
            return head

        # Convert ListNode inputs to Python lists
        l1_list = list_node_to_list(l1)
        l2_list = list_node_to_list(l2)
        
        # Your core logic using the Python lists
        l1_list.reverse()
        l2_list.reverse()

        suml1 = 0
        suml2 = 0

        for i in range(1, len(l1_list) + 1):
            if i == 1:
                suml1 += l1_list[-i]
            elif i == 2:
                suml1 += l1_list[-i] * 10
            elif i == 3:
                suml1 += l1_list[-i] * 10 ** (i - 1)
            
            if i > 3:
                suml1 += l1_list[-i] * 10 ** (i - 1)

        for i in range(1, len(l2_list) + 1):
            if i == 1:
                suml2 += l2_list[-i]
            elif i == 2:
                suml2 += l2_list[-i] * 10
            elif i == 3:
                suml2 += l2_list[-i] * 10 ** (i - 1)
            
            if i > 3:
                suml2 += l2_list[-i] * 10 ** (i - 1)

        total_sum = suml1 + suml2
        
        # Convert the integer result back to a ListNode
        return int_to_list_node(total_sum)