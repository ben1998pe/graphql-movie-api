# API GraphQL de Películas

Una API GraphQL completa para gestionar un catálogo de películas, implementada con Python, Flask y Graphene.

## 🎬 Características

- **Consultas (Queries)**: Listar, buscar y filtrar películas
- **Mutaciones (Mutations)**: Crear, actualizar y eliminar películas
- **Validación**: Validación de datos para puntuación y año
- **GraphiQL**: Interfaz web integrada para probar la API
- **Almacenamiento en memoria**: Base de datos simulada con datos de muestra

## 🚀 Instalación y Ejecución

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Ejecutar el servidor

```bash
python app.py
```

### 3. Acceder a la API

- **Interfaz GraphiQL**: http://localhost:5000/graphql
- **Endpoint GraphQL**: http://localhost:5000/graphql
- **Página principal**: http://localhost:5000

## 📚 Estructura del Proyecto

```
graphql-movie-api/
├── app.py              # Aplicación principal Flask
├── models.py           # Modelos GraphQL
├── data.py             # Gestión de datos en memoria
├── queries.py          # Consultas GraphQL
├── mutations.py        # Mutaciones GraphQL
├── schema.py           # Esquema GraphQL principal
├── requirements.txt    # Dependencias del proyecto
└── README.md          # Este archivo
```

## 🔍 Consultas (Queries)

### Obtener todas las películas

```graphql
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
```

### Buscar película por ID

```graphql
query {
  movie(id: 1) {
    id
    titulo
    genero
    anio
    director
    puntuacion
  }
}
```

### Filtrar películas por género

```graphql
query {
  moviesByFilter(genero: "Drama") {
    id
    titulo
    anio
    director
    puntuacion
  }
}
```

### Filtrar películas por año

```graphql
query {
  moviesByFilter(anio: 2010) {
    id
    titulo
    genero
    director
    puntuacion
  }
}
```

### Filtrar por género y año

```graphql
query {
  moviesByFilter(genero: "Ciencia Ficción", anio: 2010) {
    id
    titulo
    director
    puntuacion
  }
}
```

## ✏️ Mutaciones (Mutations)

### Agregar nueva película

```graphql
mutation {
  addMovie(
    titulo: "Interstellar"
    genero: "Ciencia Ficción"
    anio: 2014
    director: "Christopher Nolan"
    puntuacion: 8.6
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
```

### Actualizar película existente

```graphql
mutation {
  updateMovie(
    id: 1
    puntuacion: 9.5
    director: "Francis Ford Coppola"
  ) {
    movie {
      id
      titulo
      genero
      año
      director
      puntuacion
    }
    success
    message
  }
}
```

### Eliminar película

```graphql
mutation {
  deleteMovie(id: 5) {
    success
    message
  }
}
```

## 📊 Modelo de Datos

### Película (Movie)

| Campo | Tipo | Descripción | Validación |
|-------|------|-------------|------------|
| `id` | `Int!` | ID único | Auto-generado |
| `titulo` | `String!` | Título de la película | Requerido |
| `genero` | `String!` | Género de la película | Requerido |
| `anio` | `Int!` | Año de lanzamiento | 1888-2024 |
| `director` | `String!` | Director de la película | Requerido |
| `puntuacion` | `Float!` | Puntuación (0-10) | 0.0-10.0 |

## 🎯 Ejemplos de Uso

### 1. Crear y consultar películas

```graphql
# 1. Agregar nueva película
mutation {
  addMovie(
    titulo: "Parasite"
    genero: "Thriller"
    anio: 2019
    director: "Bong Joon-ho"
    puntuacion: 8.5
  ) {
    movie {
      id
      titulo
    }
    success
    message
  }
}

# 2. Consultar películas del género Thriller
query {
  moviesByFilter(genero: "Thriller") {
    id
    titulo
    año
    puntuacion
  }
}
```

### 2. Actualizar y eliminar

```graphql
# 1. Actualizar puntuación
mutation {
  updateMovie(id: 6, puntuacion: 9.0) {
    movie {
      titulo
      puntuacion
    }
    success
    message
  }
}

# 2. Eliminar película
mutation {
  deleteMovie(id: 6) {
    success
    message
  }
}
```

## 🛠️ Tecnologías Utilizadas

- **Python 3.8+**: Lenguaje de programación
- **Flask**: Framework web
- **Graphene**: Biblioteca GraphQL para Python
- **Flask-GraphQL**: Integración de Flask con GraphQL

## 📝 Notas Importantes

- Los datos se almacenan en memoria y se reinician al reiniciar el servidor
- Las validaciones incluyen rangos para puntuación (0-10) y año (1888-2024)
- GraphiQL está habilitado por defecto para facilitar las pruebas
- El servidor se ejecuta en modo debug para desarrollo

## 🔧 Personalización

Para agregar nuevos campos o funcionalidades:

1. Modificar `models.py` para agregar nuevos campos
2. Actualizar `data.py` para manejar los nuevos datos
3. Modificar `queries.py` y `mutations.py` según sea necesario
4. Actualizar el esquema en `schema.py`

## 📞 Soporte

Para problemas o preguntas sobre la implementación, revisa el código fuente o consulta la documentación de Graphene y Flask.
