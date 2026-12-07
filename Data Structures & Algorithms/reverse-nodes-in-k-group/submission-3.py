# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        cur = head; arr = []
        while cur:
            arr.append(cur.val)
            cur = cur.next
        ans = ListNode()
        A = ans
        for i in range(0, len(arr), k):
            cur = arr[i : i + k]
            if len(cur) == k:
                cur = cur[::-1]
            for x in cur:
                ans.next = ListNode(x)
                ans = ans.next
        return A.next

