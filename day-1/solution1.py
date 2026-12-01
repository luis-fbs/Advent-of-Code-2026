with open("input-1") as file:
    id_numbers = [int(_id) for _id in file.readlines()]
    ids = set(id_numbers)
    id_count = [(_id, id_numbers.count(_id)) for _id in ids]
    sorted_id_count = sorted(id_count, key=lambda count: count[1], reverse=True)[:3]
    most_common_ids = [_id[0] for _id in sorted_id_count]
    answer =  most_common_ids[0]*most_common_ids[1]*most_common_ids[2]

print(answer)