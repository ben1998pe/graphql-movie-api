from flask import Flask
from flask_graphql import GraphQLView
from schema import schema
from data import init_sample_data

app = Flask(__name__)

# Inicializar datos de muestra
init_sample_data()

# Configurar GraphQL
app.add_url_rule(
    '/graphql',
    view_func=GraphQLView.as_view(
        'graphql',
        schema=schema,
        graphiql=True  # Habilitar GraphiQL para testing
    )
)

@app.route('/')
def index():
    return '''
    <h1>API GraphQL de Películas</h1>
    <p>Accede a <a href="/graphql">GraphiQL</a> para probar la API</p>
    <p>Endpoint GraphQL: <code>/graphql</code></p>
    '''

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
