class NodeStr(object):
    def __init__(self, data: str | None) -> None:
        self.data = data
        self.next = None
        self.prev = None

class QueueStr(object):
    def __init__(self) -> None:
        self.head = NodeStr(None)
        self.tail = NodeStr(None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def push(self, value: str) -> None:
        new_node = NodeStr(value)
        new_node.next = self.head.next
        new_node.prev = self.head
        self.head.next.prev = new_node
        self.head.next = new_node
        self.size += 1

    def pop(self) -> str | None:
        if self.head.next == self.tail:
            return None
        pop_result = self.tail.prev
        self.tail.prev = pop_result.prev
        pop_result.prev.next = pop_result.next
        pop_result.next = None
        pop_result.prev = None
        self.size -= 1
        return pop_result.data

    def peek(self) -> str | None:
        if self.size == 0:
            return None
        return self.tail.prev.data


def is_subsequence_ver_queue(a: str, b:  str) -> bool:
    q = QueueStr()
    for elem in a:
        q.push(elem)
    for elem in b:
        if q.peek() == elem:
            q.pop()
    return q.size == 0

def is_subsequence_ver_pointer(a: str, b:  str) -> bool:
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            i += 1
        j += 1
    return i == len(a)

a = "abd"
b = "uabqd"
print(is_subsequence_ver_queue(a, b))
print(is_subsequence_ver_pointer(a, b))
