import asyncio
import logging
import discord
from discord.ext import commands
import wavelink
from dotenv import load_dotenv
import os

load_dotenv()

music = os.getenv("music")
class Bot(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="?", intents=intents)

    async def setup_hook(self) -> None:
        # Asegúrate de pasar el cliente al nodo
        node = wavelink.Node(uri="http://localhost:2333", password="tufurrita69", client=self)
        await wavelink.Pool.connect(nodes=[node])

    async def on_ready(self) -> None:
        logging.info("Logged in: %s | %s", self.user, self.user.id)

    async def on_wavelink_node_ready(self, payload: wavelink.NodeReadyEventPayload) -> None:
        logging.info("Wavelink Node connected: %r | Resumed: %s", payload.node, payload.resumed)

    async def on_wavelink_track_start(self, payload: wavelink.TrackStartEventPayload) -> None:
        player = payload.player
        if not player:
            return

        original = payload.original
        track = payload.track

        embed = discord.Embed(title="Ahora reproduciendose:")
        embed.description = f"**{track.title}** de `{track.author}`"

        if track.artwork:
            embed.set_image(url=track.artwork)

        if original and original.recommended:
            embed.description += f"\n\n`Esta canción es recomendada por {track.source}`"

        if track.album.name:
            embed.add_field(name="Álbum", value=track.album.name)

        await player.home.send(embed=embed)

bot = Bot()
@bot.command()
async def play(ctx: commands.Context, *, query: str) -> None:
    """Reproduce una canción con la consulta dada."""
    if not ctx.guild:
        return

    player = ctx.voice_client

    if not player:
        try:
            player = await ctx.author.voice.channel.connect(cls=wavelink.Player)
        except AttributeError:
            await ctx.send("Por favor, únete a un canal de voz primero.")
            return
        except discord.ClientException:
            await ctx.send("No pude unirme a este canal de voz. Intenta de nuevo.")
            return

    player.autoplay = wavelink.AutoPlayMode.disabled

    if not hasattr(player, "home"):
        player.home = ctx.channel
    elif player.home != ctx.channel:
        await ctx.send(f"Solo puedes reproducir canciones de: {player.home.mention}.")
        return

    try:
        tracks = await wavelink.Playable.search(query)
    except wavelink.LavalinkException:
        await ctx.send("Error al buscar canciones en Spotify.")
        return

    if not tracks:
        await ctx.send(f"{ctx.author.mention} - No se ha encontrado ninguna canción con esa consulta.")
        return

    if isinstance(tracks, list):
        added = await player.queue.put_wait(tracks)
        await ctx.send(f"Añadidas {added} canciones a la cola.")
    else:
        track = tracks[0]
        await player.queue.put_wait(track)
        await ctx.send(f"Añadido **`{track.title}`** a la cola.")

    # Reproduce la siguiente canción si no está reproduciendo nada
    if not player.playing:
        await player.play(player.queue.get(), volume=30)

    try:
        await ctx.message.delete()
    except discord.HTTPException:
        pass




@bot.command()
async def skip(ctx: commands.Context) -> None:
    """Salta la canción actual."""
    player = ctx.voice_client
    if not player:
        return

    await player.skip(force=True)
    await ctx.message.add_reaction("\u2705")

@bot.command(name="toggle", aliases=["pause", "resume"])
async def pause_resume(ctx: commands.Context) -> None:
    """Pausa o reanuda el reproductor."""
    player = ctx.voice_client
    if not player:
        return

    await player.pause(not player.paused)
    await ctx.message.add_reaction("\u2705")

@bot.command()
async def volume(ctx: commands.Context, value: int) -> None:
    """Cambia el volumen del reproductor."""
    player = ctx.voice_client
    if not player:
        return

    await player.set_volume(value)
    await ctx.message.add_reaction("\u2705")

@bot.command(aliases=["dc"])
async def disconnect(ctx: commands.Context) -> None:
    """Desconecta al reproductor."""
    player = ctx.voice_client
    if not player:
        return

    await player.disconnect()
    await ctx.message.add_reaction("\u2705")

async def main() -> None:
    async with bot:
        await bot.start(music)

asyncio.run(main())
