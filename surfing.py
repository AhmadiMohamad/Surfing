data_dict = {}

with open("./surfing_data.csv", 'r', encoding='utf-8') as file:
    for line in file:
        parts = line.strip().split(';')
        if len(parts) == 6:
            id_key = int(parts[0])
            data_dict[id_key] = {
                "id": id_key,
                "value": {
                    "name": parts[1],
                    "country": parts[2],
                    "average": parts[3],
                    "board": parts[4],
                    "age": parts[5]
                }
            }

# نمایش دیکشنری نهایی
for k, v in data_dict.items():
    print(v)
    # {"id":107,"value":{'name': "Johnny 'wave-boy' Jones", 'country': 'USA', 'average': '8.32', 'board': 'Fish', 'age': '21'}}

    