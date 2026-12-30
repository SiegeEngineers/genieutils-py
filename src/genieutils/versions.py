from enum import Enum


class Version(Enum):
    UNDEFINED = 'UNDEFINED'
    VER_66 = 'VER 6.6'
    VER_71 = 'VER 7.1'
    VER_72 = 'VER 7.2'
    VER_73 = 'VER 7.3'
    VER_74 = 'VER 7.4'
    VER_75 = 'VER 7.5'
    VER_76 = 'VER 7.6'
    VER_77 = 'VER 7.7'
    VER_78 = 'VER 7.8'
    VER_79 = 'VER 7.9'
    VER_80 = 'VER 8.0'
    VER_81 = 'VER 8.1'
    VER_82 = 'VER 8.2'
    VER_83 = 'VER 8.3'
    VER_84 = 'VER 8.4'
    VER_85 = 'VER 8.5'
    VER_86 = 'VER 8.6'
    VER_87 = 'VER 8.7'
    VER_88 = 'VER 8.8'
    VER_89 = 'VER 8.9'

    def __lt__(self, other: 'Version'):
        return self.value < other.value

    def __le__(self, other: 'Version'):
        return self.value <= other.value

    def __gt__(self, other: 'Version'):
        return self.value > other.value

    def __ge__(self, other: 'Version'):
        return self.value >= other.value
