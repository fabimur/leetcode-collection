class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head

        if head.val == head.next.val:
            repeated = head.val
            while head is not None and head.val == repeated:
                head = head.next
            
            return self.deleteDuplicates(head)

        head.next = self.deleteDuplicates(head.next)
        return head

        
