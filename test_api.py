#!/usr/bin/env python3
"""
Script de prueba simple para verificar que la API GraphQL funciona
"""

import requests
import json

def test_basic_query():
    """Probar una consulta básica"""
    url = "http://localhost:5000/graphql"
    
    # Consulta simple para obtener todas las películas
    query = """
    query {
        movies {
            id
            titulo
            genero
            anio
            director
            puntuacion
        }
    }
    """
    
    try:
        response = requests.post(url, json={"query": query})
        if response.status_code == 200:
            result = response.json()
            print("✅ Consulta exitosa!")
            print(f"📊 Películas encontradas: {len(result['data']['movies'])}")
            print("\n🎬 Películas:")
            for movie in result['data']['movies']:
                print(f"  - {movie['titulo']} ({movie['anio']}) - {movie['director']}")
            return True
        else:
            print(f"❌ Error HTTP: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ No se pudo conectar al servidor")
        print("   Asegúrate de que el servidor esté ejecutándose con: python app.py")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def test_mutation():
    """Probar una mutación"""
    url = "http://localhost:5000/graphql"
    
    # Mutación para agregar una nueva película
    mutation = """
    mutation {
        addMovie(
            titulo: "Test Movie"
            genero: "Test"
            anio: 2024
            director: "Test Director"
            puntuacion: 7.5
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
    
    try:
        response = requests.post(url, json={"query": mutation})
        if response.status_code == 200:
            result = response.json()
            if 'data' in result and result['data']['addMovie']['success']:
                print("✅ Mutación exitosa!")
                movie = result['data']['addMovie']['movie']
                print(f"🎬 Nueva película creada: {movie['titulo']} (ID: {movie['id']})")
                return True
            else:
                print("❌ Error en la mutación:")
                print(json.dumps(result, indent=2, ensure_ascii=False))
                return False
        else:
            print(f"❌ Error HTTP: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def main():
    """Función principal de pruebas"""
    print("🧪 Probando API GraphQL de Películas\n")
    
    # Probar consulta básica
    print("1. Probando consulta básica...")
    query_success = test_basic_query()
    print()
    
    # Probar mutación
    print("2. Probando mutación...")
    mutation_success = test_mutation()
    print()
    
    # Resumen
    if query_success and mutation_success:
        print("🎉 ¡Todas las pruebas pasaron exitosamente!")
        print("\n🚀 La API está funcionando correctamente.")
        print("📚 Puedes acceder a GraphiQL en: http://localhost:5000/graphql")
    else:
        print("⚠️  Algunas pruebas fallaron.")
        print("🔧 Revisa los errores anteriores.")

if __name__ == "__main__":
    main()
