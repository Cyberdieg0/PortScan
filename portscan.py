#!/usr/bin/env python3
import nmap
import sys

scanner = nmap.PortScanner() #objeto
target_host = input("Ingresa la ip o rango para escanear: ")

print("\n--- Opciones de escaneo ---")
print("1. Seleccionar puerto especifico")
print("2. Reaizar escaneo completo de 3000 puertos")
print("3. Cancelar")

while True:
    opcion = input("\nSeleccione una opcion (1, 2 o 3): ")
    if opcion == "1":
        target_ports = input("Ingrese puerto especifico: ")
        break
    if opcion == "2":
        target_ports = "1-3000"
        break
    if opcion == "3":
        print("Escaneo cancelado.")
        sys.exit(0)
    else:
        print("Opcion invalida")

#argumentos de nmap
nmap_args = f"-sV -T4 -Pn -p {target_ports}"

try:
    scanner.scan(hosts=target_host, arguments=nmap_args)  #uso de metodo scan
except nmap.PortScannerError as i:
    print(f"Nmap error: {i}")
    sys.exit(1)
except Exception as i: #este except funciona si hay errores como permisos, errores de red, etc.
    print(f"Error inesperado: {i}")
    sys.exit(1)

print("\nEscaneo completado\n")

for host in scanner.all_hosts(): #metodo de sacnner que da lista de ips que respondieron
    print(f"Host: {host}") 
    print(f"Estado: {scanner[host].state()}") #mmetodo que devuelve estado activo o inactivo
    if 'tcp' in scanner[host]: #verifica si tiene puertos tcp
        print("\nPuertos abiertos:")
        for port in scanner[host]['tcp'].keys(): #metodo qeu devuelve claves de diccionario
            estado = scanner[host]['tcp'][port]['state'] #obtiene info del puerto
            if estado == 'open':
                servicio = scanner[host]['tcp'][port]['name']
                version = scanner[host]['tcp'][port].get('version', 'N/A') #.get porque nmap no detecta version
                print(f"Puerto {port}/tcp: {servicio}{version}")
    else:
        print("No hay puertos abiertos")