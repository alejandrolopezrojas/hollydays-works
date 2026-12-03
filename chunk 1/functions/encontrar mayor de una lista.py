def encontrar_mayor(nums_list_fun):
    if len(nums_list_fun) == 0:
        mayor_fun = None
    else:
        mayor_fun = nums_list_fun[0]     
        for i in nums_list_fun:
            if mayor_fun < i:
                mayor_fun = i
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
resul = encontrar_mayor(nums)

if resul is not None:
    print(f"el mayor de la lista es: {resul}") 
else:
    print("la lista está vacia")











