import graphene
from queries import Query
from mutations import Mutation

# Crear el esquema GraphQL combinando queries y mutations
schema = graphene.Schema(query=Query, mutation=Mutation)
