class Node(object):
    def __init__ (self, data: int | float) -> None:
        self.data = data
        self.next = None


class LinkedList(object):
    def __init__ (self) -> None:
        self.head = None

    def append_back(self, data: int | float) -> None:
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        cur_node = self.head
        while cur_node.next:
            cur_node = cur_node.next
        cur_node.next = new_node

    def print_linked_list(self) -> None:
        cur_node = self.head
        output = ""
        while cur_node:
            output += str(cur_node.data)
            if cur_node.next:
                output += " -> "
            cur_node = cur_node.next
        print(output)


def merge_sorted_lists(list1: LinkedList, list2: LinkedList) -> LinkedList:
    start = Node(0)
    cur = start
    p1 = list1.head
    p2 = list2.head
    while p1 and p2:
        if p1.data <= p2.data:
            cur.next = p1
            p1 = p1.next
        else:
            cur.next = p2
            p2 = p2.next
        cur = cur.next
    if p1:
        cur.next = p1
    else:
        cur.next = p2
    result = LinkedList()
    result.head = start.next
    return result


llist1 = LinkedList()
for i in [1, 3, 9]:
    llist1.append_back(i)
llist2 = LinkedList()
for i in [2, 4, 6, 8, 10]:
    llist2.append_back(i)
merged_list = merge_sorted_lists(llist1, llist2) # по хорошему нужно передавать копии списков
merged_list.print_linked_list() # llist1 и llist2 изменились в процессе работы merge_sorted_lists
