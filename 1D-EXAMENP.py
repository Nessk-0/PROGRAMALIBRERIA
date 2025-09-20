from datetime import datetime 
import random
import time
import numpy as np 
# Lista de usuarios
usuarios = []
usuario_1 = []
usuario_existente = []
usuario = {}
# Función para imprimir el saludo y descripción del sistema
def menu():
    print("¡нσℓα \(◦'⌣'◦)/ вιєηνєηι∂α/σ/є αℓ ѕιѕтємα єη ℓíηєα ∂є ρяéѕтαмσѕ ∂є ℓιвяσѕ ∂є ℓα ℓιвяєяíα ѕgнιвℓι")
    print("ρσ∂яá єѕ¢σgєя αℓgúη ℓιвяσ qυє єѕтє ∂ιѕρσηιвℓє у ℓℓєνáяѕєℓσ ραяα qυє ℓσ ρυє∂α ℓєєя ¢óмσ∂αмєηтє😌.")
    print("тιєηє υη мáχιмσ ∂є 7 ∂íαѕ σ ℓє ¢σвяαмσѕ (◔‸◔ )")
    print("༼ つ ◕_◕ ༽つмєηυ")
    print("1. νєя ¢αтáℓσgσ ∂є ℓιвяσѕ")
    print("2. ρє∂ιя υη ℓιвяσ")
    print("3. ∂єνσℓνєя υη ℓιвяσ")
    print("4. ѕαℓιя")
    option = input("𝙸𝚗𝚝𝚛𝚘𝚍𝚞𝚣𝚌𝚊 𝚎𝚕 𝚗ú𝚖𝚎𝚛𝚘 𝚍𝚎 𝚕𝚊 𝚘𝚙𝚌𝚒ó𝚗 𝚍𝚎𝚜𝚎𝚊𝚍𝚊: ")
    return option
# Función para imprimir el catálogo de libros
def imprimir_catalogo(catalogo):
    print("𝙲𝚊𝚝á𝚕𝚘𝚐𝚘 𝚍𝚎 𝚕𝚒𝚋𝚛𝚘𝚜:\n")
    print("{:<8} {:<35} {:<25} {:<10} {:<25} {:<25} {}".format("ID", "Título", "Autor", "Año", "Lugar", "Género", "Estatus"))
    for libro in catalogo[1:]:
        print("{:<8} {:<35} {:<25} {:<10} {:<25} {:<25} {}".format(libro[0], libro[1], libro[2], libro[3], libro[4], libro[5], libro [6]))
# Función para imprimir la lista de usuarios
def imprimir_usuarios(usuario_1):
    print("Imprimir usuarios:\n")
    print("{:<8} {:<20} {:<10} {:<20} {:<20} {:<25} {:<20} {:<15} {}".format('id_usuario', 'nombre', 'edad', 'direccion', 'telefono', 'codigo', 'fecha_prestamo','multas','prestamos_exitoso'))
    for usuario in usuario_1[1:]:
        print("{:<8} {:<20} {:<10} {:<20} {:<20} {:<25} {:<20} {:<15} {}".format(usuario[0], usuario[1], usuario[2], usuario[3], usuario[4], usuario[5], usuario[6], usuario[7], usuario[8]))
