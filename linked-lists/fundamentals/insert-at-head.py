# Time: O(1)
# Space: O(1)
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def insert(head):
  new_node.next = head

  head = new_node

  return head.data

new_node = Node(10)
head = Node(20)
head.next = Node(30)
head.next.next= Node(40)

print(insert(head))