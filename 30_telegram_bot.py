from telegram import Bot, Update
from telegram.ext import CommandHandler, Updater
def start(update,context):
    update.message.reply_text('hi')
updater=Updater('TOKEN',use_context=True)
updater.dispatcher.add_handler(CommandHandler('start',start))
print('run with a valid TOKEN')