# Función para hacer el préstamo de un libro
def hacer_prestamo(catalogo, codigo):
    nombre_usuario = input("𝙸𝚗𝚐𝚛𝚎𝚜𝚎 𝚜𝚞 𝚗𝚘𝚖𝚋𝚛𝚎 𝚌𝚘𝚖𝚙𝚕𝚎𝚝𝚘:")
    edad_usuario = input("𝙸𝚗𝚐𝚛𝚎𝚜𝚎 𝚜𝚞 𝚎𝚍𝚊𝚍:")
    direccion_usuario = input("𝙸𝚗𝚐𝚛𝚎𝚜𝚎 𝚜𝚞 𝚍𝚒𝚛𝚎𝚌𝚌𝚒ó𝚗:")
    telefono_usuario = input("𝙸𝚗𝚐𝚛𝚎𝚜𝚎 𝚜𝚞 𝚗ú𝚖𝚎𝚛𝚘 𝚍𝚎 𝚝𝚎𝚕é𝚏𝚘𝚗𝚘:")
    # Verificar si el usuario ya existe en la lista de usuarios
    usuario_existente = None
    for usuario in usuarios:
        if usuario['telefono'] == telefono_usuario:
            usuario_existente = usuario
            break

    if usuario_existente is None:
        # Generar un nuevo ID de usuario si el usuario no existe en la lista
        nuevo_id_usuario = random.randint(10000, 99999)
        usuario = {
            'id_usuario': nuevo_id_usuario,
            'nombre': nombre_usuario,
            'edad': edad_usuario,
            'direccion': direccion_usuario,
            'telefono': telefono_usuario,
            'libros_en_prestamo': []
        }
        usuarios.append(usuario) 
    else:
        # Usar el ID de usuario existente si el usuario ya está en la lista
        usuario = usuario_existente
    # Verificar si el usuario ya tiene un libro en préstamo
    if codigo in usuario['libros_en_prestamo']:
        print("𝙻𝚘 𝚜𝚎𝚗𝚝𝚒𝚖𝚘𝚜, 𝚗𝚘 𝚙𝚞𝚎𝚍𝚎 𝚙𝚎𝚍𝚒𝚛 𝚖á𝚜 𝚍𝚎 𝚞𝚗 𝚕𝚒𝚋𝚛𝚘 𝚎𝚗 𝚙𝚛é𝚜𝚝𝚊𝚖𝚘 𝚊 𝚕𝚊 𝚟𝚎𝚣. ๏̯͡๏ \n")
        return
    # Buscar el libro en el catálogo por su código
    for libro in catalogo[1:]:
        if libro[0] == int(codigo):
            if libro[6] == "Disponible":
                # Actualizar la información del usuario y del libro
                libro[6] = "Prestado"
                usuario['libros_en_prestamo'].append(codigo)
                usuario['codigo'] = int(codigo)
                usuario['fecha_prestamo'] = time.strftime("%d/%m/%y")
                usuario['multas'] = 0
                usuario['prestamos_exitosos'] = 0
                # Imprimir información del préstamo
                print("𝙴𝚕 𝚕𝚒𝚋𝚛𝚘 {} 𝚑𝚊 𝚜𝚒𝚍𝚘 𝚙𝚛𝚎𝚜𝚝𝚊𝚍𝚘 𝚌𝚘𝚗 é𝚡𝚒𝚝𝚘 𝚊 {} 𝚜𝚞 𝙸𝙳 𝚍𝚎 𝚞𝚜𝚞𝚊𝚛𝚒𝚘 𝚎𝚜 {} ૮ ˶ᵔ ᵕ ᵔ˶ ა.\n".format(libro[1], usuario['nombre'], usuario['id_usuario']))
                print('𝐅𝐞𝐜𝐡𝐚 𝐝𝐞 𝐩𝐫é𝐬𝐭𝐚𝐦𝐨 ʕ•ᴥ•ʔ:')
                print(usuario['fecha_prestamo'])
                print("𝙰 𝚌𝚘𝚗𝚝𝚒𝚗𝚞𝚊𝚌𝚒ó𝚗 𝚜𝚎 𝚖𝚞𝚎𝚜𝚝𝚛𝚊 𝚕𝚊 𝚕𝚒𝚜𝚝𝚊 𝚍𝚎 𝚕𝚒𝚋𝚛𝚘𝚜 𝚊𝚌𝚝𝚞𝚊𝚕𝚒𝚣𝚊𝚍𝚊 𝚙𝚘𝚛 𝚜𝚞 𝚙𝚛é𝚜𝚝𝚊𝚖𝚘")
                print("{:<8} {:<35} {:<25} {:<10} {:<25} {:<25} {}".format("ID", "Título", "Autor", "Año", "Lugar", "Género", "Estatus"))
                for libro in catalogo[1:]:
                    print("{:<8} {:<35} {:<25} {:<10} {:<25} {:<25} {}".format(libro[0], libro[1], libro[2], libro[3], libro[4], libro[5], libro [6]))
                # Agregar información del usuario a la matriz usuario_1
                a = np.array([usuario['id_usuario'], usuario['nombre'], usuario['edad'], usuario['direccion'], usuario['telefono'], usuario['codigo'], usuario['fecha_prestamo'], usuario['multas'], usuario ['prestamos_exitosos']])
                usuario_1.append(a)
            else:
                print("𝙻𝚘 𝚜𝚎𝚗𝚝𝚒𝚖𝚘𝚜, 𝚎𝚕 𝚕𝚒𝚋𝚛𝚘 {} 𝚗𝚘 𝚎𝚜𝚝á 𝚍𝚒𝚜𝚙𝚘𝚗𝚒𝚋𝚕𝚎 𝚙𝚊𝚛𝚊 𝚙𝚛é𝚜𝚝𝚊𝚖𝚘 (╥﹏╥).\n".format(libro[1]))
            return
    print("𝙴𝚕 𝚌ó𝚍𝚒𝚐𝚘 𝚒𝚗𝚐𝚛𝚎𝚜𝚊𝚍𝚘 𝚍𝚎𝚕 𝚕𝚒𝚋𝚛𝚘 𝚗𝚘 𝚎𝚜 𝚟á𝚕𝚒𝚍𝚘 (︶︹︺).\n")
    # Función para devolver un libro prestado
