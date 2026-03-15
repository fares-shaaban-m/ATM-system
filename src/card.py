import uuid

class Card:
    def __init__(self, pin):
        self.card_num = str(uuid.uuid4()).replace("-", "")[:12]
        self.__pin = pin
        self.linked_account = None

    def get_pin(self):
        return self.__pin
    def set_pin(self, new_pin):
        self.__pin = new_pin
        return "PIN changed successfully"
        
            
    def validate_pin(self, input_pin):
        return input_pin == self.__pin

