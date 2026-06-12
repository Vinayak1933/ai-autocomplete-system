# s = input().strip()

# if s:
#     cleaned = [s[0]]
#     for i in range(1, len(s)):
#         if s[i] != cleaned[-1]:
#             cleaned.append(s[i])
#     print("".join(cleaned))
# else:
#     print("")



# s = input().strip()

# if s:
#     compressed = []
#     current_char = s[0]
#     count = 1

#     for i in range(1, len(s)):
#         if s[i] == current_char:
#             count += 1
#         else:
#             compressed.append(f"{current_char}{count}")
#             current_char = s[i]
#             count = 1
            
#     compressed.append(f"{current_char}{count}")
#     print("".join(compressed))
# else:
#     print("")



# n = int(input())
# k = int(input())
# elements = list(map(int, input().split()))

# if n > 0:
    
#     k = k % n
    
    
#     rotated_elements = elements[k:] + elements[:k]

#     print(*(rotated_elements))



# n = int(input())
# ids = list(map(int, input().split()))

# seen = set()
# for homework_id in ids:
#     if homework_id in seen:
#         print(homework_id)
#         break
#     seen.add(homework_id)



# n = int(input())
# energy_values = list(map(int, input().split()))

# max_energy = energy_values[0]
# for energy in energy_values:
#     if energy > max_energy:
#         max_energy = energy

# print(max_energy)


x = int(input())
n = int(input())
drinks = list(map(int, input().split()))

drinks.sort(reverse=True)

if drinks[1] == x:
    print("YES")
else:
    print("NO")