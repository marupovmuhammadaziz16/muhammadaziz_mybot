
from aiogram import Router, types, Bot, F

rt = Router()

majburiy = [
    "@salom23754",
    "-1003124639982"
]


@rt.message(F.text == "/start")
async def start(msg: types.Message, bot: Bot):

    holat = []

    for i in majburiy:
        user = await bot.get_chat_member(
            chat_id=i,
            user_id=msg.from_user.id
        )

        if user.status in ["kicked", "left"]:
            holat.append(i)

    if holat:
        await msg.answer("Barcha kanallarga obuna bo'ling!")

        n = ""

        for kanal in holat:
            if kanal.startswith("@"):
                n += f"https://t.me/TAKSILAR_BUVAYDA{kanal[1:]}\n"
            else:
                n += f"{kanal} kanaliga obuna bo'ling\n"

        await msg.answer(n)
        return

    await msg.answer("Xush kelibsiz, hurmatli foydalanuvchi!")
