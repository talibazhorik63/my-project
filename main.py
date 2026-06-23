from collections import deque


def bfs(graph, start_vertex):
    """
    Реалізація алгоритму пошуку у ширину (BFS).

    :param graph: Словник, що представляє граф (список суміжності)
    :param start_vertex: Вершина, з якої починається обхід
    :return: Список вершин у порядку їх відвідування
    """
    # Створюємо чергу для вершин і додаємо туди початкову вершину
    queue = deque([start_vertex])

    # Множина для відстеження вже відвіданих вершин
    visited = set()
    visited.add(start_vertex)

    # Список для збереження фінального порядку обходу
    order_of_visit = []

    print(f"--- Початок BFS з вершини {start_vertex} ---")

    while queue:
        # Витягуємо перший елемент з черги (FIFO)
        current_vertex = queue.popleft()
        order_of_visit.append(current_vertex)
        print(f"Відвідано вершину: {current_vertex}")

        # Перевіряємо всіх сусідів поточної вершини
        for neighbor in graph[current_vertex]:
            if neighbor not in visited:
                visited.add(neighbor)  # Позначаємо як відвідану
                queue.append(neighbor)  # Додаємо в чергу
                print(f"  -> Знайдено невідвіданого сусіда {neighbor}, додано в чергу")

    return order_of_visit


# Приклад використання:
if __name__ == "__main__":
    # Представлення графа у вигляді списку суміжності (Adjacency List)
    my_graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D'],
        'C': ['A', 'E', 'F'],
        'D': ['B'],
        'E': ['C'],
        'F': ['C']
    }

    # Запуск алгоритму
    result = bfs(my_graph, 'A')

    print("\nРезультат обходу у ширину:")
    print(" -> ".join(result))