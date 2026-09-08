# Remove the first node and return the new head.
# Time: O(1)
# Space: O(1)
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def delete_head(head):
  current = head
  head = current.next

  return head.data

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

print(delete_head(head))