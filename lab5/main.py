from abc import ABC, abstractmethod



# proxy доступ к документам
class Document(ABC):
    @abstractmethod
    def read(self):
        pass

class SecretDocument(Document):
    def __init__(self, name, content):
        self.name = name
        self.content = content
        self.reads = 0

    def read(self):
        self.reads += 1
        print(f"{self.reads}. чтение документа {self.name}:   {self.content}")

class DocumentProxy(Document):
    roles = ("admin", "owner")

    def __init__(self, document, user_role):
        self.document = document
        self.user_role = user_role

    def read(self):
        if self.user_role in self.roles:
            self.document.read()
        else:
            print(f"у роли {self.user_role} нет доступа к документу")



# adapter плеер
class MusicPlayer(ABC):
    @abstractmethod
    def play(self, filename):
        pass

    @abstractmethod
    def stop(self):
        pass

def play_music(player: MusicPlayer, filename):
    player.play(filename)
    player.stop()

class OldMp3Player:
    def play_mp3(self, filename):
        print(f"играет старый плеер {filename}")

    def stop_mp3(self):
        print("старый плеер остановлен")

class Mp3Adapter(MusicPlayer):
    def __init__(self, old_player: OldMp3Player):
        self.old_player = old_player

    def play(self, filename):
        self.old_player.play_mp3(filename)

    def stop(self):
        self.old_player.stop_mp3()



# bridge устройство, пульт
class Device(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass

class BufferDevice(Device):
    def __init__(self):
        self.log = []

    def turn_on(self):
        self.log.append("включено")

    def turn_off(self):
        self.log.append("выключено")

class TV(Device):
    def turn_on(self):
        print("телевизор включен")

    def turn_off(self):
        print("телевизор выключен")

class Radio(Device):
    def turn_on(self):
        print("радио включено")

    def turn_off(self):
        print("радио выключено")

class Remote:
    def __init__(self, device: Device):
        self.device = device
        self.is_on = False

    def power(self):
        if self.is_on:
            self.device.turn_off()
            self.is_on = False
        else:
            self.device.turn_on()
            self.is_on = True

class BasicRemote(Remote):
    pass

class SmartRemote(Remote):
    def __init__(self, device: Device):
        super().__init__(device)
        self.volume = 10

    def volume_up(self):
        self.volume = min(self.volume + 10, 100)
        print(f"громкость: {self.volume}")

    def volume_down(self):
        self.volume = max(self.volume - 10, 0)
        print(f"громкость: {self.volume}")



# основной
if __name__ == "__main__":
    print("\nproxy (доступ к докам)")

    secret_doc = SecretDocument("отчет", "сотрудники")
    admin_proxy = DocumentProxy(secret_doc, "admin")
    user_proxy = DocumentProxy(secret_doc, "user")

    print("читает админ:")
    admin_proxy.read()
    admin_proxy.read()
    print("читает пользователь:")
    user_proxy.read()

    print(f"всего обращений к документу: {secret_doc.reads}")

    print("\nadapter (плеер)")

    old_player = OldMp3Player()
    adapter = Mp3Adapter(old_player)

    play_music(adapter, "song.mp3")

    print("\nbridge (устройство, пульт)")

    print("управление тв через обычный пульт:")
    tv_remote = BasicRemote(TV())
    tv_remote.power()
    tv_remote.power()

    print("управление буфером через обычный пульт:")
    buffer_remote = BasicRemote(BufferDevice())
    buffer_remote.power()
    buffer_remote.power()
    print(f"буфер: {buffer_remote.device.log}")

    print("управление радио через умный пульт:")
    radio_remote = SmartRemote(Radio())
    radio_remote.power()
    radio_remote.volume_up()
    radio_remote.volume_down()
    radio_remote.volume_down()
    radio_remote.volume_down()
    radio_remote.power()
