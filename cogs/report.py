import discord
from discord.ext import commands
from utils.checks import is_developer
import utils.database as database

class BugReportModal(discord.ui.Modal, title="🐞 Submit Bug Report"):
    bug = discord.ui.TextInput(
        label="🚨 Bug Description",
        style=discord.TextStyle.paragraph,
        placeholder="Describe the bug in detail...",
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        report_id, report_number = database.add_report(interaction.user.id, self.bug.value)
        from cogs.actions import BugActionView

        embed = discord.Embed(
            title=f"🐞 Bug Report #{report_number}",
            description=f"new reported by **{interaction.user.mention}**",
            color=discord.Color.orange()
        )
        embed.add_field(name="📋 Report", value=self.bug.value, inline=False)
        embed.add_field(name="📌 Status", value=f"⏳ Pending\n👤 Reporter: {interaction.user.mention}", inline=False)
        embed.timestamp = discord.utils.utcnow()
        embed.set_footer(text="🐞 Bug Tracker • Ace Dev")

        view = BugActionView(report_id)
        channel = interaction.client.get_channel(int(interaction.client.REPORT_CHANNEL_ID))
        await channel.send(embed=embed, view=view)

        await interaction.response.send_message("✅ Your bug report has been submitted. Thanks for helping us improve 💙", ephemeral=True)


class ReportButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="📋", style=discord.ButtonStyle.blurple,)
    async def report_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        modal = BugReportModal()
        await interaction.response.send_modal(modal)


class ReportCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="setup")
    async def setup_report(self, ctx):
        if not is_developer(ctx.author):
            return await ctx.send("⛔ You don’t have permission!")

        embed = discord.Embed(
            title="🚨 Bug Report System",
            description="Found a bug? Click the button below and let us know!\n"
                        "🔧 Our dev team will review it as soon as possible ❤️",
            color=discord.Color.gold()
        )

        view = ReportButton()
        await ctx.send(embed=embed, view=view)


async def setup(bot):
    await bot.add_cog(ReportCog(bot))
