import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔥 Salut Chef ! Moi c'est ITACHI AI, le bot de Kinshasa.\nEnvoie-moi un message et je te réponds.\nTape /aide pour voir ce que je sais faire.")

async def aide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Je peux t'aider :\n- Répondre à tes questions\n- T'aider pour tes devoirs\n- Te motiver comme Itachi\nEnvoie juste ton message !")

async def repondre(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texte = update.message.text.lower()
    if "salut" in texte or "bonjour" in texte or "mbote" in texte:
        await update.message.reply_text("Mbote Chef ! 👋 Ça va ? Dis-moi, tu veux quoi aujourd'hui ?")
    elif "itachi" in texte:
        await update.message.reply_text("Itachi est là. 😎 Le génie d'Akatsuki. Que veux-tu que je fasse pour toi ?")
    elif "kinshasa" in texte:
        await update.message.reply_text("Kinshasa ma ville ! 🇨🇩 La plus belle ! Tu es dans quelle commune ?")
    else:
        await update.message.reply_text(f"J'ai bien reçu : '{update.message.text}'\nJe suis encore en train d'apprendre, mais bientôt je serai plus fort ! 🔥")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("aide", aide))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, repondre))
    print("ITACHI AI est en ligne...")
    app.run_polling()
