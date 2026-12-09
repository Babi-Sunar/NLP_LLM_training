import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from transformers import AutoTokenizer
import re
nltk.download('punkt_tab', quiet=True)

##1. Abbreviation Trap (6 periods, only 2 real sentences!)
# trap = "Dr. R. K. Thapa visited P.U. at 10.30 a.m. He taught NLP."
# print('Naive split:', len(trap.split('.')), '| Punkt:', len(sent_tokenize(trap)))

# # 2. Simulate Word-level OOV (<UNK>) Failure
# vocab = {'the', 'model', 'is', 'good'}
# test_words = word_tokenize('The model is hyper-generalizable!')
# print('Word-level:', [w.lower() if w.lower() in vocab else '<UNK>' for w in test_words])

# # 3. Subword Tokenization (Zero OOV via WordPiece)
# tok = AutoTokenizer.from_pretrained('bert-base-uncased')
# print('WordPiece:', tok.tokenize('The model is hyper-generalizable!'))

#sent tokenize behavior in nepali word
nepali_trap = '''राम विद्यालय गयो। उसले त्यहाँ साथीहरू भेट्यो। के तिमी पनि विद्यालय जान्छौ? आज मौसम निकै राम्रो छ।'''
# nepali_sent_tokens =sent_tokenize(nepali_trap)
# nepali_sent_tokens1 = re.split(r'(?<=[!।?])\s+', nepali_trap)
# print(nepali_sent_tokens)
# print(nepali_sent_tokens1)
nep_tok = AutoTokenizer.from_pretrained('bert-base-uncased')
nep_tok1 = AutoTokenizer.from_pretrained('xlm-roberta-base')
print('word piece: ', nep_tok.tokenize('''राम विद्यालय गयो। उसले त्यहाँ साथीहरू भेट्यो। के तिमी पनि विद्यालय जान्छौ? आज मौसम निकै राम्रो छ।'''))
print('word piece: ', nep_tok1.tokenize('''राम विद्यालय गयो। उसले त्यहाँ साथीहरू भेट्यो। के तिमी पनि विद्यालय जान्छौ? आज मौसम निकै राम्रो छ।'''))