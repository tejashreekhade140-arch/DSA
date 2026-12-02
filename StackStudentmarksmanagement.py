
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push Marks
    def push(self, data):
        new = Node(data)
        new.next = self.top
        self.top = new
        print("Marks Added")

    # Pop Marks
    def pop(self):
        if self.top is None:
            print("Stack Empty")
        else:
            print("Deleted Marks:", self.top.data)
            self.top = self.top.next

    # Display Marks
    def display(self):
        temp = self.top

        while temp:
            print(temp.data)
            temp = temp.next

    # Search Marks
    def search(self, key):
        temp = self.top

        while temp:
            if temp.data == key:
                print("Marks Found")
                return
            temp = temp.next

        print("Marks Not Found")

    # Count
    def count(self):
        temp = self.top
        c = 0

        while temp:
            c += 1
            temp = temp.next

        print("Total Entries:", c)


# Main Function
def main():
    s = Stack()

    s.push(75)
    s.push(85)
    s.push(90)
    s.push(65)

    print("\nAll Marks:")
    s.display()

    print("\nDelete:")
    s.pop()

    print("\nSearch:")
    s.search(85)

    print("\nCount:")
    s.count()


main()
