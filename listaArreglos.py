empleados = ["ana", "juan", "pedro", "maria", "luis"]
salarios = [200000, 250000,180000]

# print (empleados[0])
# empleados.append("Wilder")
# empleados.remove("luis")
# print (empleados[4])

# for empleado in empleados:
#     print(empleado)
    
# empleado={
#     "nombre":"Wilder",
#     "cargo":"Auxiliar desarrollo",
#     "salario": 250000,
#     "activo": True
# }    
# print (empleado["nombre"])
# print (empleado["salario"])

# empleado["salario"]=2600000
# empleado["area"]= "RRHH"
# print (empleado["salario"])
# print (empleado["area"])

# empleados=[
#     {"nombre": "Ana", "area": "RRHH", "activo": True},
#     {"nombre": "Wilder", "area": "TI", "activo": True},
#     {"nombre": "Luis", "area": "TI", "activo": False}
# ]

# # for e in empleados:
# #     if e["activo"]:
# #         print(e["nombre"])
        
# for e in empleados:
#     if e["area"]:
#         print(e["activo"])
        
        
# emplyoment=[
#     {"nombre": "Wilder", "cargo": "TI", "salario": 2500000},
#     {"nombre": "Laura", "cargo": "Enfermera", "salario":1900000},
#     {"nombre": "Sara", "cargo": "Cahera", "salario": 2100000}
# ]
# for e in emplyoment:
#     if e["salario"]>2000000:
#         print(e["nombre"])


empresa=[
    {"nombre": "wilder", "cargo": "TI", "salario": 100000, "activo": True},
    {"nombre": "ana", "cargo": "salud", "salario": 1050, "activo": True},
    {"nombre": "larua", "cargo":"salud", "salario":100000 ,"activo": True},
    {"nombre": "sara", "cargo":"TI", "salario":10000, "activo": False},
    {"nombre": "mafe", "cargo": "informal", "salario":5000, "activo":False},
    {"nombre": "angie", "cargo":"salud", "salario":100000 ,"activo": False},
]

# for e in empresa:
#     if e["salario"]>5100 and not e["activo"]:
#         print(e["nombre"])
    
# for e in empresa:
#     if not e["activo"]:
#         print(e["nombre"])
        
# for e in empresa:
#     if 5000 <= e["salario"] <=20000:
#         print(e["nombre"])

# for e in empresa:
#     if e["cargo"]== "TI":
#         print(e["nombre"])
        
# for e in empresa:
#     if not e["activo"] and e["cargo"]=="salud":
#         print(e["nombre"])

# for e in empresa:
#     if e["activo"]:
#         print(e["nombre"], "está activo")
#     else:
#         print(e["nombre"], "está inactivo")
        
# for e in empresa:
#     if e["salario"]>50000:
#         print(e["nombre"], "tu salario es alto")
#     elif e["salario"] >=10000:
#         print(e["nombre"], "tu salario es medio")
#     else:
#         print(e["nombre"], "tu salario es bajo")
        
# for e in empresa:
#     if e["cargo"] == "TI":
#         if e["salario"] > 50000 and e["activo"]:
#             print(e["nombre"])

# for e in empresa:
#     if "salario" in e and e["salario"] > 5000:
#         print(e["nombre"])

for e in empresa:
    if e["activo"] and e["salario"]>20000:
        print(e["nombre"])
        
print("//////////")
for e in empresa:
    if e["cargo"] !="TI":
        print(e["nombre"])
        
print("//////////")
for e in empresa:
    if e["activo"]:
        print(e["nombre"])
print("//////////")

total_activos= sum(
    persona["salario"]
    for persona in empresa
    if persona["activo"]
)
print(total_activos)

print("//////////")

for e in empresa:
    if not e["activo"] and e["cargo"]=="informal":
        print (e["nombre"])
