# Almacenamiento en memoria para las películas
movies_db = []
next_id = 1

def init_sample_data():
    """Inicializar la base de datos con películas de muestra"""
    global next_id
    
    sample_movies = [
        {
            "id": next_id,
            "titulo": "El Padrino",
            "genero": "Drama",
            "anio": 1972,
            "director": "Francis Ford Coppola",
            "puntuacion": 9.2
        },
        {
            "id": next_id + 1,
            "titulo": "Pulp Fiction",
            "genero": "Crimen",
            "anio": 1994,
            "director": "Quentin Tarantino",
            "puntuacion": 8.9
        },
        {
            "id": next_id + 2,
            "titulo": "El Señor de los Anillos: La Comunidad del Anillo",
            "genero": "Fantasía",
            "anio": 2001,
            "director": "Peter Jackson",
            "puntuacion": 8.8
        },
        {
            "id": next_id + 3,
            "titulo": "Inception",
            "genero": "Ciencia Ficción",
            "anio": 2010,
            "director": "Christopher Nolan",
            "puntuacion": 8.8
        },
        {
            "id": next_id + 4,
            "titulo": "La La Land",
            "genero": "Musical",
            "anio": 2016,
            "director": "Damien Chazelle",
            "puntuacion": 8.0
        }
    ]
    
    movies_db.extend(sample_movies)
    next_id += 5

def get_all_movies():
    """Obtener todas las películas"""
    return movies_db.copy()

def get_movie_by_id(movie_id):
    """Obtener una película por ID"""
    for movie in movies_db:
        if movie["id"] == movie_id:
            return movie
    return None

def get_movies_by_filter(genero=None, anio=None):
    """Filtrar películas por género o año"""
    filtered_movies = []
    
    for movie in movies_db:
        if genero and movie["genero"] != genero:
            continue
        if anio and movie["anio"] != anio:
            continue
        filtered_movies.append(movie)
    
    return filtered_movies

def add_movie(titulo, genero, anio, director, puntuacion):
    """Agregar una nueva película"""
    global next_id
    
    new_movie = {
        "id": next_id,
        "titulo": titulo,
        "genero": genero,
        "anio": anio,
        "director": director,
        "puntuacion": puntuacion
    }
    
    movies_db.append(new_movie)
    next_id += 1
    return new_movie

def update_movie(movie_id, titulo=None, genero=None, anio=None, director=None, puntuacion=None):
    """Actualizar una película existente"""
    movie = get_movie_by_id(movie_id)
    if not movie:
        return None
    
    if titulo is not None:
        movie["titulo"] = titulo
    if genero is not None:
        movie["genero"] = genero
    if anio is not None:
        movie["anio"] = anio
    if director is not None:
        movie["director"] = director
    if puntuacion is not None:
        movie["puntuacion"] = puntuacion
    
    return movie

def delete_movie(movie_id):
    """Eliminar una película"""
    global movies_db
    
    for i, movie in enumerate(movies_db):
        if movie["id"] == movie_id:
            deleted_movie = movies_db.pop(i)
            return deleted_movie
    return None
