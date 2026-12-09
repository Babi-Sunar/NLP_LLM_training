import re

msg = """
मिति २०८३-०६-२३ (2083-12-07): सम्पर्क +977-9841234567 वा
rishi@pyloortech.com। यो service एकदम राम्रो छ। #PokharaUniv
Citizenship number : 12-01-72-34225
"""

# 1. Privacy Anonymization (Mask PII before model training)
anon = re.sub(r'(\+977[-\s]?)9[78]\d{8}', '[PHONE]', msg) #phone number is anonymized into [PHONE]
anon = re.sub(r'[\w.-]+@[\w.-]+\.\w+', '[EMAIL]', anon)
anon = re.sub(r'\d{2}-\d{2}-\d{2}-\d{5}','[CITIZENSHIP_ID]', anon)

# 2. Separate Devanagari Script vs. ASCII/Romanized Words
devanagari_tokens = re.findall(r'[\u0900-\u097F]+', anon)
roman_tokens = re.findall(r'\b[a-zA-Z]+\b', anon)
dates = re.findall(r'\d{4}[-/]\d{2}[-/]\d{2}|\d{2}[-/]\d{2}[-/]\d{4}', anon)

print('Anonymized:', anon.strip())
print('Devanagari:', devanagari_tokens, '| Roman:', roman_tokens, 'BS date :', dates)