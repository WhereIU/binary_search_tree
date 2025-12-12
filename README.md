Класс BinarySearchTree:

  insert(key, value) - вставка элемента

  search(key) - поиск элемента

  delete(key) - удаление элемента

  height() - высота дерева

  is_balanced() - проверка сбалансированности

пример использования:
bst = BinarySearchTree()
print(bst.insert(50, "Root"))
print(bst.insert(30, "Left1"))

print(bst.search(50))
print(bst.search(30))

print(f"Высота дерева: {bst.height()}")

print(f"Дерево сбалансировано: {bst.is_balanced()}")

print(bst.delete(30))
print(bst.search(30))



На основе:
"
Реализовать основные операции бинарного дерева поиска (BST)

Класс TreeNode для узла дерева

Класс BinarySearchTree с методами:

insert(key, value) - вставка элемента

search(key) - поиск элемента

delete(key) - удаление элемента

height() - высота дерева

is_balanced() - проверка сбалансированности

Технические требования
Python 3.8+

UV для управления зависимостями

Инструкция для запуска и проверки методов
"