# Given a linked list, return True if it contains a cycle

def detect_cycle(linked_list):
  slow = linked_list[0]
  fast = linked_list[0]

  while fast and fast:

    slow = slow.next
    fast = fast.next.next

    if slow == fast:
      return True
    else:
      return False

  return False

print(detect_cycle([2,-1,1,2,2]))