"""
LeetCode 2: Add Two Numbers
两数相加

题目描述：
给你两个非空的链表，表示两个非负的整数。它们每位数字都是按照逆序的方式存储的，
并且每个节点只能存储一位数字。

请你将两个数相加，并以相同形式返回一个表示和的链表。

你可以假设除了数字 0 之外，这两个数都不会以 0 开头。

示例 1：
输入：l1 = [2,4,3], l2 = [5,6,4]
输出：[7,0,8]
解释：342 + 465 = 807.

示例 2：
输入：l1 = [0], l2 = [0]
输出：[0]

示例 3：
输入：l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
输出：[8,9,9,9,0,0,0,1]
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        """
        解题思路：
        1. 创建一个虚拟头节点（dummy node），简化边界情况处理
        2. 使用一个变量 carry 来存储进位值
        3. 同时遍历两个链表：
           - 如果节点存在，取其值；否则视为 0
           - 计算当前位的和：sum = val1 + val2 + carry
           - 当前位的值为 sum % 10
           - 进位值为 sum // 10
        4. 继续遍历直到两个链表都遍历完且没有进位
        5. 返回虚拟头节点的下一个节点

        时间复杂度：O(max(m, n))，其中 m 和 n 分别是两个链表的长度
        空间复杂度：O(max(m, n))，新链表的长度最多为较长链表的长度 + 1
        """
        # 创建虚拟头节点
        dummy = ListNode(0)
        current = dummy
        carry = 0

        # 遍历两个链表，直到都为空且无进位
        while l1 or l2 or carry:
            # 获取当前节点的值，如果节点为空则为 0
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # 计算当前位的和
            total = val1 + val2 + carry

            # 更新进位
            carry = total // 10

            # 创建新节点存储当前位的值
            current.next = ListNode(total % 10)
            current = current.next

            # 移动到下一个节点
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next


# 辅助函数：将列表转换为链表
def list_to_linkedlist(lst):
    """将 Python 列表转换为链表"""
    if not lst:
        return None
    head = ListNode(lst[0])
    current = head
    for val in lst[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


# 辅助函数：将链表转换为列表
def linkedlist_to_list(node):
    """将链表转换为 Python 列表"""
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result


# 测试用例
if __name__ == "__main__":
    solution = Solution()

    # 测试用例 1
    l1 = list_to_linkedlist([2, 4, 3])
    l2 = list_to_linkedlist([5, 6, 4])
    result = solution.addTwoNumbers(l1, l2)
    print(f"测试用例 1: {linkedlist_to_list(result)}")  # 预期输出: [7, 0, 8]
    assert linkedlist_to_list(result) == [7, 0, 8], "测试用例 1 失败"

    # 测试用例 2
    l1 = list_to_linkedlist([0])
    l2 = list_to_linkedlist([0])
    result = solution.addTwoNumbers(l1, l2)
    print(f"测试用例 2: {linkedlist_to_list(result)}")  # 预期输出: [0]
    assert linkedlist_to_list(result) == [0], "测试用例 2 失败"

    # 测试用例 3
    l1 = list_to_linkedlist([9, 9, 9, 9, 9, 9, 9])
    l2 = list_to_linkedlist([9, 9, 9, 9])
    result = solution.addTwoNumbers(l1, l2)
    print(f"测试用例 3: {linkedlist_to_list(result)}")  # 预期输出: [8, 9, 9, 9, 0, 0, 0, 1]
    assert linkedlist_to_list(result) == [8, 9, 9, 9, 0, 0, 0, 1], "测试用例 3 失败"

    # 额外测试用例：不同长度的链表
    l1 = list_to_linkedlist([9, 9])
    l2 = list_to_linkedlist([1])
    result = solution.addTwoNumbers(l1, l2)
    print(f"测试用例 4: {linkedlist_to_list(result)}")  # 预期输出: [0, 0, 1]
    assert linkedlist_to_list(result) == [0, 0, 1], "测试用例 4 失败"

    print("\n所有测试用例通过！✓")
