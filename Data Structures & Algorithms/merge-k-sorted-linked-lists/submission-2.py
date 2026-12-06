# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import  heapq 
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # dummy = ListNode(0)
        # front = dummy
        # k = len(lists)

        # while True:
        #     mini = float('inf')
        #     index = -1

        #     for i in range(k):
        #         if lists[i] and lists[i].val < mini:
        #             mini = lists[i].val
        #             index = i

        #     if index == -1:
        #         break

        #     front.next = lists[index]
        #     front = front.next
        #     lists[index] = lists[index].next

        # front.next = None
        # return dummy.next

        heap = []

        dummy = ListNode(0)
        k = len(lists)
        front = dummy
        
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap,(node.val, i, node))

        while heap:
            val, i ,node = heapq.heappop(heap)
            front.next = node
            front = front.next

            node = node.next
            if node:
                heapq.heappush(heap, (node.val,i, node))
            
        return dummy.next


                    

