# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head :
            return None 
        dummy = ListNode()
        dummy.next = head 

        last = dummy
        count =0 
        while last and count <n:
            last = last.next
            count = count+1

        front = dummy
        while last and last.next:
            last = last.next
            front = front.next

        front.next = front.next.next

        return dummy.next

