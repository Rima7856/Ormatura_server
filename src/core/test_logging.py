import logging

# 1. Создаём логгер
logger = logging.getLogger("test_app")
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
logger.addHandler(handler)

# 4. Тестируем - ВСЁ запишется!
print("При level=DEBUG:")
logger.debug("Сообщение 1: DEBUG")     # ✓
logger.info("Сообщение 2: INFO")       # ✓
logger.warning("Сообщение 3: WARNING") # ✓
logger.error("Сообщение 4: ERROR")     # ✓

# 5. Меняем уровень
print("\nМеняем на level=WARNING:")
logger.setLevel(logging.WARNING)

logger.debug("Сообщение 5: DEBUG")     # ❌ НЕ запишется
logger.info("Сообщение 6: INFO")       # ❌ НЕ запишется  
logger.warning("Сообщение 7: WARNING") # ✓
logger.error("Сообщение 8: ERROR")     # ✓