  import socket

print("=== Network Check Tool ===\n")

target = input("Ingresa una IP o dominio (ej: google.com): ")

ports = [21, 22, 80, 443]

print(f"\nAnalizando {target}...\n")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    
    result = s.connect_ex((target, port))
    
    if result == 0:
        print(f"Puerto {port} está ABIERTO")
    else:
        print(f"Puerto {port} está cerrado")
    
    s.close()

print("\nAnálisis terminado.")
