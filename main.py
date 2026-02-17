import discord
from discord.ext import commands
import sqlite3
import os
from dotenv import load_dotenv
import datetime

load_dotenv()
TOKEN = os.getenv("MTQ3MzM0MTQyOTcwMjA3MDMyMw.GOCEXi.x-nEQXydSybeYn7aCBZt13krjZrjvQysE8FLx4")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# Banco de dados
conn = sqlite3.connect("mdt.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS ficha (
    user_id TEXT,
    nome TEXT,
    prisao INTEGER,
    procurado INTEGER,
    bo TEXT
)
""")

conn.commit()

# BOT ONLINE
@bot.event
async def on_ready():
    print(f"MDT Online como {bot.user}")

# REGISTRAR PESSOA
@bot.command()
async def registrar(ctx, membro: discord.Member):
    cursor.execute("INSERT INTO ficha VALUES (?, ?, ?, ?, ?)",
                   (str(membro.id), membro.name, 0, 0, "Nenhum"))
    conn.commit()
    await ctx.send(f"{membro.mention} registrado no MDT.")

# VER FICHA
@bot.command()
async def ficha(ctx, membro: discord.Member):
    cursor.execute("SELECT * FROM ficha WHERE user_id=?", (str(membro.id),))
    data = cursor.fetchone()

    if data:
        embed = discord.Embed(title="Ficha Criminal", color=0xff0000)
        embed.add_field(name="Nome", value=data[1])
        embed.add_field(name="Prisões", value=data[2])
        embed.add_field(name="Procurado", value="Sim" if data[3] else "Não")
        embed.add_field(name="BO", value=data[4])
        await ctx.send(embed=embed)
    else:
        await ctx.send("Pessoa não registrada.")

# PRENDER
@bot.command()
async def prender(ctx, membro: discord.Member, minutos: int):
    cursor.execute("UPDATE ficha SET prisao = prisao + 1 WHERE user_id=?", (str(membro.id),))
    conn.commit()

    await ctx.send(f"{membro.mention} preso por {minutos} minutos.")

# PROCURADO
@bot.command()
async def procurar(ctx, membro: discord.Member):
    cursor.execute("UPDATE ficha SET procurado = 1 WHERE user_id=?", (str(membro.id),))
    conn.commit()

    await ctx.send(f"{membro.mention} agora está PROCURADO.")

# REMOVER PROCURADO
@bot.command()
async def limpar(ctx, membro: discord.Member):
    cursor.execute("UPDATE ficha SET procurado = 0 WHERE user_id=?", (str(membro.id),))
    conn.commit()

    await ctx.send(f"{membro.mention} não está mais procurado.")

# BO
@bot.command()
async def bo(ctx, membro: discord.Member, *, texto):
    cursor.execute("UPDATE ficha SET bo=? WHERE user_id=?", (texto, str(membro.id)))
    conn.commit()

    await ctx.send(f"BO registrado para {membro.mention}")

TOKEN = "MTQ3MzM0MTQyOTcwMjA3MDMyMw.GOCEXi.x-nEQXydSybeYn7aCBZt13krjZrjvQysE8FLx4"
bot.run(TOKEN)
