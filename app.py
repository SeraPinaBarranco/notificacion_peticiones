#importa la libreria para hacer consultas a la base de datos oracle
import oracledb

start_date = None
end_date = None

#Obtener el usuario logeado en el sistema operativo
import getpass

#Usuario logeado en el sistema operativo
usuario = getpass.getuser()




#Crea una función que pida por consola fecha de inicio y fin con formato DD/MM/YYYY
def get_date_range():
    start_date = input("Ingrese la fecha de inicio (DD/MM/YYYY): ")
    end_date = input("Ingrese la fecha de fin (DD/MM/YYYY): ")
    query_database(start_date, end_date)

#Crea una función que se conecte a la base de datos oracle y ejecute la consulta con las fechas ingresadas
def query_database(start_date, end_date):
    # Configura la conexión a la base de datos en modo thin, los datos de conexión estan en el archivo .env la consulta debe mostrar tíldes
    oracledb.defaults.fetch_lobs = False
    connection = oracledb.connect(
        user="eurocop",
        password="copLEGA2022",
        dsn="10.1.55.111:1521/eucop", 
    )
    
    cursor = connection.cursor()
    
    # Ejecuta la consulta con las fechas ingresadas, la consulta está en el archivo query.sql
    with open('query.sql', 'r') as file:
        query = file.read()
    
    cursor.execute(query, start_date=start_date, end_date=end_date)
    
    # Imprime los resultados y los guarda en una variable para exportar a excel
    results = []
    for row in cursor:
        #print(row)

        results.append(row)

    # Cierra la conexión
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
    df.columns = ['numeroProfesional', 'autorizadoSn', 'denegadoSn', 'fechaSolicitada', 'observaciones', 'email']
    
    #Cambia SÃ­ por Si en la columna autorizadoSn y DenegadoSn
    df['autorizadoSn'] = df['autorizadoSn'].replace('SÃ­', 'Si') 
    df['denegadoSn'] = df['denegadoSn'].replace('SÃ­', 'Si') 

    # Exporta el dataframe a un archivo excel, el archivo lo quiero en la ruta Documentos de Windows D:\Users\spina\Desktop, el usuario es el valor de la variable usuario, el nombre del archivo debe ser output.xlsx, si el archivo ya existe debe ser sobrescrito
    df.to_excel(f'D:\\Users\\{usuario}\\Desktop\\output.xlsx', index=False)
    print(f'Archivo exportado a D:\\Users\\{usuario}\\Desktop\\output.xlsx')


   

if __name__ == "__main__":  
    get_date_range()