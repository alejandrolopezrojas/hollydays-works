contador = 1
nums = []
while True:
    cantidad_nums = int(input("numero de valores que desea ingresar: "))
    if cantidad_nums <= 0:
        print("el numero de valores a ingresar no puede ser menor o igual a 0")
    else:
        break
for i in range(cantidad_nums):
    x = float(input(f"ingrese el valor numero {contador}: "))
    nums.append(x)
    contador += 1
mayor = nums[0]     
for i in nums:
    if mayor < i:
          mayor = i
print(f"el mayor valor es: {mayor}")






























