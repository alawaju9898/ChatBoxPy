from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
from chatterbot_corpus.data import __path__ as corpus_path
import os


# Create chatbot instance
chatbot = ChatBot(
    'TerminalBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri='sqlite:///db.sqlite3',
    logic_adapters=[
        {
            'import_path': 'chatterbot.logic.BestMatch',
            'default_response': 'I am not sure how to respond to that.',
            'maximum_similarity_threshold': 0.90
        }
    ]
)

def train_chatbot():
    chatbot.storage.drop()
    trainer = ChatterBotCorpusTrainer(chatbot)
    trainer.train('chatterbot.corpus.english')

# Check if training is needed
if not os.path.exists('db.sqlite3'):
    train_chatbot()
else:
    # Verify the database has data
    if not chatbot.storage.filter():
        train_chatbot()

def get_chatbot_response(user_input):
    """Get a response from the chatbot"""
    return chatbot.get_response(user_input)