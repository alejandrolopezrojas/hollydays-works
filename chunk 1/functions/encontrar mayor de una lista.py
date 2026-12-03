def encontrar_mayor(nums_list_fun):
    mayor_fun = nums_list_fun[0]     
    for num in nums_list_fun:
        if mayor_fun < num:
            mayor_fun = num
    return mayor_fun

while True:
    cantidad_nums = int(input("numero de valores que desea ingresar: "))
    if cantidad_nums <= 0:
        print("el numero de valores a ingresar no puede ser menor o igual a 0")
    else:
        break
contador = 1
nums = []
for i in range(cantidad_nums):
    x = float(input(f"ingrese el valor numero {contador}: "))
    nums.append(x)
    contador += 1
print(f"el mayor valor es: {encontrar_mayor(nums)}")





























