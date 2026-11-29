def to_number(value):
    try:
        return float(value)
    except (ValueError):
        return None

data = ["12","abc","7.5","","-3","10/2","40"]
right=[]
wrong=[]
for value in data:
    number = to_number(value)
    if number is None:
        wrong.append(value)
    else:
        right.append(number)
kvadrar=[]
for n in right:
    kvadrar.append(n**2)

print("Right values:", right)
print("Wrong values:", wrong)
print("sum(right):", sum(right))
print("sum(kvadrar):", sum(kvadrar))