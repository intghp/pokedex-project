from django.urls import path
from .views import PokemonDetailJSONView

urlpatterns = [
    path("<str:name>/", PokemonDetailJSONView.as_view(), name="pokemons_detail_json"),
]