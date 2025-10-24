#╰─────────────────────────────── EXTENSIÓN DE IA GEMINIS GOOGLE ✧───────────────────────────────────╮
import nextcord
from nextcord.ext import commands
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
#≫────≪ • TOKEN DE LA API Y CONFIGURACIONES DE LA IA • ≫────≪
genai.configure(api_key=api_key)

model = genai.GenerativeModel('gemini-pro',
    safety_settings=[
        {
            "category": "HARM_CATEGORY_DANGEROUS",
            "threshold": "BLOCK_NONE",
        },
        {
            "category": "HARM_CATEGORY_HARASSMENT",
            "threshold": "BLOCK_NONE",
        },
        {
            "category": "HARM_CATEGORY_HATE_SPEECH",
            "threshold": "BLOCK_NONE",
        },
        {
            "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
            "threshold": "BLOCK_NONE",
        },
        {
            "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
            "threshold": "BLOCK_NONE",
        },
    ]
)

#≫────≪ • CLASE DE LA EXTENSIÓN • ≫────≪
class IACog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

# ⌊ COMANDO "iris" ⌉ 
    @commands.command(name="iris", help = "Pregunta algo a la IA")
    async def ia(self, ctx: commands.Context, *, prompt: str):
        response = model.generate_content(prompt)
        await ctx.reply(response.text)

def setup(bot):
    bot.add_cog(IACog(bot))