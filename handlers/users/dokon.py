from aiogram import types, filters, Router, F
from keyboards.dokon_inline import (
    dokon_kiyim,
    dokon_narh,
    dokon_rang,
)
rt = Router()
@rt.message(filters.Command("dokon"))
async def dokon_hand(msg: types.Message):
    await msg.answer("qanday turdagi kiyim qidiryapsiz", reply_markup=dokon_kiyim())

@rt.callback_query(F.data.startswith("kiyim:"))
async def kiyim_hand(callback: types.CallbackQuery):
    # print(callback.data)
    kiyim = callback.data[7:]
    await callback.answer(f"siz {kiyim} tanladingiz!", show_alert=True)
    await callback.message.edit_text("endi rang tanlang", reply_markup=dokon_rang())

@rt.callback_query(F.data.startswith("rang:"))
async def rang_hand(callback: types.CallbackQuery):
    rang = callback.data[6:]
    await callback.answer(f"siz {rang} tanladingiz!")
    await callback.message.edit_text("narhini hal qiling ukam", reply_markup=dokon_narh())

@rt.callback_query(F.data.startswith("narh:"))
async def narh_hand(callback: types.CallbackQuery):
    narh = callback.data[6:]
    await callback.answer(f"siz {narh} tanladingiz!")
    await callback.message.delete()
    await callback.message.answer("mazza qilib kiying!!!")
