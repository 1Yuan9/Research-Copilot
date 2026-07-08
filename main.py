papers = []
def show_menu():
    print("=====Research Copilot=====")
    print("1.Add Paper")
    print("2.View Papers")
    print("3.Search Papers")
    print("4.Exit")

def add_paper(papers):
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


def view_papers(papers):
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

def search_papers(papers, keyword):
     keyword = input("Enter keyword to search: ")
     found = False

     for index, paper in enumerate(papers, start=1):
        if (keyword.lower() in paper["title"].lower()
            or keyword.lower() in paper["author"].lower()
            or keyword.lower() in paper["journal"].lower()
            or keyword.lower() in paper["year"].lower()
            ):
            print(f"Paper {index}")
            print("Title:", paper["title"])
            print("Author:", paper["author"])
            print("Journal:", paper["journal"])
            print("Year:", paper["year"])
            print("----------")
            found = True

        if not found:
            print("No papers found with that keyword.")



while True:   
    show_menu()
    choice = input("Choose an Option:")
    if choice == "1":
        add_paper(papers)
    elif choice == "2":
        view_papers(papers)
    elif choice == "3":
        search_papers(papers, keyword)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("invalid option.")