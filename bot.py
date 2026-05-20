import discord
from discord.ext import commands
from modelo import predict_image

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print("el bot esta listo")

@bot.command() 
async def check(ctx):
    await ctx.send("necistas una imagen para usar este comando")
    def verificar_imagen(mensaje):
        return len(mensaje.attachments)>0
    try:
        mensaje = await bot.wait_for('message', check=verificar_imagen, timeout=30)
        imagen = mensaje.attachments[0]
        nombre_imagen = imagen.filename
        await imagen.save(f"img/{nombre_imagen}")
        await ctx.send("la imagen se está analizando...")
        resultado = predict_image(model_path="keras_model.h5" , labels_path="labels.txt", image_path=f"img/{nombre_imagen}")
        await ctx.send(f"el resultado es: {resultado}")

    except:
        await ctx.send("no se ha enviado una imagen")

bot.run("MTQ0MzMxODM4NzAyMjQ5OTkxMw.GhltKH.wxmnK6IAs2LPAbCb92M9-4SOcsJ91pw6pJI1qU")