from collections import deque as dq 
stack = dq()
stack.append(10)
stack.append(20)
stack.append(30)
stack.append(40)
stack.appendleft(50)
print(stack)
print(stack.popleft())


moving_window = dq(maxlen=3)
moving_window.extend([1, 2, 3])  # deque([1, 2, 3], maxlen=3)
moving_window.append(4)          # deque([2, 3, 4], maxlen=3) (1 is dropped)

# Rotation 
rdq = dq([1, 2, 3])
rdq.rotate(1)  # deque([3, 1, 2])

