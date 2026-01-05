# class computer:
#     def __init__(self, brand, cpu, gpu, hdd, ram, price):
#         self.brand = brand
#         self.cpu = cpu
#         self.gpu = gpu
#         self.hdd = hdd
#         self.ram = ram
#         self.price = price
    
#     def turn_on(self):
#         print('ON')
#     def turn_off(self):
#         print('OFF')
#     def get_info(self):
#         print (f'Brand: {self.brand}, CPU: {self.cpu},GPU: {self.gpu} HDD: {self.hdd}GB, RAM: {self.ram}GB, Price:{self.price} THB')

# comA = computer('Lenovo', 'i5Gen12', 'rtx1650' '512gb', '8gb', 20000)
# comA.get_info()

class Computer:
    def __init__(self, brand, cpu, gpu, hdd, ram, price):
        self.brand = brand
        self.cpu = cpu
        self.gpu = gpu
        self.hdd = hdd
        self.ram = ram
        self.price = price
    
    def turn_on(self):
        print('ON')
    def turn_off(self):
        print('OFF')
    def get_info(self):
        print (f'Brand: {self.brand}, CPU: {self.cpu},GPU: {self.gpu} HDD: {self.hdd}GB, RAM: {self.ram}GB, Price:{self.price} THB')
    
comA = Computer('Lenovo', 'i5Gen12', 'rtx1650', '512gb', '8gb', 20000)
comA.get_info()
