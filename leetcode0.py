class Solution:
    def addTwoNumbers(self, l1, l2):
        head = tail = None
        carry = 0
        while l1 or l2 or carry:
            carry += (l1.val if l1 else 0) + (l2.val if l2 else 0)
            node = ListNode(carry % 10)
            carry //= 10
            if not head:
                head = tail = node
            else:
                tail.next = node
                tail = node
            l1 = l1 and l1.next
            l2 = l2 and l2.next
        return head