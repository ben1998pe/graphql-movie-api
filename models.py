import graphene
from graphene import ObjectType, String, Int, Float, List, NonNull

class Movie(ObjectType):
    """Modelo de Película para GraphQL"""
    id = NonNull(Int, description="ID único de la película")
    titulo = NonNull(String, description="Título de la película")
    genero = NonNull(String, description="Género de la película")
    anio = NonNull(Int, description="Año de lanzamiento")
    director = NonNull(String, description="Director de la película")
    puntuacion = NonNull(Float, description="Puntuación de la película (0-10)")
