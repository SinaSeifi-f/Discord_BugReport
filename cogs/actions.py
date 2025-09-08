import discord
from discord.ext import commands
from utils.checks import is_developer
import utils.database as database
from datetime import datetime

class ActionReasonModal(discord.ui.Modal):
    def __init__(self, report_number, status, parent_view):
        super().__init__(title=f"{status} Reason")
        self.report_number = report_number
        self.status = status
        self.parent_view = parent_view

        self.reason = discord.ui.TextInput(
            label="📝 Reason for Status Change",
            style=discord.TextStyle.paragraph,
            placeholder="Enter reason here...",
            required=False
        )
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        user = interaction.user
        database.update_report_status(
            self.report_number, self.status, user.id, self.reason.value
        )

        embed = interaction.message.embeds[0]

        colors = {
            "Fixed 🟢": discord.Color.green(),
            "Checking 🔵": discord.Color.blue(),
            "Rejected 🔴": discord.Color.red()
        }
        embed.color = colors.get(self.status, discord.Color.red())

        reason_text = self.reason.value if self.reason.value else "No reason provided"

        new_fields = [
            (field.name, field.value, field.inline)
            for field in embed.fields
            if field.name not in ["📝 Reason", "📌 Status"]
        ]

        new_fields.append(("📝 Reason", reason_text, False))
        new_fields.append(("📌 Status", f"**{self.status}** | 👨‍💻 Updated by: {user.mention}", False))

        embed.clear_fields()
        for name, value, inline in new_fields:
            embed.add_field(name=name, value=value, inline=inline)

        embed.timestamp = datetime.utcnow()
        embed.set_footer(text="🐞 Bug Tracker • Ace Dev")

        await interaction.message.edit(embed=embed, view=self.parent_view)
        await interaction.response.send_message("✅ Status updated successfully!", ephemeral=True)


class BugActionView(discord.ui.View):
    def __init__(self, report_number):
        super().__init__(timeout=None)
        self.report_number = report_number

    @discord.ui.button(label="✅ Fixed", style=discord.ButtonStyle.success)
    async def fix(self, interaction, button):
        if not is_developer(interaction.user):
            return await interaction.response.send_message("⛔ Only developers can update reports!", ephemeral=True)
        modal = ActionReasonModal(self.report_number, "Fixed 🟢", self)
        await interaction.response.send_modal(modal)

    @discord.ui.button(label="🔎 Checking", style=discord.ButtonStyle.primary)
    async def checking(self, interaction, button):
        if not is_developer(interaction.user):
            return await interaction.response.send_message("⛔ Only developers can update reports!", ephemeral=True)
        modal = ActionReasonModal(self.report_number, "Checking 🔵", self)
        await interaction.response.send_modal(modal)

    @discord.ui.button(label="❌ Rejected", style=discord.ButtonStyle.danger)
    async def reject(self, interaction, button):
        if not is_developer(interaction.user):
            return await interaction.response.send_message("⛔ Only developers can update reports!", ephemeral=True)
        modal = ActionReasonModal(self.report_number, "Rejected 🔴", self)
        await interaction.response.send_modal(modal)


class ActionsCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

async def setup(bot):
    await bot.add_cog(ActionsCog(bot))
