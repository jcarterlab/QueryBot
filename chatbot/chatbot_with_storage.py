import threading
import config
from chatbot.chatbot import chatbot
from database.save_query import save_query

def chatbot_with_storage(query: str) -> str:
    """
    Generates a chatbot response and optionally stores the query.
    """
    response, response_type = chatbot(query)

    if config.STORE_QUERIES:
        threading.Thread(
            target=save_query,
            kwargs={
                'query': query,
                'response_type': response_type
            },
            daemon=True,
        ).start()

        print()
        
    return response
