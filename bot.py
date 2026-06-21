import telebot
import threading
import time

TOKEN = "8824947827:AAGO4gJPf7yRr5ZeweAI8XWuCTpYhq_oJcU"
bot = telebot.TeleBot(TOKEN)

BASE_CAPTION = """↝⁺⊹𝖭𝖺𝗆𝖾 : Goddess
↝⁺⊹ 𝖤𝗉𝗂𝗌𝗈𝖽𝖾 : {ep}
↝ ⁺⊹𝖰𝗎𝖺𝗅𝗂𝗍𝗒 : 720
╌╴╶╴╎╶╴╶╌ 
֢ ↱‌ @Suiren_Grup ⁺⊹"""

FILES = {
    "goddess_ep1": "BQACAgQAAyEFAAMBCXXi0AADAmo31v5ju9rcb1H6B6p_4Juh5yjgAAKAIgACcYthUU6a0Q_gMCbTPAQ",
    "goddess_ep2": "BQACAgQAAyEFAAMBCXXi0AADA2o31v55EfMvc6GKRyiA5S5nPGUWAAJrIQAC_AJpUai2WbyZcpzNPAQ",
    "goddess_ep3": "BQACAgQAAyEFAAMBCXXi0AADBGo31v4zszqiWB0wqvc4YNtVZri8AALOIQAC_AJpURFZ92dBlDRYPAQ",
    "goddess_ep4": "BQACAgQAAyEFAAMBCXXi0AADBWo31v4qNE0KVOEM7OZSirvmegPQAAJyHQAC_AJxUYj6_Ys8jT52PAQ",
    "goddess_ep5": "BQACAgQAAyEFAAMBCXXi0AADBmo31v42I1bcEHgXhTUul89Wx7I9AAJOGgACuBGhUbC73uUjig0fPAQ",
    "goddess_ep6": "BQACAgQAAyEFAAMBCXXi0AADB2o31v7oQt1ZHWXkGAWxcqUxm4YOAAJSHwACuBGZUVpqk7mD59CXPAQ",
    "goddess_ep7": "BQACAgQAAyEFAAMBCXXi0AADCGo31v5AJLoEm2G2CtRbfBSQzY4hAAJTHwACuBGZUaqoDp-Avsw7PAQ",
    "goddess_ep8": "BQACAgQAAyEFAAMBCXXi0AADCWo31v5oox7ZZwEudtzflC5yh2ynAAJUHwACuBGZUWxHfD4gXOdFPAQ",
    "goddess_ep9": "BQACAgQAAyEFAAMBCXXi0AADCmo31v7I2pwDcOrSA2dYSfq6eIEAAz4fAAK4EZlRPq1dMJEHBQw8BA",
    "goddess_ep10": "BQACAgQAAyEFAAMBCXXi0AADC2o31v7_tDjB-NioPEW5Uam10Q1gAAJBHwACuBGZUZNzEnTWENGnPAQ",
    "goddess_ep11": "BQACAgQAAyEFAAMBCXXi0AADDGo31v6-BiVls_WMvmUx_1M8PquTAAJDHwACuBGZUXpmxW9q7FzbPAQ",
    "goddess_ep12": "BQACAgQAAyEFAAMBCXXi0AADDWo31v7Xb_KAu2mDnDpQUA0Qk-xmAAJIHwACuBGZUUdy1Gr4XA-oPAQ",
    "goddess_ep13": "BQACAgQAAyEFAAMBCXXi0AADDmo31v71BMx4pYgqlXMpLCCcAhq9AAJNHwACuBGZUQjkQ0meT9LkPAQ",
}

@bot.message_handler(commands=['start'])
def start(message):
    args = message.text.split()

    if len(args) > 1:
        key = args[1]

        if key in FILES:

            ep_number = key.split("_ep")[-1]
            caption = BASE_CAPTION.format(ep=ep_number)

            sent = bot.send_video(
                message.chat.id,
                FILES[key],
                caption=caption
            )

            bot.send_message(
                message.chat.id,
                "💾 فیلم ارسال شد.\n\n⏳ این ویدیو بعد از ۶۰ ثانیه حذف میشه.\nبرای نگه داشتنش به Saved Messages فوروارد کن."
            )

            def delete_video():
                time.sleep(60)
                try:
                    bot.delete_message(message.chat.id, sent.message_id)
                except:
                    pass

            threading.Thread(target=delete_video).start()

        else:
            bot.send_message(message.chat.id, "❌ پیدا نشد")

    else:
        bot.send_message(message.chat.id, "🎬 از کانال وارد شو")

bot.infinity_polling()