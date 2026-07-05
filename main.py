import os
import discord
from discord.ext import commands
from discord.ui import Select, View
from server import keep_alive

# インテントの設定
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# 職業を選ぶプルダウンメニュー
class JobSelect(Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="⚔️ アタッカー (DPS)", description="火力担当を募集！"),
            discord.SelectOption(label="🛡️ タンク", description="盾役・最前線担当を募集！"),
            discord.SelectOption(label="💖 ヒーラー", description="回復・サポート役を募集！"),
            discord.SelectOption(label="💻 エンジニア", description="開発・技術担当を募集！"),
            discord.SelectOption(label="🎨 デザイナー", description="UI/UX・イラスト担当を募集！")
        ]
        super().__init__(placeholder="募集したい職業を選んでね...", max_values=1, min_values=1, options=options)

    async def callback(self, interaction: discord.Interaction):
        job = self.values[0]
        embed = discord.Embed(
            title="📢 新しい職業募集！",
            description=f"{interaction.user.mention} さんがメンバーを募集しています！",
            color=discord.Color.blue()
        )
        embed.add_field(name="募集中の職業", value=job, inline=False)
        embed.set_footer(text="興味がある人は反応するか、スレッドで連絡してね！")
        
        # 募集メッセージを送信
        await interaction.response.send_message(embed=embed)

class JobSelectView(View):
    def __init__(self):
        super().__init__()
        self.add_item(JobSelect())

@bot.event
async def on_ready():
    print(f"ログイン完了: {bot.user}")

@bot.command(name="recruit")
async def recruit(ctx):
    """職業募集メニューを表示するコマンド"""
    await ctx.send("どの職業を募集する？", view=JobSelectView())

# Webサーバーを起動してRenderのスリープを防ぐ
keep_alive()

# BOTの起動
TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)
