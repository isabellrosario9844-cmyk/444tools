import os
import sys
import time
import random
import string
import socket
import requests
from colorama import Fore, Style, init

# Inicialización de colores para compatibilidad multiplataforma
init(autoreset=True)

def clear_screen():
    """Limpia la consola dependiendo del sistema operativo."""
    os.system('cls' if os.name == 'nt' else 'clear')

def esperar_tecla():
    """Pausa la ejecución de manera limpia antes de volver al menú."""
    print(Fore.CYAN + "\n[ Presiona Enter para volver al menú principal ]")
    input()

def mostrar_banner():
    """Banner de alta definición con diseño estructurado."""
    print(Fore.RED + Style.BRIGHT + r"""
    ┌──────────────────────────────────────────────────────────────────────┐
    │                                                                      │
    │      ██╗  ██╗██╗ ██╗ ██╗ ██╗ ████████╗ ██████╗  ██████╗ ██╗          │
    │      ██║  ██║██║ ██║ ██║ ██║ ╚══██╔══╝██╔═══██╗██╔═══██╗██║          │
    │      ███████║███████║███████║   ██║   ██║   ██║██║   ██║██║          │
    │      ╚════██║╚════██║╚════██║   ██║   ██║   ██║██║   ██║██║          │
    │           ██║     ██║     ██║   ██║   ╚██████╔╝╚██████╔╝███████╗     │
    │           ╚═╝     ╚═╝     ╚═╝   ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝     |
    │                                                                      │
    │   • CORE CORE SYSTEM: ACTIVE  •  VERSION: 2.0  •  DEV: 2t5g  •       │
    └──────────────────────────────────────────────────────────────────────┘
    """)

def mostrar_menu():
    """Menú simétrico y scannable dividido por módulos funcionales."""
    print(Fore.RED + " ┌───[ 🔍 INTELLIGENCE ]───┐ ┌───[ 🌐 NET INFRA ]────┐ ┌───[ 🛠️ UTILITIES ]────┐")
    print(Fore.WHITE + "  [1] OSINT User Search       [4] Port Scanner          [7] Complex Pass Gen   ")
    print(Fore.WHITE + "  [2] IP Tracker (GEO)        [5] DNS Lookup            [8] Proxy Scraper      ")
    print(Fore.WHITE + "  [3] Host Ping Tester        [6] Local IP Discovery    [9] Clean Console      ")
    print(Fore.RED + " └─────────────────────────┘ └───────────────────────┘ └───────────────────────┘")
    print(Fore.RED + "  [0] SYSTEM SHUTDOWN")
    print(Fore.RED + "\n ➔ " + Fore.WHITE + "Selecciona una opción: ", end="")

# --- 1. MÓDULO INTELLIGENCE ---
def buscar_usuario_osint():
    print(Fore.RED + "\n[🔍] --- OSINT USER SEARCH ---")
    usuario = input(Fore.WHITE + "Introduce el nombre de usuario a verificar: ").strip()
    if not usuario:
        print(Fore.RED + "[-] El usuario no puede estar vacío.")
        esperar_tecla()
        return

    sitios = {
        "GitHub": "https://github.com/",
        "Twitter/X": "https://twitter.com/",
        "Instagram": "https://instagram.com/"
    }
    
    print(Fore.YELLOW + f"[*] Consultando plataformas para: '{usuario}'...\n")
    for plataforma, url in sitios.items():
        try:
            url_final = f"{url}{usuario}"
            respuesta = requests.get(url_final, timeout=4, headers={"User-Agent": "Mozilla/5.0"})
            if respuesta.status_code == 200:
                print(Fore.GREEN + f"[+] [ENCONTRADO] {plataforma}: {url_final}")
            else:
                print(Fore.WHITE + f"[-] [NO DISPONIBLE] {plataforma}")
        except requests.RequestException:
            print(Fore.RED + f"[!] [ERROR] No se pudo conectar con {plataforma}")
    esperar_tecla()

def rastrear_ip_geo():
    print(Fore.RED + "\n[🌐] --- IP GEO-TRACKER ---")
    ip_objetivo = input(Fore.WHITE + "Introduce la dirección IP (Dejar en blanco para tu IP actual): ").strip()
    try:
        url = f"http://ip-api.com/json/{ip_objetivo}"
        data = requests.get(url, timeout=5).json()
        
        if data.get("status") == "success":
            print(Fore.GREEN + f"\n[+] Resultados para: {data.get('query')}")
            print(Fore.WHITE + f" ├── País:      {data.get('country')} ({data.get('countryCode')})")
            print(Fore.WHITE + f" ├── Región/Edo:{data.get('regionName')}")
            print(Fore.WHITE + f" ├── Ciudad:    {data.get('city')}")
            print(Fore.WHITE + f" ├── Proveedor: {data.get('isp')}")
            print(Fore.WHITE + f" └── AS:        {data.get('as')}")
        else:
            print(Fore.RED + "[-] No se pudieron obtener datos válidos para esa IP.")
    except Exception as e:
        print(Fore.RED + f"[-] Error en la solicitud de la API: {e}")
    esperar_tecla()

def verificar_ping():
    print(Fore.RED + "\n[🛰️] --- HOST PING TESTER ---")
    host = input(Fore.WHITE + "Introduce el dominio o IP (ej. google.com): ").strip()
    if not host: return
    
    print(Fore.YELLOW + f"[*] Verificando conectividad con {host}...")
    # Comando multiplataforma (-n para Windows, -c para Linux/Mac)
    parametro = "-n 2" if os.name == "nt" else "-c 2"
    comando = f"ping {parametro} {host}"
    
    resultado = os.system(comando + " > NUL" if os.name == "nt" else comando + " > /dev/null 2>&1")
    if resultado == 0:
        print(Fore.GREEN + f"[+] {host} se encuentra ONLINE y respondiendo.")
    else:
        print(Fore.RED + f"[-] No se recibió respuesta de {host} (OFFLINE o bloqueando ICMP).")
    esperar_tecla()


