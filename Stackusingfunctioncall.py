
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push Function
    def push(self, data):
        new = Node(data)

        new.next = self.top
        self.top = new

        print(data, "Inserted")

    # Pop Function
    def pop(self):
        if self.top is None:
            print("Stack Empty")
        else:
            temp = self.top
            print("Deleted:", temp.data)
            self.top = self.top.next

    # Display Function
    def display(self):
        temp = self.top

        if temp is None:
            print("Stack Empty")
            return

        while temp:
            print(temp.data)
            temp = temp.next

    # Search Function
    def search(self, key):
        temp = self.top

        while temp:
            if temp.data == key:
                print("Element Found")
                return

            temp = temp.next

        print("Element Not Found")

    # Count Function
    def count(self):
        temp = self.top
        c = 0

        while temp:
            c += 1
            temp = temp.next

        print("Total Elements:", c)


# Main Function
def main():
    s = Stack()

    # Push
    s.push(10)
    s.push(20)
    s.push(30)
    s.push(40)

    # Display
    print("\nStack Elements:")
    s.display()

    # Pop
    print("\nDelete Element:")
    s.pop()

    # Search
    print("\nSearch Element:")
    s.search(20)

    # Count
    print("\nCount Elements:")
    s.count()

    # Final Display
    print("\nFinal Stack:")
    s.display()


# Function Call
main()
