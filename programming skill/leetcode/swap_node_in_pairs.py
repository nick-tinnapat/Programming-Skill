class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    
    @staticmethod
    def print_linked_list(head):
        result = []
        while head:
            result.append(head.val)
            head = head.next
        return result
    
    def swapPairs(self, head: ListNode) -> ListNode:
        if not head or head is None or head.next is None:
            return head
        
        start_node = head.next
        node = head
        prev_node = None
        
        while True:
            next_node = node.next
            node.next = next_node.next
            next_node.next = node
            
            if prev_node is None:
                prev_node = node
            else:
                prev_node.next = next_node 
                prev_node = node
                
            node = node.next
    
            if node is None or not node.next:
                break
        
        return start_node
        
        # preview node
        # answer = self.print_linked_list(start_node)
        # return answer
            

head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
# head = ListNode()
solution = Solution()
new_head = solution.swapPairs(head)