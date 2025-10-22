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


def middle_node(link_list: LinkedList) -> Node:
    slow = link_list.head
    fast = slow
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


llist = LinkedList()
for i in [11, 3, 8, 9, 6, 11, 16]:
    llist.append_back(i)
print(middle_node(llist).data)
