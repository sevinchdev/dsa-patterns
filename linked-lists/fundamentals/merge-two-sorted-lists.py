class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def merge_lists(list1, list2):
  dummy = Node(0)
  current = dummy 

  while list1 and list2:
    if list1.data <= list2.data:
      current.next = list1
      list1 = list1.next
    else:
      current.next = list2
      list2 = list2.next

    current = current.next

  current.next = list1 or list2
  return dummy.next

def build_lists(values):
  dummy = Node(0)
  current = dummy

  for v in values:
    current.next = Node(v)
    current = current.next

  return dummy.next


list1 = build_lists([1,3,5])
list2 = build_lists([2,4,6])

merged = merge_lists(list1, list2)

def traverse(head):
  current = head

  while current:
    print(current.data)
    current = current.next

traverse(merged)



