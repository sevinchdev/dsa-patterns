class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def remove_duplicates_from_list(head):
  dummy = Node(0)
  dummy.next = head

  current = head

  while current and current.next:
    if current.data == current.next.data:
      current.next = current.next.next
    else:
      current = current.next


head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(2)
head.next.next.next.next = Node(3)

remove_duplicates_from_list(head)
