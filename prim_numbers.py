while True:
    print("PRIME NUMBER CHECKER")
    print("---------------------")#only design
    print("made by janwood2013")
    print()#only design
    
    n = int(input("enter a Integer number: "))
    print()#only design
    
    c = 2
    
    while c < n//2:
        print(n,"/", c, "=", n/c)
        if (n/c) % 1 == 0:
            print(n, "is NOT a prime number")
            exit()
        c += 1
    
    print()#only design
    print(n, "is a prime number")
    print()#only design
    print()#only design