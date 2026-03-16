import string

class Keyboard:
    def forward(self, letter):
        return string.ascii_uppercase.index(letter)
    def backward(self, signal):
        return string.ascii_uppercase[signal]

class Plugboard:
    def __init__(self, pairs):
        self.mapping = {c: c for c in string.ascii_uppercase}
        for pair in pairs:
            a, b = pair[0], pair[1]
            self.mapping[a] = b
            self.mapping[b] = a
    def forward(self, letter):
        return self.mapping[letter]
    def backward(self, letter):
        return self.mapping[letter]

class Rotor:
    def __init__(self, wiring, notch, ring_setting=0, position='A'):
        self.alphabet = string.ascii_uppercase
        self.wiring = wiring
        self.notch = notch
        self.ring_setting = ring_setting
        self.position = self.alphabet.index(position)
    def at_notch(self):
        return self.alphabet[self.position] == self.notch
    def step(self):
        self.position = (self.position + 1) % 26
    def forward(self, signal):
        idx = (signal + self.position - self.ring_setting) % 26
        letter = self.wiring[idx]
        return (self.alphabet.index(letter) - self.position + self.ring_setting) % 26
    def backward(self, signal):
        idx = (signal + self.position - self.ring_setting) % 26
        letter = self.alphabet[self.wiring.index(self.alphabet[idx])]
        return (self.alphabet.index(letter) - self.position + self.ring_setting) % 26

class Reflector:
    def __init__(self, wiring):
        self.alphabet = string.ascii_uppercase
        self.wiring = wiring
    def reflect(self, signal):
        return self.alphabet.index(self.wiring[signal])

class Enigma:
    def __init__(self, r1, r2, r3, reflector, plugboard, keyboard):
        self.r1 = r1
        self.r2 = r2
        self.r3 = r3
        self.reflector = reflector
        self.plugboard = plugboard
        self.keyboard = keyboard
    def step_rotors(self):
      
        if self.r2.at_notch():   # Double-stepping logic
            self.r2.step()
            self.r1.step()
        if self.r3.at_notch():
            self.r2.step()
        self.r3.step()
    def encipher(self, letter):
        if letter not in string.ascii_uppercase:
            return letter
        self.step_rotors()
        letter = self.plugboard.forward(letter)
        signal = self.keyboard.forward(letter)
        signal = self.r3.forward(signal)
        signal = self.r2.forward(signal)
        signal = self.r1.forward(signal)
        signal = self.reflector.reflect(signal)
        signal = self.r1.backward(signal)
        signal = self.r2.backward(signal)
        signal = self.r3.backward(signal)
        letter = self.keyboard.backward(signal)
        letter = self.plugboard.backward(letter)
        return letter
    def encipher_message(self, message):
       
         encipher_message = ""
         for letter in message.upper():
             encipher_message += self.encipher(letter)
         return encipher_message


rotor_1 = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"
rotor_2 = "AJDKSIRUXBLHWTMCQGZNPYFVOE"
rotor_3 = "BDFHJLCPRTXVZNYEIWGAKMUSQO"
rotor_4 = "ESOVPZJAYQUIRHXLNFTGKDCMWB"
rotor_5 = "VZBRGITYUPSDNHLXAWMJQOFECK"
reflector_B = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


def main():
    plugboard_pairs = ["AB", "CD", "EF"]
    plugboard = Plugboard(plugboard_pairs)
    keyboard = Keyboard()
    r1 = Rotor(rotor_1, notch='Q', ring_setting=0, position='A')
    r2 = Rotor(rotor_2, notch='E', ring_setting=0, position='A')
    r3 = Rotor(rotor_3, notch='V', ring_setting=0, position='A')
    reflector = Reflector(reflector_B)
    enigma = Enigma(r1, r2, r3, reflector, plugboard, keyboard)
    message = "TEXT"
    encrypted = enigma.encipher_message(message)
    print(f"Encrypted: {encrypted}")
    r1.position = r2.position = r3.position = 0
    decrypted = enigma.encipher_message(encrypted)
    print(f"Decrypted: {decrypted}")


if __name__ == "__main__":
    main()