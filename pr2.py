print("welcome to thr pattern generator and number analyzer!")
while True:
    print("\nselect an option:")
    print("1. generate a pattern")
    print("2. analyze a range of number")
    print("3. exit")

    choice = input("enter your choice: ")
    if choice == "1":
        rows = int(input("enter the number of rows for the pattern: "))

        if rows<=0:
            print("invalid row count. pattern generation stopped.")
            break
        print("\npattern:")

        for i in range(1, rows+1):
            for j in range(i):
                print("*",end="")
            print()
    elif choice == "2":
        start = int(input("enter the start of the range:"))
        end = int(input("enter the end of the range:"))
        if end < start:
            print("error: end number must be greater then or equal to start number.")
            continue
        total = 0
        print("\nodd or even analysis:")
        for num in range(start, end + 1):
            if num == 0:
                pass
            if num % 2 == 0:  print("number", num, "is even")
            else:
                print("number", num, "is odd")
            total += num
        print("\nsum of all number from",start,"to",end,"is:",total)
    elif choice == "3":
          print("thnak you for using thr pattern generator and number analyzer.")
          print("exiting the program. goodbye!")
          break

    else:  
        print("invalid choice. please select 1,2, or 3.")
