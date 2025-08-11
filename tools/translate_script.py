# #!/usr/bin/env python3
# # -*- coding: utf-8 -*-
#
# """
# 本地离线翻译脚本（基于 Hugging Face MarianMT）
# - 第一次运行会自动下载模型到本地缓存
# - 之后可完全离线运行
# - 支持直接调用 translate_text() 翻译任意字符串
# """
#
# from transformers import MarianMTModel, MarianTokenizer
#
#
# def load_model(src_lang: str, dest_lang: str):
#     """加载本地翻译模型"""
#     model_name = f"Helsinki-NLP/opus-mt-{src_lang}-{dest_lang}"
#     print(f"[INFO] 正在加载模型 {model_name} ...")
#     tokenizer = MarianTokenizer.from_pretrained(model_name)
#     model = MarianMTModel.from_pretrained(model_name)
#     return model, tokenizer
#
#
# def translate_text(text: str, src: str = "zh", dest: str = "en") -> str:
#     """翻译文本"""
#     model, tokenizer = load_model(src, dest)
#     batch = tokenizer([text], return_tensors="pt", padding=True)
#     gen = model.generate(**batch)
#     translated = tokenizer.batch_decode(gen, skip_special_tokens=True)
#     return translated[0]
#
#
# if __name__ == "__main__":
#     # 直接在这里修改要翻译的内容和语言
#     source_lang = "zh"  # 源语言
#     target_lang = "en"  # 目标语言
#     text_to_translate = "你好，世界！这是一个本地运行的翻译脚本。"
#
#     result = translate_text(text_to_translate, src=source_lang, dest=target_lang)
#     print(f"[原文] {text_to_translate}")
#     print(f"[译文] {result}")
