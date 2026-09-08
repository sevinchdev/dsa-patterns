# Remove every node whose value is 2.

class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def remove_occurances(head):
  dummy = Node(0)
  dummy.next = head
  
  previous = dummy
  current = head

  while current:
    if current.data == 2:
      previous.next = current.next
    else:
      previous = current
    
    current = current.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(2)
head.next.next.next.next = Node(4)

remove_occurances(head)

def traverse(head):
  current = head

  while current:
    print(current.data)
    current = current.next

traverse(head)

      