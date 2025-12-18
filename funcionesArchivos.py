empresa=[
    {"nombre": "wilder", "cargo": "TI", "salario": 100000, "activo": True},
    {"nombre": "ana", "cargo": "salud", "salario": 1050, "activo": True},
    {"nombre": "larua", "cargo":"salud", "salario":100000 ,"activo": True},
    {"nombre": "sara", "cargo":"TI", "salario":10000, "activo": False},
    {"nombre": "mafe", "cargo": "informal", "salario":5000, "activo":False},
    {"nombre": "angie", "cargo":"salud", "salario":100000 ,"activo": False},
]

# def obtener_salarios_activos(empresa):
#     return sum(
#         e.get("salario", 0)
#         for e in empresa
#         if e.get("activo")
#     )
    
# total = obtener_salarios_activos(empresa)
# print(total)

# with open ("activos.txt", "w") as f:
#     for e in empresa:
#         if e["activo"]:
#             f.write(e["nombre"]+ "\n")

# with open ("activos.txt", "r") as f:
#     for linea in f:
#         print(linea.strip())
        
# def empleadosInactivos(empresa):
#     activos=[]
#     for e in empresa:
#         if e.get("activo"):
#             activos.append(e)
#     return activos
    
    
# print(empleadosInactivos(empresa))

# def empleadosActivos(empresa):
#     activos=0
#     for e in empresa:
#         if e.get("activo"):
#             activos +=1
#     return activos

# total= empleadosActivos(empresa)
# print (total)

# def empleadosInactivos(empresa):
#     inactivos=0
#     for e in empresa:
#         if not e.get("activo"):
#             inactivos  +=1
#     return inactivos

# totalInactivos=empleadosInactivos(empresa)
# print(totalInactivos)

# def empleadosInactivos(empresa):
#     inactivos=[]
#     for e in empresa:
#         if not e.get("activo"):
#             inactivos.append(e["nombre"]+ " - " + e["cargo"])
#     return inactivos        

# total= empleadosInactivos(empresa)
# print(total)
    
def empleadosInactivos(empresa):
    total=0
    for e in empresa:
        if not e.get("activo"):
            total +=1
    return total

totalInactivos= empleadosInactivos(empresa)
print(totalInactivos)

with open ("inactivos.txt", "w") as f:
    for e in empresa:
        if not e["activo"]:
            f.write(e["nombre"]+ "\n")

with open("inactivos.txt", "r") as f:
    for linea in  f:
        print(linea.strip())