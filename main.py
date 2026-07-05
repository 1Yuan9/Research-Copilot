papers = []
while True:
  print("=====Research Copilot=====")
  print("1.Add Paper")
  print("2.View Papers")
  print("3.Exit")
  choice = input("Choose an Option:")
 
  if choice == "1":
     print("Add Paper Selected.")
     title = input("Paper Title: ")
     author = input("Author: ")
     journal = input("Journal: ")
     year = input("Year: ")

     paper = {
            "title": title,
          "author": author,
          "journal": journal,
          "year": year
          }
     papers.append(paper)
     print("Paper added sucessfully.")
  
  elif choice == "2":
    if len(papers) == 0:
        print("No papers yet.")
    else:
       for index, paper in enumerate(papers, start=1):
           print(f"Paper {index}")
           print("Title:", paper["title"])
           print("Author:", paper["author"])
           print("Journal:", paper["journal"])
           print("Year:", paper["year"])
           print("----------")
      
  elif choice == "3":
       print("Goodbye!")
       break
  else:
     print("invalid option.")