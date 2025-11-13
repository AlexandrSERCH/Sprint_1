string = '1h 45m,360s,25m,30m 120s,2h 60s'

array_split = string.replace(" ", ",").split(",")

result = 0

for i in array_split:
    if "h" in i:
        i = i.replace("h", "")
        result += int(i) * 60
    elif "m" in i:
        i = i.replace("m", "")
        result += int(i)
    else:
        i = i.replace("s", "")
        result += int(i) // 60 # использовал целочисленное деление чтобы result был в int, а не float

print(result)
