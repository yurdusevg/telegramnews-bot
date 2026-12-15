import asyncio
import html
import os
import re

import feedparser
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

from config import CATEGORIES, DB_PATH, MAX_NEWS
from database import Database


db = Database(DB_PATH)


def normalize_category(text):
    return (text or "").strip().lower()


def fetch_news(category):
    items = []
    for feed_url in CATEGORIES[category]["feeds"]:
        feed = feedparser.parse(feed_url)
        for entry in feed.entries:
            title = html.unescape(re.sub("<[^>]+>", "", entry.get("title", "Başlık yok"))).strip()
            link = entry.get("link", "")
            if title:
                items.append((title, link))
            if len(items) >= MAX_NEWS:
                break
        if len(items) >= MAX_NEWS:
            break
    return items[:MAX_NEWS]


def format_news(category, items):
    title = CATEGORIES[category]["title"]
    if not items:
        return f"📰 {title} haberleri şu anda alınamadı."

    lines = [f"📰 {title} Haberleri"]
    for index, (headline, link) in enumerate(items, start=1):
        if link:
            lines.append(f"{index}. {headline}\n{link}")
        else:
            lines.append(f"{index}. {headline}")
    return "\n\n".join(lines)


async def send_category_news(chat_id, category, context):
    if category not in CATEGORIES:
        return
    items = await asyncio.to_thread(fetch_news, category)
    await context.bot.send_message(chat_id=chat_id, text=format_news(category, items), disable_web_page_preview=True)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Telegram Haber Botuna hoş geldiniz!\n\n"
        "Komutlar:\n"
        "/haber <kategori> - Haberleri getir\n"
        "/kategoriler - Kategorileri listele\n"
        "/alarm <kategori> <dakika> - Periyodik alarm kur\n"
        "/alarmlar - Aktif alarmları listele\n"
        "/alarmiptal <kategori> - Alarmı kaldır"
    )


async def categories(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lines = ["📚 Haber kategorileri"]
    for key, value in CATEGORIES.items():
        lines.append(f"• {value['title']} — <code>{key}</code>")
    await update.message.reply_text("\n".join(lines), parse_mode="HTML")


async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Kullanım: /haber <kategori>\nÖrn: /haber spor")
        return

    category = normalize_category(context.args[0])
    if category not in CATEGORIES:
        await update.message.reply_text("Geçersiz kategori. Kategoriler için /kategoriler yazın.")
        return

    await update.message.reply_chat_action("typing")
    await send_category_news(update.effective_chat.id, category, context)


async def alarm(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 2:
        await update.message.reply_text("Kullanım: /alarm <kategori> <dakika>\nÖrn: /alarm teknoloji 30")
        return

    category = normalize_category(context.args[0])
    if category not in CATEGORIES:
        await update.message.reply_text("Geçersiz kategori. Kategoriler için /kategoriler yazın.")
        return

    try:
        interval = int(context.args[1])
    except ValueError:
        await update.message.reply_text("Dakika değeri tam sayı olmalıdır.")
        return

    if interval < 5 or interval > 1440:
        await update.message.reply_text("Alarm süresi 5 ile 1440 dakika arasında olmalıdır.")
        return

    chat_id = update.effective_chat.id
    db.set_alarm(chat_id, category, interval)
    schedule_alarm(context.application, chat_id, category, interval)
    await update.message.reply_text(
        f"⏰ {CATEGORIES[category]['title']} kategorisi için {interval} dakikada bir haber alarmı kuruldu."
    )


async def alarm_job(context: ContextTypes.DEFAULT_TYPE):
    data = context.job.data
    await send_category_news(data["chat_id"], data["category"], context)


async def alarms(update: Update, context: ContextTypes.DEFAULT_TYPE):
    rows = db.get_alarms(update.effective_chat.id)
    if not rows:
        await update.message.reply_text("Aktif alarmınız bulunmuyor.")
        return

    lines = ["⏰ Aktif alarmlar"]
    for _, category, interval in rows:
        lines.append(f"• {CATEGORIES[category]['title']} — {interval} dakika")
    await update.message.reply_text("\n".join(lines))


async def cancel_alarm(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Kullanım: /alarmiptal <kategori>")
        return

    category = normalize_category(context.args[0])
    chat_id = update.effective_chat.id
    db.remove_alarm(chat_id, category)

    job_name = alarm_job_name(chat_id, category)
    removed = context.application.job_queue.remove_job_by_name(job_name)
    if removed:
        await update.message.reply_text(f"⏰ {CATEGORIES.get(category, {}).get('title', category)} alarmı kaldırıldı.")
    else:
        await update.message.reply_text("Bu kategori için aktif alarm bulunamadı.")


def alarm_job_name(chat_id, category):
    return f"alarm:{chat_id}:{category}"


def schedule_alarm(application, chat_id, category, interval):
    job_queue = application.job_queue
    name = alarm_job_name(chat_id, category)
    job_queue.remove_job_by_name(name)
    job_queue.run_repeating(
        alarm_job,
        interval=interval * 60,
        first=interval * 60,
        name=name,
        data={"chat_id": chat_id, "category": category},
    )


def main():
    load_dotenv()
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN ortam değişkeni tanımlı değil.")

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("kategoriler", categories))
    application.add_handler(CommandHandler("haber", news))
    application.add_handler(CommandHandler("alarm", alarm))
    application.add_handler(CommandHandler("alarmlar", alarms))
    application.add_handler(CommandHandler("alarmiptal", cancel_alarm))

    for chat_id, category, interval in db.get_alarms():
        if category in CATEGORIES:
            schedule_alarm(application, chat_id, category, interval)

    application.run_polling()


if __name__ == "__main__":
    main()
