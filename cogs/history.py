from discord.ext import commands
import utils.database as database
from utils.checks import is_developer
import discord

class HistoryCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="history")
    async def history(self, ctx, report_number: int):
        if not is_developer(ctx.author):
            return await ctx.send("⛔ Only developers can run this command!")

        report = database.get_report(report_number)
        if not report:
            return await ctx.send("❌ Report not found!")

        logs = database.get_report_logs(report_number)

        embed = discord.Embed(
            title=f"📜 History for Bug #{report_number}",
            color=discord.Color.blurple()
        )

        embed.add_field(name="📋 Report", value=report["description"], inline=False)

        if logs:
            log_text = "\n".join([
                f"🕒 `{l['timestamp']}` | **{l['old_status']} → {l['new_status']}** | 👤 <@{l['updated_by']}>"
                + f"\n📝 Reason: {l['reason']}"
                for l in logs
            ])
            embed.add_field(name="📝 Change Logs", value=log_text, inline=False)
        else:
            embed.add_field(name="📝 Change Logs", value="No updates yet.", inline=False)

        embed.add_field(name="📌 Current Status", value=report["status"], inline=False)

        embed.set_footer(text="🐞 Bug Tracker • Ace Dev")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(HistoryCog(bot))
