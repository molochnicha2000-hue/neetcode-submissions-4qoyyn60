# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def get(cur, k):
            while cur and k > 0:
                k -= 1
                cur = cur.next
            return cur
        
        ans = ListNode(0, head)
        group_prev = ans
        while True:
            kth = get(group_prev, k)
            if not kth:
                break
            groupnxt = kth.next

            prev, cur = kth.next, group_prev.next
            while cur != groupnxt:
                tmp = cur.next
                cur.next = prev
                prev = cur
                cur = tmp

            tmp = group_prev.next
            group_prev.next = kth
            group_prev = tmp
        return ans.next

