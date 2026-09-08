# Given a reference to node B, insert X after it.
# Time: O(1)
# Space: O(1)
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def insert_given_node(target, data):
    new_node = Node(data)

    new_node.next = target.next
    target.next = new_node

head = Node('A')
head.next = Node('B')
head.next.next = Node('C')
head.next.next.next = Node('D')

target = head.next

insert_given_node(target, 'X')

def traverse(head):
   current = head

   while current:
      print(current.data)

      current = current.next

traverse(head)