def devolver_libro(usuarios, codigo, fecha_entrega):
    telefono_usuario = input("Introduce tu número de teléfono: ")
    for user in usuario_1[1:]:
        if user[0] == codigo: #Condición para encontrar el usuario
            inicio = datetime.strptime(fecha_entrega, "%d/%m/%y")
            fin = datetime.strptime(user[6], "%d/%m/%y")
            dif = inicio.date() - fin.date()
            if (dif.days < 7):
                print("𝙽𝚘 𝚛𝚎𝚋𝚊𝚜ó 𝚎𝚕 𝚝𝚒𝚎𝚖𝚙𝚘, 𝚕𝚊 𝚎𝚗𝚝𝚛𝚎𝚐𝚊 𝚜𝚎 𝚑𝚊 𝚛𝚎𝚊𝚕𝚒𝚣𝚊𝚍𝚘 𝚌𝚘𝚗 é𝚡𝚒𝚝𝚘 ╰(▔∀▔)╯")
                prestamos = {} 
                prestamos['usuario'] = user[0]
                prestamos['codigo'] = int(codigo)
                prestamos['fecha_entrega'] = fecha_entrega
                for usuario in usuarios:
                    if usuario['telefono'] == telefono_usuario:
                        if codigo in usuario['libros_en_prestamo']:
                            # Actualizar la información del usuario y del libro
                            libro[6] = "Disponible"
                            usuario['libros_en_prestamo'].remove(codigo)
                            usuario['codigo'] = None
                            usuario['fecha_prestamo'] = None
                for libro in catalogo[1:]:
                    if libro[0] == int(user[5]):
                        titulo_libro = libro [1]
                        print("𝐄𝐥 𝐥𝐢𝐛𝐫𝐨 {} 𝐡𝐚 𝐬𝐢𝐝𝐨 𝐝𝐞𝐯𝐮𝐞𝐥𝐭𝐨 𝐩𝐨𝐫 {} 𝐬𝐮  𝐈𝐃 𝐝𝐞 𝐮𝐬𝐮𝐚𝐫𝐢𝐨 𝐞𝐬 {} ʕ•ᴥ•ʔ. \n".format(titulo_libro, user[1], user[0]))
                        libro[6] = "Disponible"
                for usuario in usuarios: 
                    if usuario['id_usuario'] == codigo:
                        usuario['libros_en_prestamo'] = []
                print ("𝙰 𝚌𝚘𝚗𝚝𝚒𝚗𝚞𝚊𝚌𝚒ó𝚗 𝚜𝚎 𝚖𝚞𝚎𝚜𝚝𝚛𝚊 𝚕𝚊 𝚕𝚒𝚜𝚝𝚊 𝚍𝚎 𝚕𝚒𝚋𝚛𝚘𝚜 𝚊𝚌𝚝𝚞𝚊𝚕𝚒𝚣𝚊𝚍𝚊 𝚙𝚘𝚛 𝚜𝚞 𝚍𝚎𝚟𝚘𝚕𝚞𝚌𝚒ó𝚗")
                print("{:<8} {:<35} {:<25} {:<10} {:<25} {:<25} {}".format("ID", "Título", "Autor", "Año", "Lugar", "Género", "Estatus"))
                for user_2 in usuario_1[1:]:
                    if user_2[0] == codigo: #Condición para encontrar el usuario
                        user_2[8] = (int(user_2[8]) + 1);                     
                for libro in catalogo[1:]:
                    print("{:<8} {:<35} {:<25} {:<10} {:<25} {:<25} {}".format(libro[0], libro[1], libro[2], libro[3], libro[4], libro[5], libro [6]))
                imprimir_usuarios(usuario_1)
            else:
                titulo_libro = ''
                for libro in catalogo[1:]:
                    if libro[0] == int(user[5]):
                        titulo_libro = libro[1]
                        break
                print("𝙴𝚕 𝚕𝚒𝚋𝚛𝚘 {} 𝚐𝚎𝚗𝚎𝚛𝚘 𝚞𝚗𝚊 𝚖𝚞𝚕𝚝𝚊 𝚍𝚎 $𝟸𝟶 𝚢𝚊 𝚚𝚞𝚎 {} 𝚛𝚎𝚋𝚊𝚜𝚘 𝚎𝚕 𝚝𝚒𝚎𝚖𝚙𝚘 𝚕𝚒𝚖𝚒𝚝𝚎 𝚍𝚎 𝚕𝚊 𝚏𝚎𝚌𝚑𝚊 𝚍𝚎 𝚎𝚗𝚝𝚛𝚎𝚐𝚊  ☹.\n".format(titulo_libro, user[1]))
                libro[6] = "Disponible"; 
                print ("𝙰 𝚌𝚘𝚗𝚝𝚒𝚗𝚞𝚊𝚌𝚒ó𝚗 𝚜𝚎 𝚖𝚞𝚎𝚜𝚝𝚛𝚊 𝚕𝚊 𝚕𝚒𝚜𝚝𝚊 𝚍𝚎 𝚕𝚒𝚋𝚛𝚘𝚜 𝚊𝚌𝚝𝚞𝚊𝚕𝚒𝚣𝚊𝚍𝚊 𝚙𝚘𝚛 𝚜𝚞 𝚍𝚎𝚟𝚘𝚕𝚞𝚌𝚒ó𝚗")
                print("{:<8} {:<35} {:<25} {:<10} {:<25} {:<25} {}".format("ID", "Título", "Autor", "Año", "Lugar", "Género", "Estatus"))
                for libro in catalogo[1:]:
                    print("{:<8} {:<35} {:<25} {:<10} {:<25} {:<25} {}".format(libro[0], libro[1], libro[2], libro[3], libro[4], libro[5], libro [6]))
                for user_3 in usuario_1[1:]:
                    if user_3[0] == codigo: #Condición para encontrar el usuario
                        user_3[7] = int(user_3[7]) + 1;
                        break 
                imprimir_usuarios(usuario_1)       
        else:
            print("𝐔𝐬𝐮𝐚𝐫𝐢𝐨 𝐧𝐨 𝐞𝐧𝐜𝐨𝐧𝐭𝐫𝐚𝐝𝐨 (︶︹︺) ")
    return 
