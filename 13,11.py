# def Del(n,m):
#     return n%m == 0
#
# def F(x,A):
#     return Del(108,A) and ((not(Del(x,A))) <= ((Del(x,42)) <= (not(Del(x,68)))))
#
#
# for A in range(1,1000):
#     if all(F(x,A) for x in range(1,10000)):
#         print(A)

#
# def F(x,y,A):
#     return (3*y + 2*x != 130) or (3*x > A) or (2*y > A)
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1,1000) for y in range(1,1000)):
#         print(A)

#
# def F(x,y,A):
#     return ((x - 30 < A) and (15 - y < A)) or (x*(y+3) > 60)
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1,1000) for y in  range(1,1000)):
#         print(A)
#
# def Del(m,n):
#     return m%n == 0
#
# def F(x,A):
#     return (Del(130, A)) and (((not(Del(x,A))) and (Del(x,38))) <= (not(Del(x, 78))))
#
# for A  in range(1,1000):
#     if all(F(x,A) for x in range(1,10000)):
#         print(A)

# def F(x,y,A):
#     return (4*y + 3*x != 65) or (x>A) or (3*y > A)
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1,1000) for y in range(1,1000)):
#         print(A)


# def F(x,A):
#     return (((x&13 != 0) or (x&39 == 0)) <= (x&13 != 0)) or ((x&A == 0) and (x&13 == 0))
#
# for A in range(1,1000):
#     if all(F(x,A) for x in range(1,1000)):
#         print(A)

# def F(p,q,a,x):
#
#     return ((x in a) <= (x in p)) and ((x in q) <= (not(x in a)))
#
# p = [2,4,6,8,10,12,14,16,18,20]
# q = [int(i) for i in range(5,51,5)]
#
# a = []
#
# for x in set(p+q):
#     if not(F(p,q,a,x)):
#         a.append(x)
# print(len(a))

# def Del(n,m):
#     return n%m == 0
#
# def F(x,b,A):
#     return not((Del(x,12)) and (x in b) and (not(Del(x,A))))
#
# B = [int(i) for i in range(70,81)]
#
# count_ = 0
# for A in range(1,1000):
#     if all(F(x,B,A) for x in range(1,1000)):
#         count_ +=1
# print(count_)
#

# def F(x,A,p,q):
#     return ((x in A) <= (x in p)) or (x in q)
#
# P = [i for i in range(43,50)]
# Q = [i for i in range(44,54)]
# A = []
#
# for z in range(43,54):
#     if all(F(x,A,P,Q) for x in range(1,1000)):
#         A.append(z)
# print(len(A))

# def Del(n,m):
#     return n%m == 0
#
# def F(x,A):
#     return (Del(A,35)) and (Del(730, x) <= ( (not(Del(A,x))) <= (not(Del(110,x)))))
#
# for A in range(1,1000):
#     if all(F(x,A) for x in range(1,1000)):
#         print(A)

# def Del(m,n):
#     return m%n == 0
#
# def F(x,A):
#     return ((Del(x,A)) and (A<10)) or ((not(Del(x,44))) and (not(Del(x,99))) and (A<10))
#
# for A in range(1,1000):
#     if all(F(x, A) for x in range(1,1000)):
#         print(A)
# count_ = 0
#
# def F(x,y,A):
#     return ((x>8) <= (x*x +3*x >= A)) and ((y**2 +5*y > A) <= (y>=4))
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1000) for y in range(1000)):
#         count_ +=1
#
# print(count_)
#
# def F(x,A):
#     return (x&49 != 0) <= ((x&33 == 0) <= (x&A != 0))
#
# for A in range(10000):
#     if all(F(x,A) for x in range(1,1000)):
#         print(A)

#
# def F(x,p,a,q):
#     return ((x in p) and (not(x in a))) <= (not(x in q))
#
# P = [int(i) for i in range(10,26)]
# Q = [int(i) for i in range(28,41)]
#
# A = []
#
# for z in range(10,41):
#     if all(F(x,P,Q,A) for x in range(1,1000)):
#         print(A)
#
# p = [int(i) for i in range(25,39)]
# q = [int(i) for i in range(39,45)]
# a = []
#
# for x in range(1,1000):
#     A = x in a
#     Q = x in q
#     P = x in p
#     if (P) and not(not(Q) or (A)):
#         a.append(x)
# print(len(a)-1)

# def F(x,y,A):
#      return (-2*y + 3*x < A) or (x>20) or (y > 55)
#
#
# for A in range(1,1000):
#     if all(F(x,y,A) for x in range(1,1000) for y in range(1,1000)):
#         print(A)

# def Del(n,m):
#     return n%m == 0
#
# def F(x,A,Q):
#     return (not(Del(x,3)) and (not(x in [48,52,56]))) <= ((abs(x - 50) <= 7) <= (x in Q)) or (x&A == 0)
#
# q = [int(i) for i in range(29,48)]
#
# for A in range(1,1000):
#     if all(F(x,A,q) for x in range(1000)):
#         print(A)

# p = [int(i) for i in range(35,56)]
# q = [int(i) for i in range(45, 66)]
# a = []
#
# for x in range(1,1000):
#     P = x in p
#     Q = x in q
#     A = x in a
#     if not(((P)<=(A))) and not((not(A) <= (not(Q)))):
#         a.append(x)
# print(len(a) - 1)
#
# p = [int(i) for i in range(35,56)]
# q = [int(i) for i in range(45,66)]
# a = []
#
# for x in range(1,1000):
#     A = x in a
#     Q = x in q
#     P = x in p
#     if not((P<=A) and (A or (not(Q)))):
#         a.append(x)
# print(len(a)-1, a)# если при выводе массива 0 элемент равен первому элементу цикла, то вычитать 1 нужно
#
#
# p = [int(i) for i in range(25,51)]
# q = [int(i) for i in range(40,76)]
# a = []
#
# for x in range(1,1000):
#     A = x in a
#     Q = x in q
#     P = x in p
#     if not((Q) <= (((P) == (Q)) or ((not(P)) <= (A)))):
#         a.append(x)
# print(len(a), a)# если при выводе массива 0 элемент равен последнему значению (или аргументу цикла), то вычитать 1 не нужно
#
#

#
# def Del(x):
#     d = set()
#     for i in range(1,int((x**0.5)+1)):
#         if x%i == 0: d.add(i); d.add(x//i)
#     return sorted(d)
#
# print(Del(385))
#
#
#
#
# a = [4, 82]
# b = []
# c = []
# print(73*79)

# def Del(m,n):
#     return m%n == 0
#
# def F(A,x):
#     return (Del(A,x) <= (x == A) or (x == 1))
#
# count = 0
# for A in range(1,11112):
#     if all(F(A,x) for x in range(1,1000)):
#         count+=1
# print(count)

def F(x,A,Q,P):
    return ((not(x in P) ) and (x in Q)) <= (x > A)

P = [int(i) for i in range(5,55)]
Q = [int(i) for i in range(50,94)]


for A in range(1,1000):
    for i in range(1,1000):
        if all(not(F(x,A,Q,P)) for x in range(i,i+20)):
            print(A)

