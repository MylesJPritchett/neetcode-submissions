# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        count = 1
        curr = head

        while curr.next:
            curr = curr.next
            count += 1
            print(count)
        
        curr = head

        if count == n:
            return head.next

        for i in range(0, (count-n)-1):
            curr = curr.next

      
        curr.next = curr.next.next
        

        return head

        