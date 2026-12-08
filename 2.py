
def find_similar_tuples(list1, list2):
    return [item for item in list1 if item in list2]

list_a = [(1, 2), (3, 4), (5, 6), (7, 8)]
list_b = [(3, 4), (7, 8), (9, 10)]

print(find_similar_tuples(list_a, list_b))