# Catálogo de libros
catalogo = [('ID', 'Titulo', 'Autor', 'Año', 'Lugar', 'Género','Estatus'),
              [563560, 'Maravilloso Desastre', 'Jamie McGuire', 2011, 'Estados Unidos', 'Novela','Disponible'], 
              [476350, 'Choque de Reyes', 'George R. R. Martin', 1998, 'Estados Unidos', 'Fantasía','Disponible'], 
              [575730, 'Juego de Tronos', 'George R. R. Martin', 1996, 'Estados Unidos', 'Fantasía','Disponible'],
              [958420, 'Tormenta de Espadas', 'George R. R. Martin', 2000, 'Estados Unidos', 'Fantasía','Disponible'],
              [954740, 'The Maze Runner', 'James Dashner', 2009, 'Estados Unidos', 'Ciencia Ficción','Disponible'],
              [957640, 'Harry Potter y la Piedra Filosofal', 'J.K.Rowling', 1997, 'Reino Unido', 'Fantasía','Disponible'],
              [847330, 'La Insoportable Levadad del Ser', 'Milan Kundera', 1984, 'República Checa', 'Novela filosófica','Disponible'],
              [868460, 'El Castillo Ambulante', 'Diana Wynne Jones', 1986, 'Reino Unido', 'Fantasía','Disponible'],
              [676740, 'El Chico de las Estrella', 'Chris Pueyo', 2015, 'España', 'Novela Juvenil','Disponible'],
              [574570, 'Anna Vestida de Sangre', 'Kendare Blake', 2013, 'Estados Unidos', 'Novela Juvenil','Disponible'],
              [575738, 'Hija de Humo y Hueso', 'Laini Taylor', 2012, 'Estados Unidos', 'Novela Juvenil','Disponible'],
              [374350, 'La Sombra', 'John Katzenbach', 2010, 'Estados Unidos', 'Misterio','Disponible'],
              [957670, 'Tu Negocio Siempre a la Moda', 'Laura Erre', 2021, 'México', 'Negocios','Disponible'],
              [296200, 'Boulevard', 'Flor M.Salvador', 2022, 'México', 'Novela Juvenil','Disponible'],
              [195750, 'Los Ocho Vestidos de Dior', 'Jade Beer', 2022, 'Reino Unido', 'Novela','Disponible'],
              [275350, 'La Selección', 'Kiera Cass', 2012, 'Estados Unidos', 'Novela Juvenil','Disponible'],
              [357540, 'Luna de Plutón', 'Angel David Revilla', 2016, 'España', 'Ciencia Ficción','Disponible'],
              [165640, 'Mi Policía', 'Bethan Roberts', 2021, 'Reino Unido', 'Novela Dramatica','Disponible'],
              [272640, 'Cementerio de Animales', 'Stephen King', 1983, 'Estados Unidos', 'Terror','Disponible'],
              [658750, 'Firelight', 'Sophie Jordan', 2011, 'Estados Unidos ', 'Novela Juvenil','Disponible'], 
              [373570, 'Los Recuerdos del Porvenir', 'Elena Garro', 1963, 'México ', 'Ficción','Disponible'],]

