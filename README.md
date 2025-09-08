# 🐞 Discord Bug Report Bot

A modular and professional Discord Bug Report Bot built with `discord.py 2.x`. This bot allows users to submit bug reports via buttons and modals, and enables developers to manage reports with status updates, reason logging, and history tracking.

---

## Features

- **📋 Bug Report Submission**
  - Users can click the `📋` button to open a modal and submit a detailed bug report.
  - Each report is stored in **MongoDB** with an automatically incremented `report_number`.

- **✅ Automatic Report Numbering**
  - Each report is assigned a unique number (`report_number`) for easy reference.
  - Reports are sent as professional embeds in a designated channel (`REPORT_CHANNEL_ID`).

- **🔧 Developer Action Buttons**
  - **✅ Fixed**: Mark the report as fixed.
  - **🔎 Checking**: Mark the report as under investigation.
  - **❌ Rejected**: Reject the report.
  - Each action opens a modal for developers to provide a reason for the status change.

- **📜 Report History**
  - Developers can view the full history of a report using:
    ```
    !history <report_number>
    ```
  - Displays an embed with:
    - Original bug description
    - Log of all status changes with timestamps and responsible developer
    - Current status of the report

- **🔒 Role-Based Permissions**
  - Only users with the developer role (`DEVELOPER_ROLE_ID`) can update report statuses or view report history.

---

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/SinaSeifi-f/Discord_BugReport.git
cd Discord_BugReport
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

- **Required packages:**
    - discord.py>=2.0.0
    - dotenv
    - pymongo

### 3. Configure Environment

- **Create a .env file:**
```bash
TOKEN=
MONGO_URI=
REPORT_CHANNEL_ID=
DEVELOPER_ROLE_ID=
```

### 4. Run the Bot
```bash
python main.py
```


## Usage
1. **Start the Bot**
    - Run python main.py to start the bot.
    - The bot will automatically load all cogs (report, actions, history).

2. **Setup Report Panel**
    - Use the command (developer-only):
    ```bash
    !setup
    ```
    - Sends an embed in the channel with a 📋 button for submitting bug reports.

3. **Submit a Bug Report**
    - Click the ``📋`` button to open a modal.
    - Enter a detailed description of the bug.
    - The bot sends the report embed in the configured report channel.

4. **Developer Actions**
    - Click one of the action buttons ``(✅ Fixed, 🔎 Checking, ❌ Rejected)`` on the report embed.
    - Provide a reason for the status change.
    - The embed updates with the new status and reason.

5. **View Report History**
    - View Report History
    ```bash
    !history <report_number>
    ```
    - Shows all status changes and the current status in an embed.


## Project Structure
```
Discord_BugReport/
├── cogs/
│   ├── report.py       # Handles bug report submission panel
│   ├── actions.py      # Developer action buttons and modals
│   ├── history.py      # Displays bug report history
├── utils/
│   ├── checks.py       # Developer role check
│   ├── database.py     # MongoDB database operations
├── main.py             # Main bot script
├── .env                # Environment variables (not tracked)
├── README.md           # This file
├── requirements.txt    # Python dependencies
```

## 🖼️ Screenshots

### Bug Report Embed
![Bug Report Embed](https://cdn.discordapp.com/attachments/1211658551488020520/1414641208004710474/image.png?ex=68c04eca&is=68befd4a&hm=06648b60aba0bb1070b777aa30d69cfa940767637487d193e1bce4ab93c67330&)

### Report History Embed
![Report History Embed](https://cdn.discordapp.com/attachments/1211658551488020520/1414642045242310849/image.png?ex=68c04f92&is=68befe12&hm=e623977008964f2976dcdb480c075fe329bb63a1ecd2648dd2e1290ec24486c3&)
