
class Node:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root

            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    temp = temp.left
                else:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    temp = temp.right

    def inorder(self, temp):
        if temp is None:
            return

        self.inorder(temp.left)
        print(temp.data, end=" ")
        self.inorder(temp.right)

    def search(self, key):
        temp = self.root

        while temp:
            if temp.data == key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right

        return False


bst = BST()

roll = [105, 102, 108, 101, 104, 110]

for i in roll:
    bst.insert(Node(i))

print("Student Roll Numbers:")
bst.inorder(bst.root)

print("\nSearch Roll Number 104:")

if bst.search(104):
    print("Student Found")
else:
    print("Student Not Found")
