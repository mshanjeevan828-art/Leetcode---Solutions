class Solution(object):
    def isPalindrome(self, head):
        list_var=[]
        while head!= None:
            list_var.append(head.val)
            head = head.next
        return list_var==list_var[::-1]