# --- 2. MÓDULO NETWORK INFRASTRUCTURE ---
def escanear_puertos():
    print(Fore.RED + "\n[🔌] --- PORT SCANNER (DIAGNÓSTICO) ---")
    target = input(Fore.WHITE + "Introduce la IP o Host (ej. 127.0.0.1): ").strip()
    if not target: return
    
    puertos_comunes = [21, 22, 23, 25, 53, 80, 443, 8080, 25565]
    print(Fore.YELLOW + f"[*] Analizando puertos comunes en {target}...\n")
    
    try:
        ip_resuelta = socket.gethostbyname(target)
        for puerto in puertos_comunes:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1.0)
            resultado = sock.connect_ex((ip_resuelta, puerto))
            if resultado == 0:
                print(Fore.GREEN + f" [+][ABIERTO] Puerto {puerto} ({socket.getservbyname(puerto, 'tcp') if puerto in [21,22,23,25,53,80,443] else 'Desconocido'})")
            sock.close()
    except socket.gaierror:
        print(Fore.RED + "[-] El host no pudo ser resuelto.")
    esperar_tecla()

def lookup_dns():
    print(Fore.RED + "\n[🔮] --- DNS LOOKUP ---")
    dominio = input(Fore.WHITE + "Introduce el dominio (ej. google.com): ").strip()
    if not dominio: return
    try:
        ip_lista = socket.gethostbyname_ex(dominio)
        print(Fore.GREEN + f"\n[+] Datos de DNS para: {dominio}")
        print(Fore.WHITE + f" ├── Nombre Base: {ip_lista[0]}")
        print(Fore.WHITE + f" └── IPs Asociadas: {', '.join(ip_lista[2])}")
    except socket.gaierror:
        print(Fore.RED + "[-] No se pudo resolver el nombre de dominio.")
    esperar_tecla()

def descubrir_ip_local():
    print(Fore.RED + "\n[💻] --- LOCAL INTERFACE INFO ---")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        # No requiere conexión real, sirve para identificar la interfaz de red local activa
        s.connect(("8.8.8.8", 80))
        ip_local = s.getsockname()[0]
        s.close()
        print(Fore.GREEN + f"[+] Tu IP privada en la red local actual es: {ip_local}")
        print(Fore.WHITE + f" └── Nombre del Host Local: {socket.gethostname()}")
    except Exception as e:
        print(Fore.RED + f"[-] No se pudo determinar la configuración de red: {e}")
    esperar_tecla()


# --- 3. MÓDULO UTILITIES ---
def generar_password():
    print(Fore.RED + "\n[🔑] --- COMPLEX PASSWORD GENERATOR ---")
    try:
        longitud = int(input(Fore.WHITE + "Longitud de la contraseña (mínimo 8): "))
        if longitud < 8: longitud = 8
    except ValueError:
        longitud = 12

    caracteres = string.ascii_letters + string.digits + "!@#$%^&*"
    password = "".join(random.choice(caracteres) for _ in range(longitud))
    print(Fore.GREEN + f"\n[+] Contraseña generada de forma segura: {password}")
    esperar_tecla()

def recolectar_proxies():
    print(Fore.RED + "\n[📦] --- PROXY SCRAPER ---")
    print(Fore.YELLOW + "[*] Descargando lista pública de proxies HTTP/S...")
    try:
        url = "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all"
        respuesta = requests.get(url, timeout=10)
        lineas = respuesta.text.strip().split("\n")
        
        if lineas and len(lineas) > 1:
            with open("proxies_444.txt", "w") as f:
                f.write(respuesta.text)
            print(Fore.GREEN + f"[+] Se han recolectado {len(lineas)} proxies correctamente.")
            print(Fore.WHITE + " └── Archivo guardado como: 'proxies_444.txt'")
        else:
            print(Fore.RED + "[-] La API no devolvió proxies válidos en este momento.")
    except Exception as e:
        print(Fore.RED + f"[-] Error de conexión con el servidor de proxies: {e}")
    esperar_tecla()


# --- bucle principal de la aplicación ---
def ejecutar_suite():
    while True:
        clear_screen()
        mostrar_banner()
        mostrar_menu()
        
        opcion = input().strip()
        
        if opcion == '1': buscar_usuario_osint()
        elif opcion == '2': tracked_geo = asignar_funcion = rastrear_ip_geo()
        elif opcion == '3': verificar_ping()
        elif opcion == '4': escanear_puertos()
        elif opcion == '5': lookup_dns()
        elif opcion == '6': descubrir_ip_local()
        elif opcion == '7': generar_password()
        elif opcion == '8': recolectar_proxies()
        elif opcion == '9': clear_screen()
        elif opcion == '0':
            print(Fore.RED + "\n[!] Finalizando procesos... Cierre seguro de 444Tool finalizado. Goodbye.")
            time.sleep(1.2)
            clear_screen()
            sys.exit()
        else:
            print(Fore.RED + "\n[!] Opción no reconocida. Selecciona un número del menú.")
            time.sleep(1)

if __name__ == "__main__":
    try:
        ejecutar_suite()
    except KeyboardInterrupt:
        print(Fore.RED + "\n\n[-] Programa interrumpido de forma forzada por el usuario.")
        sys.exit()