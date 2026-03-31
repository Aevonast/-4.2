__all__ = ['dobav', 'otchist', 'kolvo', 'elem']
import collections as cl

dq = cl.deque()


def dobav(x, pos):
    if(pos ==1 ):
        dq.append(x)
    else:
        dq.appendleft(x)

def otchist(x):
    if x==1:
        dq.clear()
    elif x==2:
        dq.popleft()
    else:
        dq.pop()

def kolvo():
    return len(dq)

def elem(x):
    if(x>= 0 and x<len(dq)):
        return dq[x]
    return -1
