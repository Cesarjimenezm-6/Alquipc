def main():
    while True:
        print("Bienvenido a ALQUIPC\n")

        # Datos - info
        nombre = input("Nombre del cliente: ")
        id_cliente = input("ID del cliente: ")
        telefono = input("Telefono: ")
        email = input("Email: ")

        print("\nTipos de servicio:")
        print("1. Dentro de la ciudad")
        print("2. Fuera de la ciudad") 
        print("3. Dentro del establecimiento")
        
        while True:
            try:
                tipo_servicio = int(input("\nTipo de servicio (1-3): "))
                if tipo_servicio in [1, 2, 3]:
                    break
                else:
                    print("Ingrese 1, 2 o 3")
            except:
                print("Número válido")

        # Validar minimo 2
        while True:
            try:
                equipos = int(input("Numero de equipos (minimo 2): "))
                if equipos >= 2:
                    break
                else:
                    print("El mínimo son 2 equipos")
            except:
                print("Número válido")
        
        # Días de alquiler
        while True:
            try:
                dias = int(input("Días iniciales: "))
                if dias > 0:
                    break
                else:
                    print("Mínimo 1 día")
            except:
                print("Número válido")

        # adicionales
        while True:
            try:
                dias_extra = int(input("Días adicionales: "))
                if dias_extra >= 0:
                    break
                else:
                    print("No puede ser negativo")
            except:
                print("Número válido")
        
        # Cálculos
        precio_dia = 35000
        valor_base = equipos * dias * precio_dia
        
        # adicionales con descuento del 2%
        valor_extra = 0
        if dias_extra > 0:
            for dia in range(1, dias_extra + 1):
                descuento = 0.02 * dia
                valor_dia = equipos * precio_dia * (1 - descuento)
                valor_extra += valor_dia
        
        # descuento o incremento
        if tipo_servicio == 2:  # Fuera ciudad
            domicilio = valor_base * 0.05
            descuento = 0
        elif tipo_servicio == 3:  # establecimiento
            domicilio =  0
            descuento = valor_base * 0.05
        else:  # Dentro ciudad
            domicilio = 0
            descuento = 0
        
        total = valor_base + valor_extra + domicilio - descuento
        
        servicios = {
            1: "Dentro de la ciudad",
            2: "Fuera de la ciudad", 
            3: "Dentro del establecimiento"
        }
        nombre_servicio = servicios[tipo_servicio]
        
        print(f"\nCliente: {nombre}")
        print(f"Servicio: {nombre_servicio}")
        print(f"Equipos: {equipos} - Dias: {dias} - Adicionales: {dias_extra}")
        print(f"Total: ${total:,.0f}".replace(",", "."))
        print(f"Factura enviada a: {email}")

        # continuar o salir
        while True:
            opcion = input("\n¿Desea generar otra factura? (1 = Salir, 2 = Nueva factura): ")
            if opcion == "1":
                print("\nGracias por usar ALQUIPC. ¡Hasta pronto!")
                return
            elif opcion == "2":
                print("\n --- NUEVA FACTURA ---\n")
                break
            else:
                print("Opción no válida. Ingrese 1 o 2.")

if __name__ == "__main__":
    main()
