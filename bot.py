from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, MessageHandler, Filters
import logging

# Habilitar logs para depuración
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

TOKEN = "8313130520:AAEyRE4XauW-bb2IqOsuijG54fEIHLEl4xI"

# Links alternativos si no quieren compartir
LINKS = [
    ("Baddies topics", "https://link-center.net/1383489/pbMIF1kGfNXf"),
    ("Cod Points topics", "https://link-hub.net/1383489/3DrtFoeBPSzT"),
    ("Highschool Bitches", "https://link-target.net/1383489/V2x3PSoNkUh1"),
]

# Guardar IDs de los últimos mensajes enviados
ultimo_mensaje_es = None
ultimo_mensaje_en = None

def bienvenida(update, context):
    global ultimo_mensaje_es, ultimo_mensaje_en
    for member in update.message.new_chat_members:
        username = f"@{member.username}" if member.username else member.first_name

        # Mensajes en español e inglés
        mensaje_es = (
            f"👋 Bienvenido {username}!\n\n"
            f"⚡ Para acceder al contenido debes **COMPARTIR este canal 3 veces**.\n\n"
            f"🔗 O si prefieres, accede con los siguientes links:"
        )

        mensaje_en = (
            f"👋 Welcome {username}!\n\n"
            f"⚡ To access the content you must **SHARE this channel 3 times**.\n\n"
            f"🔗 Or if you prefer, use the following links:"
        )

        # Crear botones
        botones = [
            [InlineKeyboardButton("✅ Compartir ahora / Share now", url="https://t.me/share/url?url=https://t.me/TuCanal")]
        ]
        for texto, url in LINKS:
            botones.append([InlineKeyboardButton(texto, url=url)])
        reply_markup = InlineKeyboardMarkup(botones)

        # Crear texto plano con los links
        links_texto = "\n".join([f"{texto}: {url}" for texto, url in LINKS])

        # Borrar mensajes anteriores de bienvenida si existen
        for msg_id in [ultimo_mensaje_es, ultimo_mensaje_en]:
            if msg_id:
                try:
                    context.bot.delete_message(chat_id=update.effective_chat.id, message_id=msg_id)
                    logging.info(f"Mensaje {msg_id} borrado correctamente")
                except Exception as e:
                    logging.warning(f"No se pudo borrar el mensaje {msg_id}: {e}")

        # Enviar mensaje en español con links en texto
        msg_es = update.message.reply_text(f"{mensaje_es}\n\n{links_texto}", parse_mode="Markdown")
        # Enviar mensaje en inglés con botones y links en texto
        msg_en = update.message.reply_text(f"{mensaje_en}\n\n{links_texto}", reply_markup=reply_markup, parse_mode="Markdown")

        # Guardar IDs de los últimos mensajes
        ultimo_mensaje_es = msg_es.message_id
        ultimo_mensaje_en = msg_en.message_id

def borrar_status(update, context):
    """Borrar automáticamente los mensajes de unión o salida del sistema"""
    try:
        context.bot.delete_message(chat_id=update.effective_chat.id, message_id=update.message.message_id)
        logging.info(f"Mensaje de sistema {update.message.message_id} borrado")
    except Exception as e:
        logging.warning(f"No se pudo borrar mensaje de sistema {update.message.message_id}: {e}")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    # Detectar nuevos miembros y enviar bienvenida
    dp.add_handler(MessageHandler(Filters.status_update.new_chat_members, bienvenida))
    # Borrar automáticamente mensajes de unión/salida
    dp.add_handler(MessageHandler(Filters.status_update.new_chat_members | Filters.status_update.left_chat_member, borrar_status))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
