import graphene
from graphene import ObjectType, String, Int, List, NonNull
from models import Movie
from data import get_all_movies, get_movie_by_id, get_movies_by_filter

class Query(ObjectType):
    """Queries GraphQL para películas"""
    
    # Obtener todas las películas
    movies = graphene.List(
        Movie,
        description="Obtener todas las películas"
    )
    
    # Obtener película por ID
    movie = graphene.Field(
        Movie,
        id=graphene.Int(required=True, description="ID de la película"),
        description="Obtener una película por su ID"
    )
    
    # Filtrar películas por género o año
    movies_by_filter = graphene.List(
        Movie,
        genero=graphene.String(description="Filtrar por género"),
        anio=graphene.Int(description="Filtrar por año"),
        description="Filtrar películas por género o año"
    )
    
    def resolve_movies(self, info):
        """Resolver para obtener todas las películas"""
        return get_all_movies()
    
    def resolve_movie(self, info, id):
        """Resolver para obtener una película por ID"""
        return get_movie_by_id(id)
    
    def resolve_movies_by_filter(self, info, genero=None, anio=None):
        """Resolver para filtrar películas"""
        return get_movies_by_filter(genero=genero, anio=anio)
