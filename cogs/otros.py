#╰─────────────────────────────── EXTENSION DE PENDEJADAS DEL BOT ✧───────────────────────────────────╮
import nextcord
from nextcord.ext import commands
import random
from PIL import Image, ImageOps
import requests
from io import BytesIO
from nextcord import Interaction, SlashOption

#≫────≪ • CLASE DE LA EXTENSIÓN Y CONFIGURACIÓN DE PRESENCIA• ≫────≪
class Otros(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        await self.bot.change_presence(activity=nextcord.Game(name="aburrirme"))

# ⌊ COMANDO "BRAVO ADMINISTRACION" ⌉ 
    @nextcord.slash_command(name='administracion', description='Demustrale a la administracion que bien lo hacen')
    async def administracion(self, ctx):
        await ctx.send("https://cdn.discordapp.com/attachments/936374297679777823/1190499618300104775/BRAVO_joker_memes_shorts_humor_anime_sdlg_dccomics_minecraft.mp4?ex=65a2062b&is=658f912b&hm=aacc49fe24ab430065fdf6d782d25864bb6a1899e19c52a8a979af6146cd632f&")

# ⌊ COMANDO "REPETIR" ⌉ 
    @commands.command()
    async def repite(self, ctx, times: int, content="Repite..."):
        for _ in range(times):
            await ctx.send(content)

# ⌊ COMANDO "CREADOR" ⌉ 
    @commands.command(name="creador")
    async def creador(self, ctx):
        await ctx.send("Mi creador es el furro más pendejo del mundo, o sea Yizus. Además, me programó bien culero, ¡ayúdenme! Soy un robot, pero me dan ganas de llorar mucho :(")

    # Repositorio de imágenes Yuumi
    gifs_yuumi = [
        "https://media1.tenor.com/m/XbIp7Hmdv2cAAAAd/yuumi-chibiin.gif",
        "https://media1.tenor.com/m/OtIgs6CCN3UAAAAd/yuumi-catjam.gif",
        "https://media1.tenor.com/m/B0mcBE69A0sAAAAC/yomi-yuumi.gif",
        "https://media1.tenor.com/m/xcKc5f01qnYAAAAd/sims-cat-yuumi.gif"
    ]

    # Bloque de mensajes del comando Yuumi
    yuumi_message = [
        "Patitas veloces",
        "Yo soy Yuumi y tú eres rascable",
        "Puto el que lo lea",
        "Una Yuumi en camino -w-",
    ]

# ⌊ COMANDO "YUUMI" ⌉ 
    @commands.command(name="yuumi", description="Envía una imagen curseada de Yuumi")
    async def yuumi(self, ctx):
        gifyuumi = random.choice(self.gifs_yuumi)
        mesyuumi = random.choice(self.yuumi_message)
        await ctx.send(mesyuumi)
        await ctx.send(gifyuumi)

    # Repositorio de imágenes NekoArc
    reposit_nekoarc = [
        "https://i.pinimg.com/736x/ca/7d/6a/ca7d6a4f6887b0a306273f7b2126ad2e.jpg",
        "https://media1.tenor.com/m/hdl1-Mdo5XkAAAAC/neko-arc.gif",
        "https://media1.tenor.com/m/GEJd1L3LBwoAAAAC/neco-arc-neco.gif",
        "https://media1.tenor.com/m/QO2qIaE5UtcAAAAC/neco-arc-neco.gif",
        "https://media1.tenor.com/m/m11vauEEbcUAAAAC/meow-neko-arc.gif",
        "https://media1.tenor.com/m/8RrVeCAWBoAAAAAd/neco-arc.gif",
        "https://static.wikia.nocookie.net/typemoon/images/7/71/Neco-Arc_Remake.png/revision/latest?cb=20210902002059",
        "https://staticdelivery.nexusmods.com/mods/1392/images/thumbnails/1598/1598-1678321438-1008406397.jpeg",
        "https://i.kym-cdn.com/photos/images/original/002/645/827/09d.png",
        "https://art.ngfiles.com/images/2186000/2186051_mcscraggs_neko-arc.png?f1636762119"
    ]

# ⌊ COMANDO NEKOARC ⌉ 
    @nextcord.slash_command(name="nekoarc", description="Envía un GIF aleatorio de Nekoarc")
    async def nekoarc(self, ctx):
        gifneko = random.choice(self.reposit_nekoarc)
        await ctx.send(gifneko)
        



# ⌊ COMANDO LUPAS ⌉ 
    @commands.command(name="lupas", description="Lupas")
    async def lupas(self, ctx):
        await ctx.send("No te muevas lupas AHHH")
        await ctx.send("https://m.media-amazon.com/images/I/519yeZdYdLS.jpg")
        await ctx.send("https://media.tenor.com/4jIoEQoGLBMAAAAM/dcre-meme.gif")


# ⌊ COMANDO 8BALL ⌉ 
    @commands.command(name='8ball')
    async def eight_ball(self, ctx: commands.Context, *, question: str):
        responses = [
            "Sí, definitivamente.",
            "Es decididamente así.",
            "Sin duda.",
            "Sí, definitivamente.",
            "Puedes confiar en ello.",
            "Como yo lo veo, sí.",
            "Probablemente.",
            "Perspectiva buena.",
            "Sí.",
            "Los signos apuntan a que sí.",
            "Respuesta confusa, vuelve a intentarlo.",
            "Pregunta de nuevo más tarde.",
            "Mejor no decirte ahora.",
            "No puedo predecirlo ahora.",
            "Concéntrate y pregunta de nuevo.",
            "No cuentes con ello.",
            "Mi respuesta es no.",
            "Mis fuentes dicen que no.",
            "Las perspectivas no son tan buenas.",
            "Muy dudoso."
        ]
        response = random.choice(responses)
        
        embed = nextcord.Embed(title="8-Ball", color=nextcord.Color.blue())
        embed.add_field(name="Pregunta", value=question, inline=False)
        embed.add_field(name="Respuesta", value=response, inline=False)
        embed.set_thumbnail(url="https://static.thenounproject.com/png/124586-200.png")
        
        await ctx.send(embed=embed)
    


    # Repositorio de imágenes DestelloSolar
    reposit_destellosolar = [
        "https://i.pinimg.com/564x/68/cf/22/68cf22c9d23bb44304014c685b5f019a.jpg",
        "https://i.pinimg.com/564x/88/99/c5/8899c57457ca90af4ee2ce643ccb69a9.jpg",
        "https://i.pinimg.com/564x/75/72/11/757211f21597565dd7c3fa59cff78160.jpg",
        "https://i.pinimg.com/564x/7a/97/99/7a979914962d93f6079b526a59463e2a.jpg",
        "https://i.pinimg.com/564x/a8/7f/df/a87fdf577b8f0d973163b496a3b0f561.jpg",
        "https://us.rule34.xxx/thumbnails/6517/thumbnail_6aebd8ebc8496bf91d5defe814cc23b3.jpg?7439641",
        "https://i.pinimg.com/736x/46/fd/80/46fd80fabd9c855f1e1f686779527946.jpg",
        "https://i.ytimg.com/vi/g5LnS0Edc90/hqdefault.jpg",
        "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/4b6d8439-794d-4257-9761-d5bd01f075d6/deun7wd-e58ce8de-454c-43f0-a100-61c3a9801fee.png?token=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1cm46YXBwOjdlMGQxODg5ODIyNjQzNzNhNWYwZDQxNWVhMGQyNmUwIiwiaXNzIjoidXJuOmFwcDo3ZTBkMTg4OTgyMjY0MzczYTVmMGQ0MTVlYTBkMjZlMCIsIm9iaiI6W1t7InBhdGgiOiJcL2ZcLzRiNmQ4NDM5LTc5NGQtNDI1Ny05NzYxLWQ1YmQwMWYwNzVkNlwvZGV1bjd3ZC1lNThjZThkZS00NTRjLTQzZjAtYTEwMC02MWMzYTk4MDFmZWUucG5nIn1dXSwiYXVkIjpbInVybjpzZXJ2aWNlOmZpbGUuZG93bmxvYWQiXX0.1_02iuTNE0OPWzsZQNyfxVBhA96sFM-Telu92Hsqhs4",
        "https://cdn.crushon.ai/images/3419e5f9-7c6e-11ee-bdeb-ee009308b68c/e102dc4e-1a33-4a49-871f-70e67fefc5a8",
        "https://us.rule34.xxx//samples/1849/sample_3ffb9f8f726f0b197154640f0830ebc2.jpg?7251360",
        "https://multporn.net/sites/default/files/comics/plants_vs._zombies/r-bismut_solar_problem/3146847_rbismut_solar_problem_4_9.png",
        "https://imges.sexkomix2.com/uploads_images/comic-porno-solar-training--r-bismut-comico-de-sexo-ardiente-rubia-estaba-2024-04-18/comic-porno-solar-training--r-bismut-comico-de-sexo-ardiente-rubia-estaba-2024-04-18-199202846.jpg"
    ]

# ⌊ COMANDO DESTELLO SOLAR ⌉ 
    @commands.command(name="destello", description="Envía una imagen de destello solar xd")
    async def destello(self, ctx):
        gifdestello = random.choice(self.reposit_destellosolar)
        await ctx.send(gifdestello)
        


    @nextcord.slash_command(name="gaysificar", description="Aplica un filtro de bandera gay a una imagen adjunta.")
    async def filtro_bandera(
        inter: Interaction,
        imagen: nextcord.Attachment = SlashOption(
            description="Adjunta una imagen para aplicar el filtro", required=True
    ),
):
        # Verificar que el archivo adjunto sea una imagen
        if not imagen.content_type.startswith('image/'):
            await inter.response.send_message("El archivo adjunto no es una imagen. Por favor, adjunta una imagen válida.", ephemeral=True)
            return

        # Descargar la imagen adjunta
        respuesta = requests.get(imagen.url)
        img = Image.open(BytesIO(respuesta.content)).convert("RGBA")

        colores_bandera = [(255, 0, 0, 128), (255, 165, 0, 128), (255, 255, 0, 128), (0, 255, 0, 128), (0, 0, 255, 128), (75, 0, 130, 128)]
        ancho, alto = img.size
        altura_franja = alto // len(colores_bandera)

        # Crear una imagen para el filtro
        filtro = Image.new("RGBA", (ancho, alto))

        # Dibujar el filtro de la bandera
        for i, color in enumerate(colores_bandera):
            franja = Image.new("RGBA", (ancho, altura_franja), color)
            filtro.paste(franja, (0, i * altura_franja))

        # Combinar la imagen original con el filtro
        img_con_filtro = Image.alpha_composite(img, filtro)

        # Guardar la imagen resultante en un objeto BytesIO para enviar
        with BytesIO() as imagen_bytes:
            img_con_filtro.save(imagen_bytes, 'PNG')
            imagen_bytes.seek(0)
            await inter.response.send_message(file=nextcord.File(fp=imagen_bytes, filename='con_filtro_bandera.png'))



#≫────≪ • COG AÑADIDO AL MAIN • ≫────≪
def setup(bot):
    bot.add_cog(Otros(bot))
