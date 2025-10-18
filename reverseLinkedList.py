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


def reverse_linked_list(link_list: LinkedList) -> LinkedList:
    prev = None
    current = link_list.head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    link_list.head = prev
    return link_list


llist = LinkedList()
for i in [11, 3, 8, 9, 6, 11, 16, 17]:
    llist.append_back(i)
llist.print_linked_list()
reverse_linked_list(llist)
llist.print_linked_list()
