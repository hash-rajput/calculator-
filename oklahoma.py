while True:
     print("normal calculator")
     print("1. add")
     print("2. subtract")
     print("3. multiply")
     print("4. divide")
     print("5. exit")
     choice = input("type your choice")
     if choice == "5":
          print("exiting")
          break
     num1 = float(input("type first number"))
     num2 = float(input("type second number"))
     if choice == "1":
          print("result:", num1 + num2)
     elif choice == "2":
          print("result:", num1 - num2)
     elif choice == "3":
          print("result:", num1 * num2)
     elif choice == "4":
          if num2 == "0":
               print("result:", num1 / num2)
               print("cannot divide by zero")
          else:
               print("invalid input")


