import numpy as np
from random import*
def check(m,i,j):
    if m[i,j]=="":
        ok=True
    else:
        print("!!!!!!!!!!!! ERREUR !!!!!!!!!")
        ok=False
    return ok
def play(k):
    if (k%2)==0:
        n="X" #comp
    else:
         n="O" #player
    return n
def donne(k,m):
    if (k%2)==1:
        i=int(input("line:"))
        while not 0<=i<=2:
            i=int(input("line:"))
        j=int(input("column:"))
        while not 0<=j<=2:
            j=int(input("column:"))
    else:
        i=randint(0,2)
        j=randint(0,2)
        while not m[i,j]=="":
            i=randint(0,2)
            j=randint(0,2)
    return i,j
def win(m):
    rep=False
    #1
    if (m[0,0]=="X" and m[1,0]=="X" and m[2,0]=="X"):
        print("you lose")
        rep=True
    elif (m[0,0]=="O" and m[1,0]=="O" and m[2,0]=="O"):
        print("you win")
        rep=True
    #2
    elif (m[0,1]=="X" and m[1,1]=="X" and m[2,1]=="X"):
        print("you lose")
        rep=True
    elif (m[0,1]=="O" and m[1,1]=="O" and m[2,1]=="O"):
        print("you win")
        rep=True
    #3
    elif (m[0,2]=="X" and m[1,2]=="X" and m[2,2]=="X"):
        print("you lose")
        rep=True
    elif (m[0,2]=="O" and m[1,2]=="O" and m[2,2]=="O"):
        print("you win")
        rep=True
    #7
    elif (m[0,0]=="X" and m[0,1]=="X" and m[0,2]=="X"):
        print("you lose")
        rep=True
    elif (m[0,0]=="O" and m[0,1]=="O" and m[0,2]=="O"):
        print("you win")
        rep=True
    #8
    elif (m[1,0]=="X" and m[1,1]=="X" and m[1,2]=="X"):
        print("you lose")
        rep=True
    elif (m[1,0]=="O" and m[1,1]=="O" and m[1,2]=="O"):
        print("you win")
        rep=True
    #9
    elif (m[2,0]=="X" and m[2,1]=="X" and m[2,2]=="X"):
        print("you lose")
        rep=True
    elif (m[2,0]=="O" and m[2,1]=="O" and m[2,2]=="O"):
        print("you win")
        rep=True
    #4
    elif (m[0,0]=="X" and m[1,1]=="X" and m[2,2]=="X"):
        print("you lose")
        rep=True
    elif (m[0,0]=="O" and m[1,1]=="O" and m[2,2]=="O"):
        print("you win")
        rep=True
    #5
    elif (m[0,2]=="X" and m[1,1]=="X" and m[2,0]=="X"):
        print("you lose")
        rep=True
    elif (m[0,2]=="O" and m[1,1]=="O" and m[2,0]=="O"):
        print("you win")
        rep=True
    return rep
def tracage():
    m=np.array([[str()]*3]*3)
    k=0
    while win(m)==False:
        i,j=donne(k,m)
        if check(m,i,j)==True:
            m[i,j]=play(k)
            k=k+1
        print("----------------------------------")
        print(m)
        print("----------------------------------")

#pp
tracage()
