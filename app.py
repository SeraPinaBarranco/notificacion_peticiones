#importa la libreria para hacer consultas a la base de datos oracle
import _cffi_backend
import cryptography
import oracledb



start_date = None
end_date = None

#Obtener el usuario logeado en el sistema operativo
import getpass

#Usuario logeado en el sistema operativo
usuario = getpass.getuser()


#Crea una funciÃ³n que pida por consola fecha de inicio y fin con formato DD/MM/YYYY
def get_date_range():
    

    """Crea un input que pida por consola si quieres ingresar el nÃºmero profesional o no, si el usuario ingresa "si" se le pedirÃ¡ que ingrese el nÃºmero profesional, si el usuario ingresa "no" se le pedirÃ¡ que ingrese la fecha de inicio y fin"""
    opcion = input("Â¿Desea ingresar el nÃºmero profesional? (si/no): ")
    if opcion == "s" or opcion == "S" or opcion == "Si" or opcion == "SI":
        numero_profesional = str(input("Ingrese el numero profesional (puede ingresar varios separados por coma): ").strip())
        
        start_date = input("Ingrese la fecha de inicio (DD/MM/YYYY): ")
        end_date = input("Ingrese la fecha de fin (DD/MM/YYYY): ")
        query_database_profesional(start_date, end_date, numero_profesional)
    else:
        start_date = input("Ingrese la fecha de inicio (DD/MM/YYYY): ")
        end_date = input("Ingrese la fecha de fin (DD/MM/YYYY): ")
        query_database(start_date, end_date)


"""Crea la funciÃ³n query_database_profesional(numero_profesional, start_date, end_date) que se conecte a la base de datos oracle y ejecute la consulta con las fechas ingresadas y el nÃºmero profesional ingresado, la consulta debe mostrar tÃ­ldes"""
def query_database_profesional(start_date, end_date, numero_profesional):
    # Configura la conexion a la base de datos en modo thin.
    oracledb.defaults.fetch_lobs = False
    connection = oracledb.connect(
        user="eurocop",
        password="copLEGA2022",
        dsn="10.1.55.111:1521/eucop",
    )
    cursor = connection.cursor()

    # Permite uno o varios numeros profesionales separados por coma, punto y coma o espacios.
    numeros_profesionales = [n.strip() for n in numero_profesional.replace(";", ",").split(",") if n.strip()]
    if len(numeros_profesionales) == 1 and " " in numeros_profesionales[0]:
        numeros_profesionales = [n.strip() for n in numeros_profesionales[0].split() if n.strip()]

    if not numeros_profesionales:
        print("No ingreso un numero profesional valido.")
        return

    placeholders = ", ".join([f":np{i}" for i in range(len(numeros_profesionales))])

    query = f"""select
                    personalvi2_.numeroProfesional as numeroProfesional,
                    case
                        when solicitudDias.autorizadoSN=1 then 'Si'
                        else 'No'
                    end as autorizadoSn,
                    case
                        when solicitudDias.denagadoSN=1 then 'Si'
                        else 'No'
                    end as denegadoSn,
                    to_char(solicitudDias.fechaSolicitada,
                    'DD/MM/YYYY') as fechaSolicitada,
                    DBMS_LOB.SUBSTR( solicitudDias.observaciones, 8192, 1 ) as observaciones,
                    datocontac4_.txValor as email,
                    to_char(solicitudDias.contestacion) as contestacion
                from
                    solicitudDias solicitudDias
                left outer join
                    Personal personal1_
                        on solicitudDias.personal_id=personal1_.personal_id
                left outer join
                    PersonalView personalvi2_
                        on personal1_.personal_id=personalvi2_.personal_id
                left outer join
                    Personal_Dato_Contacto personalda3_
                        on personalvi2_.personal_id=personalda3_.personal_id
                left outer join
                    Dato_Contacto datocontac4_
                        on personalda3_.datoContacto_id=datocontac4_.dc_id
                where datocontac4_.tipo_dato_contacto_id=28868
                    and (solicitudDias.fechaSolicitada>=to_date(:sd, 'DD/MM/YYYY')
                    and solicitudDias.fechaSolicitada<=to_date(:ed, 'DD/MM/YYYY')+1)
                    and (
                        solicitudDias.autorizadoSN=1
                        or solicitudDias.denagadoSN=1
                    )
                    and to_char(personalvi2_.numeroProfesional) in ({placeholders})
            """

    params = {'sd': start_date, 'ed': end_date}
    for i, numero in enumerate(numeros_profesionales):
        params[f"np{i}"] = numero

    cursor.execute(query, params)
    results = cursor.fetchall()

    cursor.close()
    connection.close()

    if len(results) == 0:
        print("No se encontraron resultados para el numero profesional ingresado y el rango de fechas.")
        exit()
    else:
        export_to_excel(results)
