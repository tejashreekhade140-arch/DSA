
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

    def minimum(self):
        temp = self.root

        while temp.left is not None:
            temp = temp.left

        return temp.data

    def maximum(self):
        temp = self.root

        while temp.right is not None:
            temp = temp.right

        return temp.data

    def inorder(self, temp):
        if temp is None:
            return

        self.inorder(temp.left)
        print(temp.data, end=" ")
        self.inorder(temp.right)


bst = BST()

salary = [30000, 25000, 40000, 20000, 35000, 50000]

for i in salary:
    bst.insert(Node(i))

print("Employee Salaries:")
bst.inorder(bst.root)

print("\nMinimum Salary:", bst.minimum())
print("Maximum Salary:", bst.maximum())
