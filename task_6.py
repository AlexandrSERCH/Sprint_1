from pprint import pprint

types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

def delete_duplicates(tickets):

    result = {}
    used = []

    for key, value in tickets.items():

        if key not in result:
            result[key] = []

        for i in value:
            if i not in used:
                used.append(i)
                result[key].append(i)

    return result

def rename_severity(types, tickets):
    result = {}

    for key, value in tickets.items():
        result[types[key]] = value

    return result

pprint(rename_severity(types, delete_duplicates(tickets)))
