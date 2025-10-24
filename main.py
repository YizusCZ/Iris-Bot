#╰─────────────────────────────── CARGA PRINCIPAL DE IRIS ✧───────────────────────────────────╮
import os
import nextcord
from nextcord.ext import commands
from dotenv import load_dotenv

#≫────≪ • CARGAR .env  • ≫────≪
load_dotenv()

#≫────≪ • PREFIJO E INICIO DE PARAMETROS  • ≫────≪
intents = nextcord.Intents.default()
intents.members = True
intents.message_content = True
intents.voice_states = True
intents.guilds = True

bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} se ha conectado al servidor.')

#≫────≪ • CARGA DE EXTENSIONES  • ≫────≪
def load_extensions():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            cog_name = f'cogs.{filename[:-3]}'
            bot.load_extension(cog_name)
            print(f'Extensión {cog_name} cargada correctamente.')

load_extensions()


                                        

#≫────≪ • ARRANQUE DEL BOT • ≫────≪
bot.run(os.getenv('TOKEN'))
#☆゜・。。・゜゜・。。・゜★☆゜・。。・゜゜・。。・゜★☆゜・。。・゜゜・。。・゜★
