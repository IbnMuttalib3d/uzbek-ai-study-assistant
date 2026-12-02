# Uzbek AI Study Assistant

O‘zbek tilidagi o‘quvchilar uchun lokal AI yordamchi.

Ilova Streamlit interfeysi va Ollama orqali ishlaydi. Savollar lokal modelga yuboriladi; tashqi pullik API kaliti talab qilinmaydi.

## Imkoniyatlar

- O‘zbek tilida savol-javob
- Lokal `qwen2.5:7b` modeli bilan ishlash
- Oddiy chat interfeysi
- O‘quv va kundalik savollar uchun yordam

## O‘rnatish

1. Ollama’ni o‘rnating.
2. Modelni yuklang:

```bash
ollama pull qwen2.5:7bpy -m pip install -r requirements.txt
py -m pip install -r requirements.txt
py -m streamlit run app.py
