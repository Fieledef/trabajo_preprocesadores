from getpass import getpass

cuentas = {
    "juan":  {"pin": "1111", "saldo": 1500, "historial": []},
    "maria": {"pin": "2222", "saldo": 2500, "historial": []},
    "admin": {"pin": "1234", "saldo": 5000, "historial": []},
}

def menu():
    print("\n1) Saldo\n2) Retirar\n3) Depositar\n4) Transferir\n5) Historial\n6) Salir")

def fmon(x): return f"S/. {x:,.2f}"
def reg(u, t): cuentas[u]["historial"].append(t)

def login():
    u = input("Usuario: ").strip()
    if u not in cuentas: return None
    for _ in range(3):
        if getpass("PIN: ") == cuentas[u]["pin"]: return u
        print("PIN incorrecto.")
    return None

def saldo(u): print("Saldo:", fmon(cuentas[u]["saldo"]))

def retirar(u):
    try: m = float(input("Retirar: S/. "))
    except: return print("Monto inválido.")
    if m <= 0 or m > cuentas[u]["saldo"]: return print("Monto no válido.")
    cuentas[u]["saldo"] -= m; reg(u, f"Retiro {fmon(m)} | {fmon(cuentas[u]['saldo'])}")
    saldo(u)

def depositar(u):
    try: m = float(input("Depositar: S/. "))
    except: return print("Monto inválido.")
    if m <= 0: return print("Monto no válido.")
    cuentas[u]["saldo"] += m; reg(u, f"Depósito {fmon(m)} | {fmon(cuentas[u]['saldo'])}")
    saldo(u)

def transferir(u):
    d = input("Destino: ").strip()
    if d not in cuentas or d == u: return print("Cuenta no válida.")
    try: m = float(input("Monto: S/. "))
    except: return print("Monto inválido.")
    if m <= 0 or m > cuentas[u]["saldo"]: return print("Monto no válido.")
    cuentas[u]["saldo"] -= m; cuentas[d]["saldo"] += m
    reg(u, f"Transf. a {d} -{fmon(m)} | {fmon(cuentas[u]['saldo'])}")
    reg(d, f"Recibido de {u} +{fmon(m)} | {fmon(cuentas[d]['saldo'])}")
    saldo(u)

def historial(u):
    h = cuentas[u]["historial"]
    if not h: return print("Sin transacciones.")
    for i, l in enumerate(h, 1): print(i, l)

def cajero():
    u = login()
    if not u: return
    while True:
        menu()
        o = input("Opción: ")
        if o == "1": saldo(u)
        elif o == "2": retirar(u)
        elif o == "3": depositar(u)
        elif o == "4": transferir(u)
        elif o == "5": historial(u)
        elif o == "6": break
        else: print("Inválido.")

if __name__ == "__main__":
    cajero()
