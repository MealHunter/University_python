#用list模拟堆栈和队列
stack=[3,4,5]
stack.append(6)
stack.append(7)
print(stack)

print(stack.pop())
print(stack)

print(stack.pop())
print(stack.pop())
print(stack)


queue=["Eric","John","Michael"]
queue.append("Terry")
queue.append("Graham")
print(queue.pop(0))
print(queue.pop(0))
print(queue)