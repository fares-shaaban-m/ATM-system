import os
import pwinput
class Screen:
    def show_message(self, message):
        print(message)
    def take_secure_input(self, message):
        return pwinput.pwinput(message, mask="*")
    def take_input(self, message, secure=False):
        if secure: 
            return self.take_secure_input(message)
        return input(message)
    def __clear_screen(self):
        os.system("cls" if os.name == "nt" else "clear")
    def refresh_screen(self, pause=False):
        if pause:
            input("Press Enter to continue...")
            self.__clear_screen()
        else:
            self.__clear_screen()
