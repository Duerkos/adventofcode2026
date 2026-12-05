from operator import itemgetter
def count_ids_from_list(list):
    """
    >>> count_ids_from_list(["caca","caca","Toni","ds"])
    {'caca': 2, 'Toni': 1, 'ds': 1}
    """
    id_count = {}
    for id in list:
        if id in id_count:
            id_count[id] +=1
        else:
            id_count[id] = 1
    return id_count

def sort_dict_by_value(my_dict):
    """
    >>> sort_dict_by_value(count_ids_from_list(["a","b","b","c","c","c","d"]))
    {'c': 3, 'b': 2, 'a': 1, 'd': 1}
    """
    return dict(sorted(my_dict.items(), key=itemgetter(1),reverse = True))
