def data_types():
    int_var = 1
    str_var = 'denny'
    float_var = 0.56
    bool_var = False
    list_var = [2, 1, 1, 2]
    dict_var = {'name': 'denny', 'place': 'school21'}
    tuple_var = ('DS', 21, True)
    set_var = {7, 32, 'Sber'}

    vars = [int_var, str_var, float_var, bool_var, list_var, dict_var, tuple_var, set_var]
    result = []

    for i in range(8):
        result.append(type(vars[i]).__name__)

    print(result)

if __name__ == '__main__':
    data_types()
