from threading import Event

class Foo:
    def __init__(self):
        self.second_event = Event()
        self.third_event = Event()

    def first(self, printFirst):
        printFirst()
        self.second_event.set()

    def second(self, printSecond):
        self.second_event.wait()
        printSecond()
        self.third_event.set()

    def third(self, printThird):
        self.third_event.wait()
        printThird()