#Crea una funciÃ³n que se conecte a la base de datos oracle y ejecute la consulta con las fechas ingresadas
def query_database(start_date, end_date):
    # Configura la conexiÃ³n a la base de datos en modo thin, los datos de conexiÃ³n estan en el archivo .env la consulta debe mostrar tÃ­ldes
    oracledb.defaults.fetch_lobs = False
    connection = oracledb.connect(
        user="eurocop",
        password="copLEGA2022",
        dsn="10.1.55.111:1521/eucop", 
    )
    
    cursor = connection.cursor()
    
    # Ejecuta la consulta con las fechas ingresadas, la consulta estÃ¡ en el archivo query.sql
   
    query = """
                select
                    personalvi2_.numeroProfesional as numeroProfesional,
                    case 
                        when solicitudDias.autorizadoSN=1 then 'SÃ­' 
                        else 'No' 
                    end as autorizadoSn,
                    case 
                        when solicitudDias.denagadoSN=1 then 'SÃ­' 
                        else 'No' 
                    end as denegadoSn,
                    to_char(solicitudDias.fechaSolicitada,
                    'DD/MM/YYYY') as fechaSolicitada,
                    DBMS_LOB.SUBSTR( solicitudDias.observaciones, 8192, 1 ) as observaciones,
                    datocontac4_.txValor as email,
                    to_char(solicitudDias.contestacion) as contestacion
                from
                    solicitudDias solicitudDias 
                left outer join
                    Personal personal1_ 
                        on solicitudDias.personal_id=personal1_.personal_id 
                left outer join
                    PersonalView personalvi2_ 
                        on personal1_.personal_id=personalvi2_.personal_id 
                left outer join
                    Personal_Dato_Contacto personalda3_ 
                        on personalvi2_.personal_id=personalda3_.personal_id 
                left outer join
                    Dato_Contacto datocontac4_ 
                        on personalda3_.datoContacto_id=datocontac4_.dc_id 
                where datocontac4_.tipo_dato_contacto_id=28868 
                
                    
                    and (solicitudDias.fechaSolicitada>=to_date(:sd, 'DD/MM/YYYY') 
                    and solicitudDias.fechaSolicitada<=to_date(:ed, 'DD/MM/YYYY')+1)
                
                     and (
                        solicitudDias.autorizadoSN=1 
                        or solicitudDias.denagadoSN=1
                    )
              
      
            """
    


    cursor.execute(query, {'sd': start_date, 'ed': end_date})
    results = cursor.fetchall()

    # Imprime los resultados y los guarda en una variable para exportar a excel
    #results = []
    # for row in cursor:
    #     #print(row)

    #     results.append(row)

    # Cierra la conexiÃ³n
    cursor.close()
    connection.close()
    export_to_excel(results)

#Funcion que exporta los datos de la consulta que se genera en query_database(start_date, end_date) a un archivo excel 
def export_to_excel(datos):
    # Utiliza la libreria pandas para exportar los datos a un archivo excel
    import pandas as pd
    # Crea un dataframe con los datos de la consulta
    df = pd.DataFrame(datos)
    # Agrega los nombres de las columnas al dataframe
    df.columns = ['numeroProfesional', 'autorizadoSn', 'denegadoSn', 'fechaSolicitada', 'observaciones', 'email', 'contestacion']
    
    """Elimina del modelo de datos la fila que en la columna contestaciÃ³n tenga el valor 'ANULADA POR PETICIÃ“N' sin importar mayÃºsculas o minÃºsculas, es decir, si la columna contestaciÃ³n tiene el valor 'anulada por peticiÃ³n' o 'ANULADA POR PETICIÃ“N' o 'Anulada Por PeticiÃ³n' debe ser eliminada del modelo de datos"""
    df = df[~df['contestacion'].str.contains('Anulada por peticiÃ³n', case=False, na=False)]


    #Cambia SÃƒÂ­ por Si en la columna autorizadoSn y DenegadoSn
    df['autorizadoSn'] = df['autorizadoSn'].replace('SÃƒÂ­', 'Si') 
    df['denegadoSn'] = df['denegadoSn'].replace('SÃƒÂ­', 'Si')

    #Crea la carpeta Notificar en el escritorio del usuario si no existe
    import os 
    os.makedirs(f'D:\\Users\\{usuario}\\Desktop\\Notificar', exist_ok=True)

    # Exporta el dataframe a un archivo excel, el archivo lo quiero en la ruta Documentos de Windows D:\Users\spina\Desktop, el usuario es el valor de la variable usuario, el nombre del archivo debe ser output.xlsx, si el archivo ya existe debe ser sobrescrito
    df.to_excel(f'D:\\Users\\{usuario}\\Desktop\\Notificar\\output.xlsx', index=False)
    print(f'Archivo exportado a D:\\Users\\{usuario}\\Desktop\\Notificar\\output.xlsx')


   

if __name__ == "__main__":  
    get_date_range()
