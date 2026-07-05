while True:
  print("=====Research Copilot=====")
  print("1.Add Paper")
  print("2.Exit")

  Choice = input("Choose an Option:")
 
  if Choice == "1":
     print("Add Paper Selected.")
     title = input("Paper Title: ")
     author = input("Author: ")
     journal = input("Journal: ")
     year = input("Year: ")

     print()
     print("Paper Information")
     print("---------------")
     print("Title :", title)
     print("Author :",author)
     print("Journal :",journal)
     print("Year :",year)

  elif Choice == "2":
       print("Goodbye!")
       break
  else:
     print("invalid option.")   