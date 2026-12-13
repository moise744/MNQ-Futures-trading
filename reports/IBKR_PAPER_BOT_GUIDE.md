# ODM1-T paper bot: setup and daily use

The bot trades ODM1-T on your Interactive Brokers **paper** account and writes every day to `reports/paper_journal_odm1t.csv`. It refuses to run on a real-money account.

## One-time setup
1. Open the IBKR account and create the **paper** account (Client Portal → Settings → Paper Trading Account). The paper username is different from your real one.
2. Turn on the market-data subscription for **CME futures** on the real account. The paper account uses the same subscriptions, and the bot needs real-time MNQ bars at 09:30-09:35 New York.
3. Install **IB Gateway** (stable version) from the IBKR website. Log in with the **paper** username and choose "Paper Trading".
4. In IB Gateway: Configure → Settings → API → Settings:
   - tick **Enable ActiveX and Socket Clients**;
   - **Socket port 4002** (the paper default);
   - untick **Read-Only API**, so the bot can place paper orders;
   - add `127.0.0.1` to **Trusted IPs**.
5. Test without trading: open a command window in the project folder and run
   `python scripts\ibkr_odm1t_bot.py --check`
   It prints your paper account (starting with **DU**), the MNQ contract and the latest bars. **It places no order.** Send me the output.

## Every trading day
- Before **16:30 Kigali** (New York winter time, until mid-March) or **15:30 Kigali** (summer time): start IB Gateway with the paper login, then double-click **`RUN_PAPER_BOT.bat`**.
- The bot waits until 09:35 New York. If there is no signal, it writes "no signal" and stops. If there is a signal, it buys or sells 1 micro at market, sets the 1.25R trailing stop at the broker, and closes anything still open at 15:59 New York (22:59 Kigali in winter).
- Leave the computer and IB Gateway on until 23:00 Kigali on signal days. If the window shows an error, send me the text.

## What the bot will never do
- Trade a real-money account.
- Trade more than once a day, or more than the set quantity (1 micro).
- Keep trading after the kill switch (mean result below −0.263R after 40 trades, −0.166R after 80, −0.123R after 120, −0.080R after 200).

## Offline checks you can run any time
- `python scripts\ibkr_odm1t_bot.py --parity`: the bot's decisions against the research code on the last 150 sessions (last run: 0 mismatches in 150 sessions, 55 signals).
- `python scripts\ibkr_odm1t_bot.py --simulate 2026-05-20`: one past day through the whole bot path with a pretend broker.
