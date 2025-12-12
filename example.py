from binary_search_tree import BinarySearchTree

if __name__ == "__main__":
    bst = BinarySearchTree()
    
    print("Вставка элементов:")
    print(bst.insert(50, "Root")) # True
    print(bst.insert(30, "Left1")) # True
    print(bst.insert(70, "Right1")) # True
    print(bst.insert(20, "Left2")) # True
    print(bst.insert(40, "Right2")) # True
    print(bst.insert(60, "Left3")) # True
    print(bst.insert(80, "Right3")) # True
    print(bst.insert(50, "Duplicate"))# False
    
    print("Поиск элементов:")
    print(bst.search(50)) # "Root"
    print(bst.search(30)) # "Left1"
    print(bst.search(100)) # None
    
    print(f"Высота дерева: {bst.height()}") #3
    
    print(f"Дерево сбалансировано: {bst.is_balanced()}") # True
    
    print("Удаление элемента 20:")
    print(bst.delete(20)) # True

    print(f"Высота дерева после удаления: {bst.height()}") #3
    print(f"Дерево сбалансировано после удаления: {bst.is_balanced()}")# True
    
    print("Удаление корня 50:")
    print(bst.delete(50)) # True
    
    print(f"Новая высота дерева: {bst.height()}")
    print(f"Дерево сбалансировано: {bst.is_balanced()}")