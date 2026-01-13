import google.generativeai as genai

genai.configure(api_key="AIzaSyAh2k9csC_j5-JLaRiz0VMWXKE024A3YUI")

for m in genai.list_models():
    print(m.name)