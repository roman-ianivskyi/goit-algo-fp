class Node:
    """A node in a singly linked list."""

    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    """A simple singly linked list implementation."""

    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Попереднього вузла не існує.")
            return
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def delete_node(self, key: int):
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        prev.next = cur.next
        cur = None

    def search_element(self, data: int) -> Node | None:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" ")
            current = current.next
        print()


def reverse_linked_list(llist: LinkedList) -> LinkedList:
    """Invert a linked list."""
    prev = None
    current = llist.head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    llist.head = prev
    return llist


def merge_sorted_nodes(left: Node, right: Node):
    """Merge two sorted linked list nodes."""
    if not left:
        return right
    if not right:
        return left
    if left.data < right.data:
        result = left
        result.next = merge_sorted_nodes(left.next, right)
    else:
        result = right
        result.next = merge_sorted_nodes(left, right.next)
    return result


def merge_sort_linked_list(llist: LinkedList) -> LinkedList:
    """Sort a linked list using merge sort."""
    if llist.head is None or llist.head.next is None:
        return llist

    def split(head: Node):
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        middle = slow.next
        slow.next = None
        return head, middle

    def merge_sort(node):
        if node is None or node.next is None:
            return node
        left, right = split(node)
        left = merge_sort(left)
        right = merge_sort(right)
        return merge_sorted_nodes(left, right)

    llist.head = merge_sort(llist.head)
    return llist


def merge_sorted_lists(left: LinkedList, right: LinkedList) -> LinkedList:
    """Merge two sorted linked lists."""
    merged_list = LinkedList()
    merged_list.head = merge_sorted_nodes(left.head, right.head)
    return merged_list


if __name__ == "__main__":
    llist = LinkedList()

    # Вставляємо вузли в початок
    llist.insert_at_beginning(5)
    llist.insert_at_beginning(10)
    llist.insert_at_beginning(15)

    # Вставляємо вузли в кінець
    llist.insert_at_end(20)
    llist.insert_at_end(25)

    print("Зв'язний список:")
    llist.print_list()

    # 1. реверсування однозв'язного списку, змінюючи посилання між вузлами
    reversed_llist = reverse_linked_list(llist)
    print("1. Зворотній зв'язний список:", end=" ")
    reversed_llist.print_list()

    # 2. сортування однозв'язного списку за допомогою алгоритму сортування злиттям
    sorted_llist = merge_sort_linked_list(reversed_llist)
    print("2. Відсортований зв'язний список:", end=" ")
    sorted_llist.print_list()

    # 3. злиття двох відсортованих однозв'язних списків в один відсортований список
    llist2 = LinkedList()
    llist2.insert_at_end(1)
    llist2.insert_at_end(3)
    llist2.insert_at_end(5)
    llist2.insert_at_end(30)
    merged_llist = merge_sorted_lists(sorted_llist, llist2)
    print("3. Відсортований злитий зв'язний список:", end=" ")
    merged_llist.print_list()
