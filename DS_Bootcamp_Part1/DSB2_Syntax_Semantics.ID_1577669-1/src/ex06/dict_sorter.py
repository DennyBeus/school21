def create_dict():

    list_of_tuples = [
    ('Russia', '25'),
    ('France', '132'),
    ('Germany', '132'),
    ('Spain', '178'),
    ('Italy', '162'),
    ('Portugal', '17'),
    ('Finland', '3'),
    ('Hungary', '2'),
    ('The Netherlands', '28'),
    ('The USA', '610'),
    ('The United Kingdom', '95'),
    ('China', '83'),
    ('Iran', '76'),
    ('Turkey', '65'),
    ('Belgium', '34'),
    ('Canada', '28'),
    ('Switzerland', '26'),
    ('Brazil', '25'),
    ('Austria', '14'),
    ('Israel', '12')
    ]

    reverse_dict = {}
    for elem in list_of_tuples:
        if elem[1] not in reverse_dict.keys():
            reverse_dict[elem[1]] = [elem[0]]
        else:
            reverse_dict[elem[1]].append(elem[0])

    sorted_dict = dict(sorted(reverse_dict.items(), key=lambda x: int(x[0]), reverse=True))
    
    for item in sorted_dict.items():
        for elem in item[1]:
            print(elem)

if __name__ == '__main__':
    create_dict()