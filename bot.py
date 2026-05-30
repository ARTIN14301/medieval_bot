from telethon import TelegramClient, events
import json
import os
from random import randint

BOT_TOKEN = "8919439033:AAHYQlNGEJpdag_5-fl-LWxm6Er8N30kd64"  # توکن واقعی رو بذار
API_ID = 6
API_HASH = "eb06d4abfb49dc3eeb1aeb98ae0f581e"

bot = TelegramClient('bot_session', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

players = {}

def load_data():
    global players
    if os.path.exists("players.json"):
        with open("players.json", "r") as f:
            players = json.load(f)

def save_data():
    with open("players.json", "w") as f:
        json.dump(players, f, indent=4)

@bot.on(events.NewMessage(pattern='/start'))
async def start(event):
    user_id = str(event.sender_id)
    if user_id not in players:
        players[user_id] = {
            "name": (await event.get_sender()).first_name,
            "level": 1,
            "exp": 0,
            "gold": 100,
            "army": 10,
            "title": "شوالیه عادی"
        }
        save_data()
        await event.reply("⚔️ به دنیای جنگ‌های قرون وسطا خوش اومدی!\nتو الان یک شوالیه عادی هستی.\n\nدستورات:\n/status - وضعیت خودت\n/fight - جنگ با دشمن\n/upgrade - ارتقا ارتش")
    else:
        await event.reply("به بات خوش برگشتی! از /status استفاده کن.")

@bot.on(events.NewMessage(pattern='/status'))
async def status(event):
    user_id = str(event.sender_id)
    p = players.get(user_id)
    if p:
        txt = f"⚔️ {p['title']} {p['name']}\n📊 سطح: {p['level']}\n✨ تجربه: {p['exp']}/100\n💰 طلا: {p['gold']}\n🛡️ ارتش: {p['army']} سرباز"
        await event.reply(txt)
    else:
        await event.reply("اول /start رو بزن!")

@bot.on(events.NewMessage(pattern='/fight'))
async def fight(event):
    user_id = str(event.sender_id)
    p = players.get(user_id)
    if not p:
        await event.reply("اول /start رو بزن!")
        return
    
    enemy_power = randint(5, 20)
    your_power = p['army'] + randint(1, 10)
    
    if your_power > enemy_power:
        gold_earned = randint(10, 50)
        exp_earned = randint(5, 20)
        p['gold'] += gold_earned
        p['exp'] += exp_earned
        p['army'] += randint(1, 3)
        
        if p['exp'] >= 100:
            p['level'] += 1
            p['exp'] = 0
            p['title'] = f"شوالیه سطح {p['level']}"
            await event.reply(f"🎉 تبریک! به سطح {p['level']} رسیدی! 🎉")
        
        save_data()
        await event.reply(f"⚔️ پیروز شدی!\n💰 {gold_earned} طلا\n✨ {exp_earned} تجربه\n🛡️ ارتش +{randint(1,3)} سرباز")
    else:
        lost_gold = randint(10, 30)
        p['gold'] = max(0, p['gold'] - lost_gold)
        save_data()
        await event.reply(f"💔 شکست خوردی! {lost_gold} طلا از دست دادی.\nبرو ارتشت رو قویتر کن!")

@bot.on(events.NewMessage(pattern='/upgrade'))
async def upgrade(event):
    user_id = str(event.sender_id)
    p = players.get(user_id)
    if not p:
        await event.reply("اول /start رو بزن!")
        return
    
    cost = 50
    if p['gold'] >= cost:
        p['gold'] -= cost
        p['army'] += 5
        save_data()
        await event.reply(f"✅ ارتش تو قویتر شد! +۵ سرباز.\n💰 طلای باقی‌مونده: {p['gold']}")
    else:
        await event.reply(f"❌ طلا کافی نیست! نیاز به {cost} طلا داری.\n💰 طلای تو: {p['gold']}")

print("✅ بات با موفقیت روشن شد!")
load_data()
bot.run_until_disconnected()
