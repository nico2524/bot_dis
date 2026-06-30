import discord
import pyttsx3
from discord.ext import commands
import requests


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

engine = pyttsx3.init()

#Función para anunciar el texto en voz alta
def speak(text):
    engine.say(text)
    engine.runAndWait()

def get_weather(city: str) -> str:
    base_url = f"https://wttr.in/{city}?format=%C+%t+&lang=es"
    response = requests.get(base_url)
    if response.status_code == 200:
        return response.text.strip()
    else:
        return "No se pudo obtener el pronóstico del tiempo. Por favor, verifica la ciudad e inténtalo de nuevo."
   

@bot.command()
async def start(ctx):
    await ctx.send("Hola! Soy un bot que anuncia el pronóstico del tiempo. Por favor, proporciona la ubicación para la que deseas obtener el pronóstico del tiempo con el comando !weather seguido del nombre de la ciudad.")

@bot.command()
async def weather(ctx, *, city: str):
    weather_info = f"Pronóstico del tiempo para {city} es: {get_weather(city)}"
    await ctx.send(weather_info)
    speak(weather_info)

def get_dato():
    url = "https://uselessfacts.jsph.pl/random.json?language=es"

    try: 
        response = requests.get(url)
        if response.status_code == 200:
            return response.json().get("text", "No se pudo obtener un dato interesante en este momento.")
    except requests.RequestException:
        pass
    return "No se pudo obtener un dato interesante en este momento."
@bot.command()
async def dato(ctx):
    interesting_fact = get_dato()
    await ctx.send(interesting_fact)
    speak(interesting_fact)



bot.run("token here")