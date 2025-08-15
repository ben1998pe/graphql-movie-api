import graphene
from graphene import ObjectType, String, Int, Float, Boolean, Field
from models import Movie
from data import add_movie, update_movie, delete_movie

class AddMovie(graphene.Mutation):
    """Mutación para agregar una nueva película"""
    
    class Arguments:
        titulo = graphene.String(required=True, description="Título de la película")
        genero = graphene.String(required=True, description="Género de la película")
        anio = graphene.Int(required=True, description="Año de lanzamiento")
        director = graphene.String(required=True, description="Director de la película")
        puntuacion = graphene.Float(required=True, description="Puntuación de la película (0-10)")
    
    movie = Field(Movie, description="Película creada")
    success = graphene.Boolean(description="Indica si la operación fue exitosa")
    message = graphene.String(description="Mensaje de resultado")
    
    def mutate(self, info, titulo, genero, anio, director, puntuacion):
        try:
            # Validar puntuación
            if not 0 <= puntuacion <= 10:
                return AddMovie(
                    movie=None,
                    success=False,
                    message="La puntuación debe estar entre 0 y 10"
                )
            
            # Validar año
            if anio < 1888 or anio > 2024:
                return AddMovie(
                    movie=None,
                    success=False,
                    message="El año debe estar entre 1888 y 2024"
                )
            
            movie = add_movie(titulo, genero, anio, director, puntuacion)
            return AddMovie(
                movie=movie,
                success=True,
                message="Película agregada exitosamente"
            )
        except Exception as e:
            return AddMovie(
                movie=None,
                success=False,
                message=f"Error al agregar película: {str(e)}"
            )

class UpdateMovie(graphene.Mutation):
    """Mutación para actualizar una película existente"""
    
    class Arguments:
        id = graphene.Int(required=True, description="ID de la película a actualizar")
        titulo = graphene.String(description="Nuevo título")
        genero = graphene.String(description="Nuevo género")
        anio = graphene.Int(description="Nuevo año")
        director = graphene.String(description="Nuevo director")
        puntuacion = graphene.Float(description="Nueva puntuación")
    
    movie = Field(Movie, description="Película actualizada")
    success = graphene.Boolean(description="Indica si la operación fue exitosa")
    message = graphene.String(description="Mensaje de resultado")
    
    def mutate(self, info, id, **kwargs):
        try:
            # Validar puntuación si se proporciona
            if 'puntuacion' in kwargs and kwargs['puntuacion'] is not None:
                if not 0 <= kwargs['puntuacion'] <= 10:
                    return UpdateMovie(
                        movie=None,
                        success=False,
                        message="La puntuación debe estar entre 0 y 10"
                    )
            
            # Validar año si se proporciona
            if 'anio' in kwargs and kwargs['anio'] is not None:
                if kwargs['anio'] < 1888 or kwargs['anio'] > 2024:
                    return UpdateMovie(
                        movie=None,
                        success=False,
                        message="El año debe estar entre 1888 y 2024"
                    )
            
            movie = update_movie(id, **kwargs)
            if movie:
                return UpdateMovie(
                    movie=movie,
                    success=True,
                    message="Película actualizada exitosamente"
                )
            else:
                return UpdateMovie(
                    movie=None,
                    success=False,
                    message="Película no encontrada"
                )
        except Exception as e:
            return UpdateMovie(
                movie=None,
                success=False,
                message=f"Error al actualizar película: {str(e)}"
            )

class DeleteMovie(graphene.Mutation):
    """Mutación para eliminar una película"""
    
    class Arguments:
        id = graphene.Int(required=True, description="ID de la película a eliminar")
    
    success = graphene.Boolean(description="Indica si la operación fue exitosa")
    message = graphene.String(description="Mensaje de resultado")
    
    def mutate(self, info, id):
        try:
            movie = delete_movie(id)
            if movie:
                return DeleteMovie(
                    success=True,
                    message="Película eliminada exitosamente"
                )
            else:
                return DeleteMovie(
                    success=False,
                    message="Película no encontrada"
                )
        except Exception as e:
            return DeleteMovie(
                success=False,
                message=f"Error al eliminar película: {str(e)}"
            )

class Mutation(ObjectType):
    """Mutaciones GraphQL para películas"""
    
    add_movie = AddMovie.Field(description="Agregar una nueva película")
    update_movie = UpdateMovie.Field(description="Actualizar una película existente")
    delete_movie = DeleteMovie.Field(description="Eliminar una película")
