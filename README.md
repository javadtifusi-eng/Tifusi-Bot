<p align="center">
  <img src="docs/brand/logo.png" width="180" alt="Tifusi logo" />
</p>

<h1 align="center">TIFUSI BOT</h1>

<div align="center">

**Telegram bot for selling VPN subscriptions — version 4.1**

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![python-telegram-bot](https://img.shields.io/badge/PTB-20+-green.svg)](https://github.com/python-telegram-bot/python-telegram-bot)
[![Support](https://img.shields.io/badge/Support-26A5E4.svg?logo=telegram&logoColor=white)](https://t.me/javadheydeari)
[![Version](https://img.shields.io/badge/Version-4.1-magenta.svg)](#)
[![License](https://img.shields.io/badge/License-Source--available-red.svg)](LICENSE)

<img src="docs/brand/gb.png" height="14" alt="" /> <b>English</b> &nbsp;·&nbsp; <img src="docs/brand/ir.png" height="14" alt="" /> <a href="README.fa.md">فارسی</a>

⭐ If this project is useful to you, give it a **Star**!

</div>

---

## 📋 Overview

**Tifusi Bot** is a complete Telegram storefront for selling VPN subscriptions. It works only with **[Tifusi Panel](https://github.com/javadtifusi-eng/Tifusi-Panel)**.

The customer taps "Buy subscription", picks a service (protocol), then a plan, and sends the username they want. The bot does the rest: payment, creating the user on the least busy panel, delivering the **connection details**, **subscription link** and **QR code**, expiry reminders, renewals and refunds, all automatically. ⚡

> 🔑 **No app to install.** IKEv2 and L2TP customers connect with the phone's own VPN settings: the bot sends the connection type, server, username, password (and the shared secret for L2TP), and its "Connection guide" menu walks through the steps; on iPhone a profile installs in one tap. IKEv2 and L2TP buyers type their own password right after the username or tap "Random password". Xray uses the subscription link in v2rayNG or Streisand. Renewing keeps the link, QR and password unchanged.

### 📡 Protocols come straight from the panel

The bot knows every service, but **only offers a service to customers when the panel has a host for it**:

| Service in the bot | Panel protocols |
|---|---|
| 🌐 Xray | VLESS / VMess / Trojan / Shadowsocks |
| ⚡ Hysteria2 | Hysteria2 |
| 🛡 IKEv2 | IKEv2 |
| 🔗 L2TP | L2TP |
| 🔒 WireGuard | WireGuard (once added to the panel) |

- If the panel only has IKEv2, the bot only sells IKEv2.
- Added a new protocol on the panel? In the bot tap "🖥 Panel management → panel → 🔄 Check connection" (it is also checked automatically every 5 minutes) and it goes on sale. Remove a host and its service is taken off sale automatically and the admin is notified.
- A customer who buys IKEv2, for example, gets access to IKEv2 **only**, not to every protocol.

**Adding a panel:** Panel management → ➕ Add panel → name, panel address (for example `https://panel.example.com`), and the panel admin's username and password. The bot tests the connection and reads the panel's protocols and groups; you then pick a **group** for each available service, or "Don't sell on this panel", and finally the location and user cap.

**Service → group mapping:** a panel group decides which servers a user can reach; a server that is in no group is available to everyone. The mapping can be changed at any time from the panel details → "🧩 Choose service groups".

> ♻️ **Upgrading from older versions:** on first start, panels from very old versions that are not Tifusi Panel are removed from the bot and their orders are archived (they stay in the statistics). Users, wallets, plans and Tifusi Panel orders are untouched. Take a copy from "💾 Backup" before upgrading.

---

## ✨ Features

| Area | Description |
|---|---|
| 🛍️ **Plan store** | The buy menu offers two services, IKEv2 and Xray (an IKEv2 buyer can also connect with L2TP and PPTP); each service has its own plans with data, duration, price and simultaneous device limit |
| 🙍‍♂️ **Service page** | Username, service bought, data used and left, last connection and the expiry date in the Persian calendar; no separator lines, full-width buttons |
| 📡 **Protocols from the panel** | Only protocols that have hosts on the panel are sold; panel changes apply automatically |
| 📱 **Full delivery** | An image card with the Tifusi mark, data and expiry and the subscription QR; buttons to install the iPhone profile and copy the subscription link; and for IKEv2 and L2TP a message with the manual connection details |
| 🔑 **Test account** | Once per user; off by default and enabled from General settings |
| 🖥️ **Multiple panels** | Several servers with custom capacity; when one panel is full, new purchases move to the next |
| 🔄 **Smart renewal** | Always renews the same user on the same panel; link, QR and password stay the same |
| 📊 **Wallet and receipts** | Top up by sending a receipt, approved or rejected by the admin; atomic balance deduction (double tap = one purchase); the wallet shows the date of the last charge |
| 💳 **Card-to-card through a ticket** | No fixed card number in the bot: when a customer picks card-to-card (purchase, renewal or top-up), a "card number request" ticket opens for the main admin; the admin's reply goes to the customer with the amount, and the bot waits for that payment's receipt photo |
| 🧾 **Wallet ledger** | Every wallet move is recorded with the balance after it; a purchase or renewal cut off by a restart is reported to the admin on start; a panel reply lost after the panel already did the work is not refunded twice; a receipt for a deleted plan goes to the wallet |
| ⏰ **Expiry reminders** | Automatic messages 3 days and 1 day before expiry and on expiry, with a renew button |
| 🧵 **Report group topics** | Once the group id is set (Topics on, the bot an admin that may manage topics) the bot creates its own topics: sales, payments, users, tickets, status, backup and report |
| 📢 **Broadcast** | Text or photo to all users at a Telegram-safe rate, with a result report |
| 💾 **Backup** | Instant backup (main admin only), automatic daily backup (to the admin and an optional channel) and restore from inside the bot |
| 🔐 **Security** | The panel's TLS certificate is always checked (the panel needs a valid certificate); old buttons of a deleted service show nothing; admins can't be blocked; names like t+digits are reserved for test accounts |
| 🛡️ **Admin panel** | Sales statistics and management of orders, plans, panels, users and admins |

---

## 🚀 One-line install (recommended)

On an Ubuntu server (20.04 or later), run as root:

```bash
bash <(curl -Ls https://raw.githubusercontent.com/javadtifusi-eng/Tifusi-Bot/main/install.sh)
```

> ⚠️ This link is public; anyone can install without logging in.

The installer starts with a colored interface and does the following automatically:

```
  _____ ___ _____ _   _ ____ ___
 |_   _|_ _|  ___| | | / ___|_ _|
   | |  | || |_  | | | \___ \| |
   | |  | ||  _| | |_| |___) || |
   |_| |___|_|    \___/|____/___|
          ____   ___ _____
         | __ ) / _ \_   _|
         |  _ \| | | || |
         | |_) | |_| || |
         |____/ \___/ |_|

  🤖 Tifusi Bot — VPN subscription store | version 4.0
```

1. ✅ Installs prerequisites (Python, pip and the required libraries)
2. ✅ Downloads the bot file and checks it
3. ✅ Asks for your **bot token** and **admin ID**
4. ✅ Creates a systemd service (starts automatically after reboot)
5. ✅ Creates the `tifusi bot` command to bring the menu back at any time

### 📖 Installer management menu

After installing, type `tifusi bot` in the terminal to bring this menu back (`tifusi panel` opens the Tifusi Panel menu):

```
1) Install / Reinstall bot
2) Update bot (from GitHub — settings preserved)
3) Edit bot token
4) Edit admin ID
5) Restart bot
6) Bot status
7) Live logs (exit: Ctrl+C)
8) Uninstall bot
0) Exit
```

---

## 🔧 Manual install

```bash
# 1) Prerequisites
apt update && apt install -y python3 python3-pip
pip3 install python-telegram-bot[job-queue] requests qrcode pillow --break-system-packages

# 2) Download the bot
curl -Ls https://raw.githubusercontent.com/javadtifusi-eng/Tifusi-Bot/main/bot.py -o /root/bot.py

# 3) Set the token and admin (lines at the top of the file)
nano /root/bot.py
# BOT_TOKEN = "token from @BotFather"
# ADMIN_ID = numeric ID from @userinfobot

# 4) Run
python3 /root/bot.py
```

---

## ⚙️ Tifusi Panel requirements

The bot needs **[Tifusi Panel](https://github.com/javadtifusi-eng/Tifusi-Panel)** to create accounts. Check the following on each panel:

- [ ] The panel is installed and its address (preferably HTTPS with a valid certificate) is reachable from the bot server
- [ ] Create **a separate admin** for the bot in the panel (Settings → Admins) with **Users** and **Groups** permissions; do not use the panel owner's account
- [ ] Cores and **hosts** for the services you sell are defined on the panel (every protocol with a host is sold by the bot)
- [ ] (Optional) You created a **group** in the panel for each service to decide which servers its users connect to; without groups every server is public

---

## 📐 Plan rules

| Rule | Description |
|---|---|
| Data | The first number in the plan title = data in GB · the word «نامحدود» (unlimited) = no cap |
| Price | Don't put the price **first in the title** (it would be read as the data amount) |
| Devices | 1 to 5 simultaneous devices · 0 = no device limit |
| Panel capacity | Only active, unexpired services are counted · renewals are never blocked by a full panel |

---

## 💾 Backup and restore

- **Admin panel → 💾 Backup → 📥 Get backup now:** a `.db` file with users, wallet balances, orders, receipts, panels, plans and settings.
- **Automatic backup:** every night at 3:00 to the main admin (can be turned off). If you set a "Backup channel ID" in "⚙️ General settings", it is sent there too; the bot must be an admin in that channel.
- **Restore:** main admin only: 💾 Backup → ♻️ Restore → send the file → confirm. The previous database is kept next to it with a `.before-restore` suffix.

---

## 🖼️ Screenshot

<div align="center">

**One-line installer with a graphical menu:**

![Tifusi Bot Installer](screenshot.png)

</div>

---

## ❓ FAQ

**Users' VPN dropped for a moment after a purchase. Why?**
When any user is created or changed, Tifusi Panel syncs the node configuration again and connections may drop and reconnect briefly. The bot makes only that one change on the panel for each purchase.

**I added a new protocol on the panel but it doesn't show in the bot.**
In the bot: 🖥 Panel management → panel → 🔄 Check connection. If you had previously chosen "Don't sell on this panel" for that protocol, enable it again from "🧩 Choose service groups".

**How many users can the bot serve at once?**
Messages from different users are processed concurrently and the panel login is not repeated for each purchase, so one slow purchase doesn't make others wait. The real bottleneck is the panel's speed and node syncing, not the bot.

**My bot token leaked?**
Send `/revoke` to @BotFather and enter the new token from the `tifusi bot` menu (option 3).

---

## 📬 Contact

[![Support](https://img.shields.io/badge/Support-26A5E4.svg?logo=telegram&logoColor=white)](https://t.me/javadheydeari)

---

## 🤝 Support

- 🐞 Found a bug? Report it in **Issues**
- ⭐ Useful? Don't forget to **Star** it!

---

## 📜 License

Tifusi Bot is **source-available, not open source**. You may read the code, install the unmodified bot and use it to sell your own service. Copying any part of the code, modifying and republishing it, rebranding it or selling the bot itself requires written permission. See [LICENSE](LICENSE).

<div align="center">

Made with ❤️ for VPN sellers

</div>
