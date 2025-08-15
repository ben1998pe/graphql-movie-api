# 🚀 Inicio Rápido - API GraphQL de Películas

## ⚡ Ejecutar en 3 pasos

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Ejecutar el servidor
```bash
python app.py
```

### 3. Abrir en el navegador
- **GraphiQL**: http://localhost:5000/graphql
- **Página principal**: http://localhost:5000

## 🧪 Probar la API

### Opción 1: Usar el script de prueba
```bash
python test_api.py
```

### Opción 2: Usar GraphiQL (recomendado)
1. Abre http://localhost:5000/graphql en tu navegador
2. Copia y pega las consultas del README.md
3. Haz clic en el botón de play ▶️

### Opción 3: Usar curl
```bash
curl -X POST http://localhost:5000/graphql \
  -H "Content-Type: application/json" \
  -d '{"query": "{ movies { id titulo genero anio director puntuacion } }"}'
```

## 📱 Consulta de ejemplo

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

## ✏️ Mutación de ejemplo

```graphql
mutation {
  addMovie(
    titulo: "Mi Película"
    genero: "Acción"
    anio: 2024
    director: "Mi Director"
    puntuacion: 8.0
  ) {
    movie {
      id
      titulo
    }
    success
    message
  }
}
```

## 🛑 Detener el servidor
Presiona `Ctrl+C` en la terminal donde está ejecutándose.

## ❓ ¿Problemas?

- **Puerto ocupado**: Cambia el puerto en `app.py` línea 30
- **Dependencias**: Asegúrate de usar Python 3.8+
- **Errores**: Revisa la consola del navegador y la terminal

## 📚 Más información
Consulta el `README.md` completo para ejemplos detallados y documentación completa.
