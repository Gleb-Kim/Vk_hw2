class Node(object):
    def __init__ (self, data: int) -> None:
        self.data = data
        self.next = None


class LinkedList(object):
    def __init__ (self) -> None:
        self.head = None

    def append_back(self, data: int) -> None:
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


def remove_element(link_list: LinkedList, val: int) -> Node | None:
    if link_list.head is None:
        return None
    elif link_list.head.data == val:
        old_head = link_list.head # old_head на всякий случай (для ручного отвязывания эл-та)
        link_list.head = link_list.head.next
        old_head.next = None # наверное можно и без этого: питон сам бы почистил ссылку, на которую никто не ссылается
    else:
        prev = link_list.head
        cur = link_list.head.next
        while cur:
            if cur.data == val:
                prev.next = cur.next
                cur.next = None  # на всякий случай, но наверное можно и без этого (но тогда надо ставить break)
            else:
                prev = cur
            cur = cur.next
    return link_list.head


llist = LinkedList()
for i in [11, 3, 8, 9, 6, 11, 16, 17]:
    llist.append_back(i)
llist.print_linked_list()
remove_element(llist, 11)
llist.print_linked_list()
remove_element(llist, 6)
llist.print_linked_list()
