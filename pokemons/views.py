from django.views import View 
from django.shortcuts import render
from django.http import JsonResponse

import requests
# Create your views here.

class PokemonDetailJSONView(View):
    def get(self, request, name="pikachu"):
        url = f"https://pokeapi.co/api/v2/pokemon/{name}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            pokemons_data = {
                "name": data["name"].capitalize(),
                "height": data["height"],
                "weight": data["weight"],
                "abilities": [h["ability"]["name"] for h in data["abilities"]],
                "sprite": data["sprites"]["front_default"],
            }
            return JsonResponse(pokemons_data, safe=False, json_dumps_params={"ensure_ascii": False})
        else:
            return JsonResponse({"error": "Pokémon não encontrado"}, status=404)