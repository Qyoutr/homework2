#Вам даны начала двух отсортированных связанных списков list1 и list2.
#Объедините два списка в один отсортированный список. Список должен быть составлен путём объединения узлов из первых двух списков.
#Вернуть начало объединённого связного списка.
#Пример 1:
#Ввод: list1 = [1,2,4], list2 = [1,3,4]
#Вывод: [1,1,2,3,4,4]
#Пример 2:
#Входные данные: list1 = [], list2 = []
#Выходные данные: []
#Пример 3:
#Входные данные: list1 = [], list2 = [0]
#Выходные данные: [0]

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next
        current.next = list1 if list1 else list2
        
        return dummy.next