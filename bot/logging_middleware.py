from logger import logger
from aiogram import BaseMiddleware, types


class LoggingMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        if isinstance(event, types.Message):
            user_id = event.from_user.id if event.from_user else None
            message_text = event.text if event.text is not None else None
            logger.debug(f"User ID: {user_id} - Text: {message_text}")
        return await handler(event, data)
