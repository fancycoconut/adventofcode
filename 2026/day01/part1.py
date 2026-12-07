## Part 1
input_file = "input.txt"
lines = open(input_file).readlines()

map = {}
for line in lines:
  count = map.get(line, 0)
  map[line] = count + 1

sorted_by_val_desc = dict(sorted(map.items(), key=lambda item: item[1], reverse=True))

res = []
top_n = 3
for k,v in sorted_by_val_desc.items():
  if top_n > 0:
    res.append(int(k))
    top_n -= 1

ans = res[0]
for i in range(1, len(res)):
  ans = ans * res[i]

print(ans)