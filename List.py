Python 3.7.6 (tags/v3.7.6:43364a7ae0, Dec 19 2019, 00:42:30) [MSC v.1916 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #list[]
>>> a=[2,5.8,"python",5+7j,True,False]
>>> print(a)
[2, 5.8, 'python', (5+7j), True, False]
>>> b=4.5
>>> type(b)
<class 'float'>
>>> c=7
>>> type(c)
<class 'int'>
>>> d=[5.5]
>>> type(d)
<class 'list'>
>>> #append
>>> a=["python","java","html"]
>>> a.append("css")
>>> a
['python', 'java', 'html', 'css']
>>> #extend
>>> a=["python","java","html"]
>>> a.extend(["ai","ml"])
>>> a
['python', 'java', 'html', 'ai', 'ml']
>>> #insert
>>> a=["apple","banana"]
>>> a.insert(1,"mango")
>>> a
['apple', 'mango', 'banana']
>>> #copy
>>> a=["c","c++","java","python"]
>>> a.copy()
['c', 'c++', 'java', 'python']
>>> a
['c', 'c++', 'java', 'python']
>>> #index
>>> a.index("java")
2
>>> a.clear()
>>> a
[]
>>> a.append("data")
>>> a
['data']
>>> b=[]
>>> a.append("data")
>>> b.append("data")
>>> b
['data']
>>> #sort
>>> a=["as","by","why","cry","fast","waste","dont"]
>>> a.sort()
>>> a
['as', 'by', 'cry', 'dont', 'fast', 'waste', 'why']
>>> b=[6,7,4,3,2,5,8,9]
>>> b.sort()
>>> b
[2, 3, 4, 5, 6, 7, 8, 9]
>>> a=["@","#","&","!","*"]
>>> a.sort()
>>> a
['!', '#', '&', '*', '@']
>>> #reverse
>>> a=["hi","why","how","hello"]
>>> a.reverse()
>>> a
['hello', 'how', 'why', 'hi']
>>> b=[9,8,0,6,7,4]
>>> b.reverse()
>>> b
[4, 7, 6, 0, 8, 9]
>>> #to print descending order
>>> a=[3,1,5,4,6,7,9]
>>> a.sort()
>>> a
[1, 3, 4, 5, 6, 7, 9]
>>> a.reverse()
>>> a
[9, 7, 6, 5, 4, 3, 1]
>>> b=[5,1/2,4,6,8,2/4]
>>> b.sort()
>>> b
[0.5, 0.5, 4, 5, 6, 8]
>>> b.reverse()
>>> b
[8, 6, 5, 4, 0.5, 0.5]
>>> #pop
>>> a=[3,5,4,7,8,9]
>>> a.pop()
9
>>> a.pop(1)
5
>>> a.pop()
8
>>> a=[2,4,5,3,7]
>>> a.remove(3)
>>> a
[2, 4, 5, 7]
>>> #length
>>> a=[3,5,6,4,7,8,9]
>>> len(a)
7
>>> a="hello"
>>> len(a)
5
>>> b=["hello"]
>>> len(b)
1
>>> 