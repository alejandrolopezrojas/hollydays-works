def encontrar_mayor(nums_list_fun):
    if len(nums_list_fun) == 0:
        mayor_fun = None
    else:
        mayor_fun = nums_list_fun[0]     
        for i in nums_list_fun:
            if mayor_fun < i:
                mayor_fun = i
    return mayor_fun

nums = [-10, 6, -3]
resul = encontrar_mayor(nums)

if resul is not None:
    print(f"el mayor de la lista es: {resul}") 
else:
    print("la lista está vacia")

   
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
