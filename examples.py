"""
Ejemplos de uso de la API GraphQL de Películas
Este archivo muestra cómo usar la API programáticamente
"""

import requests
import json

# URL base de la API
BASE_URL = "http://localhost:5000/graphql"

def execute_query(query, variables=None):
    """Ejecutar una consulta GraphQL"""
    payload = {
        "query": query,
        "variables": variables or {}
    }
    
    response = requests.post(BASE_URL, json=payload)
    return response.json()

def execute_mutation(mutation, variables=None):
    """Ejecutar una mutación GraphQL"""
    payload = {
        "query": mutation,
        "variables": variables or {}
    }
    
    response = requests.post(BASE_URL, json=payload)
    return response.json()

def example_queries():
    """Ejemplos de consultas"""
    print("=== EJEMPLOS DE CONSULTAS ===\n")
    
    # 1. Obtener todas las películas
    print("1. Obtener todas las películas:")
    query = """
    query {
        movies {
            id
            titulo
            genero
            año
            director
            puntuacion
        }
    }
    """
    result = execute_query(query)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("\n" + "="*50 + "\n")
    
    # 2. Buscar película por ID
    print("2. Buscar película por ID (1):")
    query = """
    query GetMovie($id: Int!) {
        movie(id: $id) {
            id
            titulo
            genero
            año
            director
            puntuacion
        }
    }
    """
    variables = {"id": 1}
    result = execute_query(query, variables)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("\n" + "="*50 + "\n")
    
    # 3. Filtrar por género
    print("3. Filtrar películas por género (Drama):")
    query = """
    query {
        moviesByFilter(genero: "Drama") {
            id
            titulo
            anio
            director
            puntuacion
        }
    }
    """
    result = execute_query(query)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("\n" + "="*50 + "\n")
    
    # 4. Filtrar por año
    print("4. Filtrar por año (2010):")
    query = """
    query {
        moviesByFilter(anio: 2010) {
            id
            titulo
            genero
            director
            puntuacion
        }
    }
    """
    result = execute_query(query)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("\n" + "="*50 + "\n")

def example_mutations():
    """Ejemplos de mutaciones"""
    print("=== EJEMPLOS DE MUTACIONES ===\n")
    
    # 1. Agregar nueva película
    print("1. Agregar nueva película:")
    mutation = """
    mutation AddMovie($titulo: String!, $genero: String!, $anio: Int!, $director: String!, $puntuacion: Float!) {
        addMovie(
            titulo: $titulo
            genero: $genero
            anio: $anio
            director: $director
            puntuacion: $puntuacion
        ) {
            movie {
                id
                titulo
                genero
                anio
                director
                puntuacion
            }
            success
            message
        }
    }
    """
    variables = {
        "titulo": "Parasite",
        "genero": "Thriller",
        "anio": 2019,
        "director": "Bong Joon-ho",
        "puntuacion": 8.5
    }
    result = execute_mutation(mutation, variables)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("\n" + "="*50 + "\n")
    
    # 2. Actualizar película
    print("2. Actualizar película existente:")
    mutation = """
    mutation UpdateMovie($id: Int!, $puntuacion: Float!) {
        updateMovie(id: $id, puntuacion: $puntuacion) {
            movie {
                id
                titulo
                puntuacion
            }
            success
            message
        }
    }
    """
    variables = {"id": 1, "puntuacion": 9.5}
    result = execute_mutation(mutation, variables)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("\n" + "="*50 + "\n")
    
    # 3. Eliminar película
    print("3. Eliminar película:")
    mutation = """
    mutation DeleteMovie($id: Int!) {
        deleteMovie(id: $id) {
            success
            message
        }
    }
    """
    variables = {"id": 5}
    result = execute_mutation(mutation, variables)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("\n" + "="*50 + "\n")

def main():
    """Función principal para ejecutar ejemplos"""
    print("🚀 API GraphQL de Películas - Ejemplos de Uso\n")
    
    try:
        # Ejecutar ejemplos de consultas
        example_queries()
        
        # Ejecutar ejemplos de mutaciones
        example_mutations()
        
        print("✅ Todos los ejemplos se ejecutaron correctamente!")
        print("\n💡 Consejo: Abre http://localhost:5000/graphql en tu navegador")
        print("   para usar la interfaz GraphiQL interactiva.")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar al servidor.")
        print("   Asegúrate de que el servidor esté ejecutándose con: python app.py")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()
