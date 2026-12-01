"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodes = {}
        dummy = Node(0)
        front = dummy
        head_1 = head
        while head:
            front.next = Node(head.val)
            if head not in nodes:
                nodes[head] = front.next

            head = head.next 
            front= front.next 
        while head_1:
            nodes[head_1].random = nodes.get(head_1.random)
            head_1 = head_1.next 
        return dummy.next
        

            