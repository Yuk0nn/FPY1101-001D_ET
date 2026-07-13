def validar_codigo(codigo, juegos):
    if not codigo or codigo.strip() != "":
        return False
    if codigo.strip().upper() in [K.upper() for K in juegos.keys()]:
        return True
def validar_titulo(titulo):
    return titulo is not None and titulo.strip()!= ""
def validar_plataforma(plataforma):
    return plataforma is not None and plataforma.strip() != ""
def validar_genero(genero):
    return genero is not None and genero.strip() != ""
def validar_clasificación(clasicacion):
    return clasicacion in ["E", "T", "M"]
def validar_multiplayer(multiplayer):
    return multiplayer.lower() in ["S","N"]
def validar_editor(editor):
    return editor is not None and editor.strip() != ""
def validar_precio(precio):
    try:
        valor = int(precio)
        return valor > 0
    except ValueError:
        return False
def validar_stock(stock):
    try:
        valor = int(stock)
        return valor >= 0
    except ValueError:
        return False
def leer_opc():
    try:
        opc = int(input("introduce una opción: "))
        if 1 <= opc <= 6:
            return opc
        else:
            print("Error: la opción no puede ser menor a 1 ni mayor a 6")
    except ValueError:
        return False
def stock_plataforma(plataforma, juegos, inventario):
    stock_total = 0
    plataforma_busqueda = plataforma.strip().lower()
    for codigo, datos in juegos.items():
        plataforma_juego = datos[1].lower()
        if plataforma_juego == plataforma_busqueda:
            if codigo in inventario:
                stock_total += inventario [codigo] [1]
    print (f"la cantidad disponible es de:{stock_total}")
def busqueda_precio(p_min, p_max,juegos,inventario):
    resultados = []
    for codigo, datos_inventario in inventario.items():
        precio = datos_inventario [0]
        stock = datos_inventario [1]
    if p_min <= precio <=p_max and stock > 0:
        if codigo in juegos:
            titulo = juegos[codigo][0]
            resultados.append(f"{titulo}----{codigo}")
    if not resultados:
        print("no hay juegos con esas caracteristicas")
    else:
        resultados.sort()
        print(f"los juegos encontrados son: {resultados}")
def buscar_codigo(codigo, diccionario):
    codigo_buscado = codigo.strip().upper()
    for K in diccionario.keys():
        if K.strip().upper == codigo_buscado:
            return True
    return False
def obtener_clave_real(codigo, diccionario):
    codigo_buscado = codigo.strip().upper()
    for K in diccionario.keys():
        if K.strip().upper() == codigo_buscado:
            return K
    return codigo
def actualizar_precio(codigo, nuevo_precio, juegos, inventario):
    if buscar_codigo(codigo, inventario):
        clave_real = obtener_clave_real (codigo, inventario)
        inventario = [clave_real] [0] = nuevo_precio
        return True
    return False
def agregar_juego(codigo, titulo, plataforma, genero, multiplayer, editor, precio, stock, juegos, inventario):
    if buscar_codigo(codigo, juegos):
        return False
    mp_bool = True if multiplayer.lower() == "s" else False
    juegos[codigo] = [titulo, plataforma, genero, inventario, mp_bool, editor]
    inventario [codigo] = [int(precio), int (stock)]
def eliminar_juego(codigo, juegos, inventario):
    if buscar_codigo(codigo, juegos):
        clave_juegos = obtener_clave_real(codigo, juegos)
        clave_inventario = obtener_clave_real(codigo, inventario)
        del juegos [clave_juegos]
        if clave_inventario in inventario:
            del inventario [clave_inventario]
        return True
    return False
def main():
    juegos = {
'"G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,
'NovaStudio'],
'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,
'BrightWorks'],
'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True,
'OrionGames'],
'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,
'VelocityLab'],
'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,
'GreenSeed'],
'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,
'IronGate'],
}

    inventario = {
'G001': [9990, 7],
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2],
}
    while True:
        print("========= MENÚ PRINCIPAL ==========")
        print ("[1] Stock por plataforma")
        print ("[2] Búsqueda de juegos por rango de precio")
        print ("[3] Actualizar precio de juego")
        print ("[4] Agregar Juego")
        print ("[5] Eliminar juego")
        print ("[6] Salir")
        print ("==================================")
        opc = leer_opc()
        if opc is None:
            continue
        if opc == 1:
            plataforma = input("ingresa la plataforma a Consultar: ")
            stock_plataforma(plataforma, juegos, inventario)
        elif opc == 2:
            while True:
                try:
                    p_min = int(input("Introduce el precio minimo: "))
                    p_max = int(input("Introduce el precio máximo: "))
                    if p_min >= 0 and p_max >=0 and p_min <= p_max:
                       busqueda_precio(p_min, p_max, juegos, inventario)
                       break
                    else:
                        print("Error: el precio minimo no puede superar al máximo, ademas ninguno de los 2 valores puede ser 0")
                except ValueError:
                    print("Error: Solo se permiten números")
        elif opc == 3:
            Proc_actualización= True
            while Proc_actualización:
                cod = input("Ingrese el código del juego: ")
                nuevo_precio = input("ingrese el nuevo precio: ")
                if validar_precio(nuevo_precio):
                    if actualizar_precio(cod, nuevo_precio, juegos, inventario):
                        print("precio actualizado con éxito")
                    else:
                        print("Error: el código no existe")
                else:
                    print("Error, preico inválido, debe ser un entero positivo")
                ans = input("¿Quieres actualizar otro precio (s/n)?: ")
                if ans.strip().lower() != "s":
                    Proc_actualización = False
        elif opc == 4:
            cod = input("ingrese el codigo: ")
            tit = input("ingrese el título: ")
            plat = input("ingrese la plataforma: ")
            gen = input("ingrese el genero: ")
            clasif = input("ingrese la clasificación: ")
            mult = input("¿es multiplayer? (s/n): ")
            edi = input("ingresa el editor: ")
            prec = input("ingresa el precio: ")
            stk = input("ingrese el stock: ")
            if not validar_codigo(cod, juegos):
                print ("Error: Código inválido o ya existente")
            elif not validar_titulo(tit):
                print ("Error: titulo inválido o ya existente")
            elif not validar_plataforma(plat):
                print ("Error: plataforma inválida")
            elif not validar_genero(gen):
                print ("Error: genero inválido")
            elif not validar_clasificación(clasif):
                print ("Error: clasificación inválida debe ser (E,T o M)")
            elif not validar_multiplayer(mult):
                print ("Error: código inválido, debe ser (s/n)")
            elif not validar_editor(edi):
                print ("Error: editor inválido")
            elif not validar_precio(prec):
                print("Error: Precio incorrecto, debe ser mayor a 0")
            elif not validar_stock(stk):
                print ("Error: stock inválido")
            else:
                if agregar_juego (cod, tit, plat, gen, clasif, mult, edi, prec, stk, juegos, inventario):
                    print("juego agregado con éxito")
                else:
                    print("el código ya existe")
        elif opc == 5:
            cod = input("introduce el codigo del juego que deseas eliminar: ")
            if eliminar_juego(cod, juegos, inventario):
                print("Juego eliminado con éxito")
            else:
                print("juego inexisistente")
        elif opc == 6:
            print("programa finalizado")
if __name__ =="__main__":
    main()