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

    def make_cycle(self) -> None:
        cur_node = self.head
        while cur_node.next:
            cur_node = cur_node.next
        cur_node.next = self.head.next.next


def has_cycle(link_list: LinkedList) -> bool:
    if not link_list.head or not link_list.head.next:
        return False
    slow = link_list.head
    fast = link_list.head.next
    while slow is not fast:
        if not fast or not fast.next:
            return False
        slow = slow.next
        fast = fast.next.next
    return True


llist = LinkedList()
for i in [11, 3, 8, 9, 6, 11, 16, 17]:
    llist.append_back(i)
print(has_cycle(llist))
llist.make_cycle()
print(has_cycle(llist))