usuario_1 = [('id_usuario', 'nombre', 'edad', 'direccion', 'telefono', 'codigo', 'fecha_prestamo','multas','prestamos_exitoso')]
prestamos = [('usuario', 'codigo', 'fecha_entrega')]

def main():
    while True:
        #imprimir_saludo()
        option=menu()
        if option == '1':
            imprimir_catalogo(catalogo)
        elif option == '2':
            codigo=input("𝙸𝚗𝚝𝚛𝚘𝚍𝚞𝚣𝚌𝚊 𝚎𝚕 𝚒𝚍 𝚍𝚎𝚕 𝚕𝚒𝚋𝚛𝚘 (´･ᴗ･`): ")
            hacer_prestamo(catalogo, codigo)
        elif option == '3':
            codigo=input("𝙸𝚗𝚝𝚛𝚘𝚍𝚞𝚣𝚌𝚊 𝚜𝚞 𝚒𝚍 𝚍𝚎 𝚞𝚜𝚞𝚊𝚛𝚒𝚘 („• ֊ •„): ")
            fecha_entrega = input("(⌒‿⌒)𝙸𝚗𝚝𝚛𝚘𝚍𝚞𝚣𝚌𝚊 𝚕𝚊 𝚏𝚎𝚌𝚑𝚊 𝚍𝚎 𝚎𝚗𝚝𝚛𝚎𝚐𝚊 𝚍𝚎 𝚕𝚊 𝚜𝚒𝚐𝚞𝚒𝚎𝚗𝚝𝚎 𝚖𝚊𝚗𝚎𝚛𝚊: 𝙳𝙳/𝙼𝙼/𝙰𝙰:")
            devolver_libro(usuarios, codigo, fecha_entrega)
        elif option == '4':
            print ('gяα¢ιαѕ ρσя нα¢єя υѕσ ∂єℓ ѕιѕтємα ∂є ℓα ℓιвяєяíα ѕgнιвℓι, нαѕтα ρяσηтσ (ﾉ◕ヮ◕)ﾉ*:･ﾟ✧')
            break  
    return
main()