from aiogram import Router, types, F

rt = Router()


@rt.message(F.text == "photo")
async def photo_handler(msg: types.Message):
    await msg.answer("Photo komandasi ishladi!")


@rt.message(F.text == "gif")
async def gif_handler(msg: types.Message):
    await msg.answer("GIF komandasi ishladi!")


@rt.message(F.text == "azo")
async def azo_handler(msg: types.Message):
    await msg.answer("Azo komandasi ishladi!")


@rt.message(F.photo)
async def rasm_handler(msg: types.Message):
    rasm_id = msg.photo[-1].file_id
    await msg.answer_photo(rasm_id)


@rt.message(F.animation)
async def animation_handler(msg: types.Message):
    await msg.answer("GIF qabul qilindi!")