file_in = open('milk.txt', 'r')
file_out = open('milk-out.txt', 'w') 

max_list = [] 
milk_list = []

for _ in range(3):
    cap, m = file_in.readline().rstrip().split()
    cap, m = int(cap), int(m)
    max_list.append(cap)
    milk_list.append(m)

print("First milk capacities:")
print(max_list)
print("First milk amounts:")
print(milk_list)

for i in range(100):
    current_cap = max_list[1 % 3]
    current_milk = milk_list[i % 3]
    next_bucket_index = (i + 1) % 3
    next_milk = milk_list[next_bucket_index]
    next_cap = max_list[next_bucket_index]

    milk_poured = min(next_cap - next_milk, current_milk)
    milk_list[next_bucket_index] += milk_poured 
    milk_list[i % 3] = current_milk - milk_poured

print("Last milk capacities:")
print(max_list)
print("Last milk amounts:")
print(milk_list)

for i in range(3):
    string = str(max_list[i]) + " " + str(milk_list[i])
    file_out.write(string + "\n")

file_out.close()
file_in.close()
